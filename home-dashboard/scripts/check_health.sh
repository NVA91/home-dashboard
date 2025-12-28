#!/bin/bash
CPU_LOAD=$(uptime | awk -F'load average:' '{ print $2 }' | cut -d, -f1 | xargs)
MEM_FREE=$(free -m | awk '/Mem:/ { print $4 }')
echo "CPU Load: $CPU_LOAD | Free Mem: ${MEM_FREE}MB"
