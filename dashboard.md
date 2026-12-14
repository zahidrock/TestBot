# IPTV Historical Performance Dashboard

- **Updated At:** `2026-12-14 10:49:08 UTC` (`1797245348`)

## Granular Stream & Identity Breakdown

| Metric | Count | Notes / Scope |
| :--- | :---: | :--- |
| **Active Streams** | `3337` | Current playlist entries |
| **Unique Primary Channels** | `3142` | Distinct primary channels selected |
| **Unique Channel Identities** | `3142` | Distinct canonical channel IDs |
| **Unique Playable Stream URLs** | `3337` | Deduplicated playable stream URLs |
| **Verified Streams** | `3337` | Passed full verification pipeline |
| **Recently Verified Streams** | `1231` | Verified within `24.0h` window |
| **Temporarily Unavailable Streams** | `783` | Transient errors, timeouts, or backoff |
| **Permanently Dead Streams** | `294` | Dead / 404 / 410 / malformed streams |
| **DRM-Protected Streams** | `0` | Widevine / PlayReady / Sample-AES / CENC |
| **Authentication-Required Streams** | `103` | Auth / login / token / 401 / 403 required |

## FAST Premium-Brand Verification Audit
- **Verified FAST Premium-Brand Streams:** `750`
- **Verification Criteria:** Non-DRM playable stream (HLS/DASH/TS/Media) without auth/login wall; matched against curated FAST premium brand list
- **Last Verified Timestamp:** `2026-12-14 10:49:08 UTC`

## Rolling Window Averages
- **7-Day Avg Active Channels:** `427.7` (15 runs)
- **30-Day Avg Active Channels:** `427.7` (15 runs)
- **90-Day Avg Active Channels:** `427.7` (15 runs)

## Most Reliable Channels (30 Days)
- **0**: `100.0%` uptime (15/15 runs)
- **1**: `100.0%` uptime (15/15 runs)
- **2**: `100.0%` uptime (15/15 runs)
- **227 1**: `100.0%` uptime (15/15 runs)
- **227 2**: `100.0%` uptime (15/15 runs)
- **3**: `100.0%` uptime (15/15 runs)
- **4**: `100.0%` uptime (15/15 runs)
- **993 1**: `100.0%` uptime (15/15 runs)
- **993 2**: `100.0%` uptime (15/15 runs)
- **Africanews Fr Avc1 250000 1 Mp4a 143200 Fra 15**: `100.0%` uptime (15/15 runs)

## Frequently Offline / Recovering Channels (30 Days)
- **Movies!**: `46.7%` uptime, recoveries=`3`
- **TVS Sports**: `13.3%` uptime, recoveries=`2`
- **9X Tashan**: `26.7%` uptime, recoveries=`2`
- **9XM**: `26.7%` uptime, recoveries=`2`
- **DD Bangla**: `26.7%` uptime, recoveries=`2`
- **Dhoom Music**: `26.7%` uptime, recoveries=`2`
- **High News**: `26.7%` uptime, recoveries=`2`
- **Iqra Bangla**: `26.7%` uptime, recoveries=`2`
- **Khushboo Bangla (Backup 1)**: `26.7%` uptime, recoveries=`2`
- **Mon Bangla**: `26.7%` uptime, recoveries=`2`

## Top Performing Sources
- `https://jmp2.uk/plex-647f8d22a2fc3fadb4721685-5f0ff262d71dcb00449ec012.m3u8` — active=`5`, reliability=`100.0%`, active_days=`0.0`
- `https://mediaserver.abnvideos.com/streams/abnsat.m3u8` — active=`2`, reliability=`100.0%`, active_days=`3.74`
- `https://amg01438-amg01438c29-vizio-us-10903.playouts.now.amagi.tv/playlist.m3u8` — active=`2`, reliability=`100.0%`, active_days=`3.74`
- `https://cdn-euronews.akamaized.net/live/eds/africanews-fr/25050/index.m3u8` — active=`2`, reliability=`100.0%`, active_days=`3.74`
- `https://d1dclv062w81ra.cloudfront.net/playlist.m3u8` — active=`2`, reliability=`100.0%`, active_days=`3.74`
- `https://37ed58e7.wurl.com/master/f36d25e7e52f1ba8d7e56eb859c636563214f541/Vml6aW9fTVNHU3BvcnRzWm9uZV9ITFM/playlist.m3u8` — active=`2`, reliability=`100.0%`, active_days=`3.74`
- `https://linear-888.frequency.stream/dist/xumo/888/hls/master/playlist.m3u8` — active=`2`, reliability=`100.0%`, active_days=`3.74`
- `https://origin.dpsgo.com/ssai/event/f4TrySe8SoiGF8Lu3EIq1g/master.m3u8` — active=`2`, reliability=`100.0%`, active_days=`3.74`
- `https://janya-digimix.akamaized.net/vglive-sk-351398/spanish/ngrp:angelspanish_all/playlist.m3u8` — active=`2`, reliability=`100.0%`, active_days=`3.74`
- `https://cdn.pishow.tv/ott/live/993/master.m3u8` — active=`2`, reliability=`100.0%`, active_days=`3.74`
