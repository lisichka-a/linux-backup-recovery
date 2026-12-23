#!/bin/bash
source config.conf
BACKUP_FILE="$1"

if [ -z "$BACKUP_FILE" ]; then
    echo "ERROR! Please provide a backup file"
    exit 1
fi
if [ ! -f "$BACKUP_FILE" ]; then
    echo "ERROR! Backup file does not exist"
    exit 1
fi
if ! tar tzf "$BACKUP_FILE" > /dev/null 2>&1; then
    echo "ERROR! Backup file is corrupted or not a valid archive"
    exit 1
fi

rm -rf "$RESTORE_DIR"
mkdir -p "$RESTORE_DIR"
tar xzf "$BACKUP_FILE" -C "$RESTORE_DIR" || { echo "ERROR! Restore failed"; exit 1; }
echo "Restore completed: $RESTORE_DIR"
