
#!/bin/bash

set -euo pipefail

echo "===== SERVER HEALTH REPORT ====="

echo "Date: $(date)"
echo "Hostname: $(hostname)"

echo "===== UPTIME ====="
uptime

echo "===== CPU USAGE ====="
top -bn1 | grep "Cpu(s)"

echo "===== MEMORY USAGE ====="
free -h

echo "===== DISK USAGE ====="
df -h

echo "===== DISK HEALTH CHECK ====="

DISK=$(df / | awk 'NR==2 {print $5}' | tr -d '%')

if [ "$DISK" -gt 80 ]; then
    echo "[WARNING] Disk usage: $DISK%"
    exit 1
else
    echo "[OK] Disk usage: $DISK%"
fi

echo "===== HEALTH CHECK COMPLETED ====="

