#!/bin/bash

# Step 1: Hardcoded path to the directory to back up
source_dir="/c/opt/Howest/SACA/exercises/exercise-16/lab/Assignment_3"

if [ "$1" ]; then
    source_dir=$1
fi

# Step 2: Generate filename with date
date_str=$(date +%Y-%m-%d)
backup_file="backup-$date_str.tar.gz"

# Step 3: Use tar to compress
tar -czf "$backup_file" -C "$(dirname "$source_dir")" "$(basename "$source_dir")"

echo "Backup created: $backup_file"
