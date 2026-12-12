# IPTV Historical Performance Dashboard

- **Updated At:** `2026-12-12 06:47:56 UTC` (`1797058076`)

## Granular Stream & Identity Breakdown

| Metric | Count | Notes / Scope |
| :--- | :---: | :--- |
| **Active Streams** | `327` | Current playlist entries |
| **Unique Primary Channels** | `207` | Distinct primary channels selected |
| **Unique Channel Identities** | `207` | Distinct canonical channel IDs |
| **Unique Playable Stream URLs** | `327` | Deduplicated playable stream URLs |
| **Verified Streams** | `327` | Passed full verification pipeline |
| **Recently Verified Streams** | `1279` | Verified within `24.0h` window |
| **Temporarily Unavailable Streams** | `5` | Transient errors, timeouts, or backoff |
| **Permanently Dead Streams** | `14` | Dead / 404 / 410 / malformed streams |
| **DRM-Protected Streams** | `0` | Widevine / PlayReady / Sample-AES / CENC |
| **Authentication-Required Streams** | `4` | Auth / login / token / 401 / 403 required |

## FAST Premium-Brand Verification Audit
- **Verified FAST Premium-Brand Streams:** `349`
- **Verification Criteria:** Non-DRM playable stream (HLS/DASH/TS/Media) without auth/login wall; matched against curated FAST premium brand list
- **Last Verified Timestamp:** `2026-12-12 06:47:56 UTC`

## Rolling Window Averages
- **7-Day Avg Active Channels:** `229.2` (12 runs)
- **30-Day Avg Active Channels:** `229.2` (12 runs)
- **90-Day Avg Active Channels:** `229.2` (12 runs)

## Most Reliable Channels (30 Days)
- **0**: `100.0%` uptime (12/12 runs)
- **1**: `100.0%` uptime (12/12 runs)
- **2**: `100.0%` uptime (12/12 runs)
- **227 1**: `100.0%` uptime (12/12 runs)
- **227 2**: `100.0%` uptime (12/12 runs)
- **3**: `100.0%` uptime (12/12 runs)
- **4**: `100.0%` uptime (12/12 runs)
- **993 1**: `100.0%` uptime (12/12 runs)
- **993 2**: `100.0%` uptime (12/12 runs)
- **Africanews Fr Avc1 2000000 6 Mp4a 143200 Fra 15**: `100.0%` uptime (12/12 runs)

## Frequently Offline / Recovering Channels (30 Days)
- **R Bangla**: `25.0%` uptime, recoveries=`2`
- **ABN**: `50.0%` uptime, recoveries=`2`
- **Accu Weather**: `50.0%` uptime, recoveries=`2`
- **Adventure Earth**: `50.0%` uptime, recoveries=`2`
- **Azan TV**: `50.0%` uptime, recoveries=`2`
- **C y G TV | CL**: `50.0%` uptime, recoveries=`2`
- **Deshe Bideshe**: `50.0%` uptime, recoveries=`2`
- **FIFA+**: `50.0%` uptime, recoveries=`2`
- **Movie Bangla**: `50.0%` uptime, recoveries=`2`
- **Islam Channel Bangla**: `58.3%` uptime, recoveries=`2`

## Top Performing Sources
- `https://mediaserver.abnvideos.com/streams/abnsat.m3u8` — active=`6`, reliability=`100.0%`, active_days=`1.57`
- `https://amg01438-amg01438c29-vizio-us-10903.playouts.now.amagi.tv/playlist.m3u8` — active=`6`, reliability=`100.0%`, active_days=`1.57`
- `https://cdn-euronews.akamaized.net/live/eds/africanews-fr/25050/index.m3u8` — active=`6`, reliability=`100.0%`, active_days=`1.57`
- `https://d1dclv062w81ra.cloudfront.net/playlist.m3u8` — active=`5`, reliability=`100.0%`, active_days=`1.57`
- `https://37ed58e7.wurl.com/master/f36d25e7e52f1ba8d7e56eb859c636563214f541/Vml6aW9fTVNHU3BvcnRzWm9uZV9ITFM/playlist.m3u8` — active=`5`, reliability=`100.0%`, active_days=`1.57`
- `https://linear-888.frequency.stream/dist/xumo/888/hls/master/playlist.m3u8` — active=`5`, reliability=`100.0%`, active_days=`1.57`
- `https://abpmitv.akamaized.net/hls/live/2042842/abpnews/master.m3u8` — active=`5`, reliability=`100.0%`, active_days=`1.57`
- `https://amg01412-xiaomiasia-zeenews-xiaomi-nkeug.amagi.tv/ts-ap-s1-n1/playlist/amg01412-xiaomiasia-zeenews-xiaomi/playlist.m3u8` — active=`5`, reliability=`100.0%`, active_days=`1.57`
- `https://playout.vidiyo.com/api/v1/streams/m9a4ueygv2dtetpxmjicauwey8mn3e0c/playlist/1080p.m3u8` — active=`5`, reliability=`100.0%`, active_days=`1.07`
- `https://origin.dpsgo.com/ssai/event/f4TrySe8SoiGF8Lu3EIq1g/master.m3u8` — active=`4`, reliability=`100.0%`, active_days=`1.57`
