#!/usr/bin/env bash
# =============================================================================
# backup.sh — Create a timestamped compressed backup of a folder
# Author : Jatin Sharma (Roll No 2601060093)
# Course : CSE103 — Computer Science Fundamentals & Feature Engineering
# Date   : 3 December 2026
# Usage  : ./ShellScripts/backup.sh <source-folder>
# =============================================================================

set -u

BACKUP_DIR="$HOME/DeveloperPortfolio_Backups"
LOG_FILE="$BACKUP_DIR/backup.log"

# -----------------------------------------------------------------------------
# 1. Require exactly one argument
# -----------------------------------------------------------------------------
if [ "$#" -lt 1 ]; then
    echo "Usage: ./backup.sh <folder>"
    exit 1
fi

SOURCE="$1"

# -----------------------------------------------------------------------------
# 2. The folder must exist
# -----------------------------------------------------------------------------
if [ ! -d "$SOURCE" ]; then
    echo "Error: the folder '$SOURCE' does not exist."
    exit 1
fi

# -----------------------------------------------------------------------------
# 3. Prepare the backup directory and archive name
# -----------------------------------------------------------------------------
mkdir -p "$BACKUP_DIR"

TIMESTAMP="$(date '+%Y-%m-%d_%H-%M-%S')"
ARCHIVE="$BACKUP_DIR/backup_${TIMESTAMP}.tar.gz"

SOURCE_ABS="$(realpath "$SOURCE")"
SOURCE_PARENT="$(dirname "$SOURCE_ABS")"
SOURCE_NAME="$(basename "$SOURCE_ABS")"

# -----------------------------------------------------------------------------
# 4. Create the archive
# -----------------------------------------------------------------------------
if tar -czf "$ARCHIVE" -C "$SOURCE_PARENT" "$SOURCE_NAME"; then
    SIZE="$(du -h "$ARCHIVE" | cut -f1)"

    echo "Backup created successfully."
    echo "Folder : $SOURCE_ABS"
    echo "File   : $(basename "$ARCHIVE")"
    echo "Path   : $ARCHIVE"
    echo "Size   : $SIZE"

    # 5. Append one log line (timestamp + result)
    echo "$(date '+%Y-%m-%d %H:%M:%S') | SUCCESS | $SOURCE_ABS -> $ARCHIVE ($SIZE)" >> "$LOG_FILE"
else
    echo "Error: backup failed while creating the archive." >&2
    echo "$(date '+%Y-%m-%d %H:%M:%S') | FAILED | $SOURCE_ABS" >> "$LOG_FILE"
    exit 1
fi
