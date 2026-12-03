#!/usr/bin/env bash
# =============================================================================
# sysinfo.sh — System Information Report
# Author : Jatin Sharma (Roll No 2601060093)
# Course : CSE103 — Computer Science Fundamentals & Feature Engineering
# Date   : 3 December 2026
# Usage  : ./ShellScripts/sysinfo.sh
# =============================================================================

set -u

NAME="Jatin Sharma"
ROLL="2601060093"
HOST="$(hostname)"

divider() {
    printf '%s\n' "------------------------------------------------------------"
}

echo "============================================================"
echo "                 SYSTEM INFORMATION REPORT"
echo "============================================================"
echo "Name        : $NAME"
echo "Roll No     : $ROLL"
echo "Hostname    : $HOST"
echo "Generated   : $(date '+%A, %d %B %Y at %H:%M:%S %Z')"
divider

# -----------------------------------------------------------------------------
# CPU information (lscpu, with /proc/cpuinfo as a fallback)
# -----------------------------------------------------------------------------
echo
echo "CPU INFORMATION"
divider

CPU_MODEL="$(lscpu 2>/dev/null | awk -F: '/^Model name/ {gsub(/^[ \t]+|[ \t]+$/, "", $2); print $2; exit}')"
if [ -z "$CPU_MODEL" ]; then
    CPU_MODEL="$(awk -F: '/model name/ {gsub(/^[ \t]+/, "", $2); print $2; exit}' /proc/cpuinfo)"
fi

LOGICAL_CPUS="$(nproc --all 2>/dev/null || nproc)"
PHYSICAL_CORES="$(lscpu 2>/dev/null | awk -F: '/^Core\(s\) per socket/ {gsub(/[ \t]/, "", $2); print $2; exit}')"
[ -z "$PHYSICAL_CORES" ] && PHYSICAL_CORES="n/a"

echo "CPU Model       : $CPU_MODEL"
echo "Logical CPUs    : $LOGICAL_CPUS"
echo "Physical cores  : $PHYSICAL_CORES"

# -----------------------------------------------------------------------------
# Memory information (free -h parsed with awk)
# -----------------------------------------------------------------------------
echo
echo "MEMORY INFORMATION"
divider

MEM_TOTAL="$(free -h | awk '/^Mem:/ {print $2}')"
MEM_USED="$(free -h | awk '/^Mem:/ {print $3}')"
MEM_AVAILABLE="$(free -h | awk '/^Mem:/ {print $7}')"

echo "Total memory    : $MEM_TOTAL"
echo "Used memory     : $MEM_USED"
echo "Available memory: $MEM_AVAILABLE"

# -----------------------------------------------------------------------------
# Top 3 processes by CPU usage (ps, sort, head)
# -----------------------------------------------------------------------------
echo
echo "TOP 3 PROCESSES BY CPU USAGE"
divider

printf '%-8s %-12s %6s %6s  %s\n' "PID" "USER" "%CPU" "%MEM" "COMMAND"
ps aux | sort -k3 -nr | head -3 | awk '{printf "%-8s %-12s %6s %6s  %s\n", $2, $1, $3, $4, $11}'

# -----------------------------------------------------------------------------
# Footer
# -----------------------------------------------------------------------------
echo
divider
echo "Report generated successfully."
divider
