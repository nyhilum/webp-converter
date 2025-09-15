#!/bin/bash
# WebP Converter Shell Wrapper
# Usage: ./webp_converter.sh <url> [output_directory]

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PYTHON_SCRIPT="$SCRIPT_DIR/webp_converter.py"

if [ $# -eq 0 ]; then
    echo "Usage: $0 <webp_image_url> [output_directory]"
    echo "Example: $0 https://example.com/image.webp ./downloads"
    exit 1
fi

URL="$1"
OUTPUT_DIR="${2:-$HOME/Downloads}"

if [ ! -f "$PYTHON_SCRIPT" ]; then
    echo "Error: Python script not found at $PYTHON_SCRIPT"
    exit 1
fi

python3 -c "import requests, PIL" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "Installing required Python packages..."
    pip install -r "$SCRIPT_DIR/requirements.txt"
fi

python "$PYTHON_SCRIPT" "$URL" --output-dir "$OUTPUT_DIR"
