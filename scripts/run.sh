#!/usr/bin/env bash
set -euo pipefail

usage() {
  echo "Usage: run.sh [OPTIONS] [--input TEXT]"
  echo ""
  echo "Generate intriguing article titles from an idea or draft."
  echo "Reads from stdin if --input is not provided."
  echo ""
  echo "Options:"
  echo "  --count N        Number of titles to generate (default: 5)"
  echo "  --style STYLE    Tone: mixed, professional, casual, provocative, how-to"
  echo "  --format FORMAT  Output format: text (default), json"
  echo "  --input TEXT     Provide idea text directly"
  echo "  --help           Show this help"
}

COUNT=5
STYLE="mixed"
FORMAT="text"
INPUT_TEXT=""

while [ $# -gt 0 ]; do
  case "$1" in
    --help) usage; exit 0 ;;
    --count) COUNT="$2"; shift 2 ;;
    --style) STYLE="$2"; shift 2 ;;
    --format) FORMAT="$2"; shift 2 ;;
    --input) INPUT_TEXT="$2"; shift 2 ;;
    *) echo "Unknown option: $1" >&2; exit 1 ;;
  esac
done

if [ -z "$INPUT_TEXT" ]; then
  INPUT_TEXT=$(cat)
fi

if [ -z "$INPUT_TEXT" ]; then
  echo "Error: no input provided. Pass text via --input or stdin." >&2
  exit 1
fi

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "$INPUT_TEXT" | python3 "$SCRIPT_DIR/_generate.py" "$COUNT" "$STYLE" "$FORMAT"
