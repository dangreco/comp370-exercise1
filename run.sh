#!/usr/bin/env bash

python collect.py "george orwell" > .data/orwell.json
python collect.py "john steinbeck" > .data/steinbeck.json

python extract_themes.py .data/orwell.json .data/steinbeck.json > .data/themes.json

python compare_themes.py .data/themes.json
