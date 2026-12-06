#!/bin/bash
if [ -z "$1" ] || [ -z "$2" ]; then
    echo "Использование: $0 <input_file> <output_file>"
    exit 1
fi
cat "$1" | python -m src.cli "$2"
