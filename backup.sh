#!/bin/bash
source config.conf

mkdir -p "$BACKUP_DIR"
mkdir -p "$(dirname "$LOG_FILE")"

TIMESTAMP=$(date +"%Y-%m-%d_%H-%M-%S")
BACKUP_FILE="$BACKUP_DIR/backup_$TIMESTAMP.tar.gz"

if [ -d "$SOURCE_DIR" ]; then
    if tar czf "$BACKUP_FILE" "$SOURCE_DIR"; then
        if tar tzf "$BACKUP_FILE" > /dev/null 2>&1; then
            echo "Backup created and verified successfully at $TIMESTAMP: $BACKUP_FILE" >> "$LOG_FILE"
        else
            echo "Backup verification failed at $TIMESTAMP: $BACKUP_FILE" >> "$LOG_FILE"
            rm -f "$BACKUP_FILE"
            exit 1
        fi
    else
        echo "Backup failed at $TIMESTAMP: tar could not create backup" >> "$LOG_FILE"
        exit 1
    fi
else
    echo "Backup failed at $TIMESTAMP: $SOURCE_DIR does not exist" >> "$LOG_FILE"
    exit 1
fi

find "$BACKUP_DIR" -maxdepth 1 -type f -name 'backup_*.tar.gz' -printf '%T@ %p\n' |
sort -nr |
tail -n +$((RETENTION_COUNT + 1)) |
cut -d' ' -f2- |
while read -r BACKUP
do
    rm "$BACKUP"
    echo "Backup deleted: $BACKUP" >> "$LOG_FILE"
done

