#!/usr/bin/env bash
# রিপোর মূল ফোল্ডার থেকে একবার চালান: bash reorganize.sh
set -e
mkdir -p data
for f in *.json *.db *.sqlite; do
  [ -e "$f" ] && git mv -f "$f" data/
done
git rm -q --ignore-unmatch discover_sources.py script_analyzer_builder.py synthesized_channel_scraper.py \
  synthesized_ott_scraper.py universal_cdn_discovery.py public_sources.py aynaott_scraper.py jagobd_scraper.py
git add sources scripts .github auto_update.py merge_source_playlists.py
echo "হয়ে গেছে। এবার: git commit -m reorganize && git push"
