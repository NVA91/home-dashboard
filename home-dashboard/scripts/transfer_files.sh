#!/bin/bash

# Konfiguration
SOURCE_DIR="/mnt/transfer_in"   # Pfad im Container (wird gemountet)
DEST_DIR="/mnt/data_storage"    # Pfad im Container (wird gemountet)
LOG_FILE="/var/log/transfer.log"

echo "Starte Transfer: $(date)" >> $LOG_FILE

# rsync: -a (archive), -v (verbose), --remove-source-files (verschieben statt kopieren)
if rsync -av --remove-source-files "$SOURCE_DIR/" "$DEST_DIR/"; then
    echo "Erfolg: Dateien verschoben." >> $LOG_FILE
    exit 0
else
    echo "Fehler: Transfer fehlgeschlagen!" >> $LOG_FILE
    exit 1
fi
