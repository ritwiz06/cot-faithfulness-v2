#!/bin/bash
# Research v2's Sol watcher (read-only: squeue only). Polls Ritik's queue every 3 min; exits when a v2 job present at
# the start leaves the queue or starts running (a pending job becomes R), or after 3 failed reads. Each ssh is killed
# after 60 s (perl alarm): on Dec 16 an ssh through a dead shared connection hung ~3 hours. Kept in the repo from
# Dec 29: the scratchpad copy was lost in the Dec 28 22:20 reboot.
#   caffeinate -i bash research_v2/sol/watch_v2.sh     (run in the background; it prints what changed and exits)
T() { perl -e 'alarm shift; exec @ARGV' 60 "$@"; }
Q='squeue -u $USER -h -t R,PD -O "jobid:12 ,name:40 ,state:10"'
S=(ssh -o BatchMode=yes -o LogLevel=ERROR -o ConnectTimeout=20 login.sol.rc.asu.edu)
first=$(T "${S[@]}" "$Q")
start=$(echo "$first" | awk '$2 ~ /^v2-/ && $2 != "v2-feeder" {print $1}' | sort)
running0=$(echo "$first" | awk '$2 ~ /^v2-/ && $2 != "v2-feeder" && $3 == "RUNNING" {print $1}' | sort)
[ -n "$start" ] || { echo "no v2 jobs read at the start"; exit 3; }
echo "watching: $(echo $start); running: $(echo $running0)"; date +%H:%M
fails=0
while true; do
  sleep 180
  now=$(T "${S[@]}" "$Q; echo END" 2>&1)
  if [[ "$now" != *END* ]]; then fails=$((fails+1)); echo "$(date +%H:%M:%S) read failed ($fails)"; [ $fails -ge 3 ] && { echo "Sol not answering x3"; exit 2; }; continue; fi
  fails=0
  ids=$(echo "$now" | awk '$2 ~ /^v2-/ && $2 != "v2-feeder" {print $1}' | sort)
  running=$(echo "$now" | awk '$2 ~ /^v2-/ && $2 != "v2-feeder" && $3 == "RUNNING" {print $1}' | sort)
  gone=$(comm -23 <(echo "$start") <(echo "$ids"))
  began=$(comm -13 <(echo "$running0") <(echo "$running"))
  if [ -n "$gone" ] || [ -n "$began" ]; then
    [ -n "$gone" ] && echo "left the queue: $(echo $gone)"
    [ -n "$began" ] && echo "started: $(echo $began)"
    echo "$now" | grep v2-; date +%H:%M; exit 0
  fi
done
