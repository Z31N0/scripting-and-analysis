#!/bin/bash

path='.'

if [ "$1" ]; then
  path=$1
fi

cd "$path" || exit

extensions=$(ls | grep -Eo '\.[^.]+$' | cut -d. -f2)


for extension in $extensions; do
  mkdir -p $extension
  find . -type f -name "*.$extension" -exec mv {} $extension \;
done



