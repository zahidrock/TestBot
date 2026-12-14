# IPTV Historical Performance Dashboard

- **Updated At:** `2026-12-14 04:01:01 UTC` (`1797220861`)

## Granular Stream & Identity Breakdown

| Metric | Count | Notes / Scope |
| :--- | :---: | :--- |
| **Active Streams** | `403` | Current playlist entries |
| **Unique Primary Channels** | `286` | Distinct primary channels selected |
| **Unique Channel Identities** | `286` | Distinct canonical channel IDs |
| **Unique Playable Stream URLs** | `403` | Deduplicated playable stream URLs |
| **Verified Streams** | `403` | Passed full verification pipeline |
| **Recently Verified Streams** | `467` | Verified within `24.0h` window |
| **Temporarily Unavailable Streams** | `135` | Transient errors, timeouts, or backoff |
| **Permanently Dead Streams** | `43` | Dead / 404 / 410 / malformed streams |
| **DRM-Protected Streams** | `0` | Widevine / PlayReady / Sample-AES / CENC |
| **Authentication-Required Streams** | `7` | Auth / login / token / 401 / 403 required |

## FAST Premium-Brand Verification Audit
- **Verified FAST Premium-Brand Streams:** `349`
- **Verification Criteria:** Non-DRM playable stream (HLS/DASH/TS/Media) without auth/login wall; matched against curated FAST premium brand list
- **Last Verified Timestamp:** `2026-12-14 04:01:01 UTC`

## Rolling Window Averages
- **7-Day Avg Active Channels:** `233.9` (14 runs)
- **30-Day Avg Active Channels:** `233.9` (14 runs)
- **90-Day Avg Active Channels:** `233.9` (14 runs)

## Most Reliable Channels (30 Days)
- **0**: `100.0%` uptime (14/14 runs)
- **1**: `100.0%` uptime (14/14 runs)
- **2**: `100.0%` uptime (14/14 runs)
- **227 1**: `100.0%` uptime (14/14 runs)
- **227 2**: `100.0%` uptime (14/14 runs)
- **3**: `100.0%` uptime (14/14 runs)
- **4**: `100.0%` uptime (14/14 runs)
- **993 1**: `100.0%` uptime (14/14 runs)
- **993 2**: `100.0%` uptime (14/14 runs)
- **Africanews Fr Avc1 2000000 6 Mp4a 143200 Fra 15**: `100.0%` uptime (14/14 runs)

## Frequently Offline / Recovering Channels (30 Days)
- **News Live**: `21.4%` uptime, recoveries=`2`
- **Zee TV (Backup 1)**: `21.4%` uptime, recoveries=`2`
- **Peace TV**: `28.6%` uptime, recoveries=`2`
- **RTV (Backup 10)**: `35.7%` uptime, recoveries=`2`
- **ABN**: `42.9%` uptime, recoveries=`2`
- **Accu Weather**: `42.9%` uptime, recoveries=`2`
- **Adventure Earth**: `42.9%` uptime, recoveries=`2`
- **Azan TV**: `42.9%` uptime, recoveries=`2`
- **C y G TV | CL**: `42.9%` uptime, recoveries=`2`
- **Deshe Bideshe**: `42.9%` uptime, recoveries=`2`

## Top Performing Sources
- `https://playout.vidiyo.com/api/v1/streams/m9a4ueygv2dtetpxmjicauwey8mn3e0c/playlist/1080p.m3u8` — active=`5`, reliability=`100.0%`, active_days=`2.95`
- `https://livingindiaottlive.akamaized.net/livingindia/index.m3u8` — active=`5`, reliability=`83.3%`, active_days=`3.04`
- `https://mediaserver.abnvideos.com/streams/abnsat.m3u8` — active=`4`, reliability=`100.0%`, active_days=`3.46`
- `https://livestream.telvue.com/riflecmttv2/f7b44cfafd5c52223d5498196c8a2e7b.sdp/playlist.m3u8` — active=`3`, reliability=`100.0%`, active_days=`0.0`
- `https://amg01438-amg01438c29-vizio-us-10903.playouts.now.amagi.tv/playlist.m3u8` — active=`2`, reliability=`100.0%`, active_days=`3.46`
- `https://cdn-euronews.akamaized.net/live/eds/africanews-fr/25050/index.m3u8` — active=`2`, reliability=`100.0%`, active_days=`3.46`
- `https://d1dclv062w81ra.cloudfront.net/playlist.m3u8` — active=`2`, reliability=`100.0%`, active_days=`3.46`
- `https://37ed58e7.wurl.com/master/f36d25e7e52f1ba8d7e56eb859c636563214f541/Vml6aW9fTVNHU3BvcnRzWm9uZV9ITFM/playlist.m3u8` — active=`2`, reliability=`100.0%`, active_days=`3.46`
- `https://linear-888.frequency.stream/dist/xumo/888/hls/master/playlist.m3u8` — active=`2`, reliability=`100.0%`, active_days=`3.46`
- `https://origin.dpsgo.com/ssai/event/f4TrySe8SoiGF8Lu3EIq1g/master.m3u8` — active=`2`, reliability=`100.0%`, active_days=`3.46`
