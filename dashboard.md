# IPTV Historical Performance Dashboard

- **Updated At:** `2026-12-20 12:53:23 UTC` (`1797771203`)

## Granular Stream & Identity Breakdown

| Metric | Count | Notes / Scope |
| :--- | :---: | :--- |
| **Active Streams** | `366` | Current playlist entries |
| **Unique Primary Channels** | `315` | Distinct primary channels selected |
| **Unique Channel Identities** | `315` | Distinct canonical channel IDs |
| **Unique Playable Stream URLs** | `366` | Deduplicated playable stream URLs |
| **Verified Streams** | `366` | Passed full verification pipeline |
| **Recently Verified Streams** | `417` | Verified within `24.0h` window |
| **Temporarily Unavailable Streams** | `8` | Transient errors, timeouts, or backoff |
| **Permanently Dead Streams** | `6` | Dead / 404 / 410 / malformed streams |
| **DRM-Protected Streams** | `0` | Widevine / PlayReady / Sample-AES / CENC |
| **Authentication-Required Streams** | `6` | Auth / login / token / 401 / 403 required |

## FAST Premium-Brand Verification Audit
- **Verified FAST Premium-Brand Streams:** `45`
- **Verification Criteria:** Non-DRM playable stream (HLS/DASH/TS/Media) without auth/login wall; matched against curated FAST premium brand list
- **Last Verified Timestamp:** `2026-12-20 12:53:23 UTC`

## Rolling Window Averages
- **7-Day Avg Active Channels:** `1310.3` (11 runs)
- **30-Day Avg Active Channels:** `746.2` (23 runs)
- **90-Day Avg Active Channels:** `746.2` (23 runs)

## Most Reliable Channels (30 Days)
- **0**: `100.0%` uptime (23/23 runs)
- **1**: `100.0%` uptime (23/23 runs)
- **2**: `100.0%` uptime (23/23 runs)
- **Chunks**: `100.0%` uptime (23/23 runs)
- **Index**: `100.0%` uptime (23/23 runs)
- **Mono**: `100.0%` uptime (23/23 runs)
- **Playlist**: `100.0%` uptime (23/23 runs)
- **3**: `95.7%` uptime (22/23 runs)
- **Master**: `95.7%` uptime (22/23 runs)
- **227 1**: `91.3%` uptime (21/23 runs)

## Frequently Offline / Recovering Channels (30 Days)
- **9XM**: `52.2%` uptime, recoveries=`5`
- **DD Bangla**: `52.2%` uptime, recoveries=`5`
- **Sangeet Bangla**: `52.2%` uptime, recoveries=`5`
- **Star Jalsha HD (720p)**: `52.2%` uptime, recoveries=`5`
- **Dhoom Music**: `47.8%` uptime, recoveries=`4`
- **Rupasi Bangla**: `47.8%` uptime, recoveries=`4`
- **Zee Bangla (Backup 1)**: `52.2%` uptime, recoveries=`4`
- **Playlist**: `100.0%` uptime, recoveries=`4`
- **Sony Max (Backup 1)**: `43.5%` uptime, recoveries=`3`
- **Zee Bangla Cinema**: `43.5%` uptime, recoveries=`3`

## Top Performing Sources
- `https://iptv-org.github.io/iptv/languages/eng.m3u` â€” active=`16`, reliability=`100.0%`, active_days=`0.0`
- `https://feeds.intoday.in/aajtak/api/aajtakhd/master.m3u8` â€” active=`11`, reliability=`20.0%`, active_days=`9.41`
- `https://iptv-org.github.io/iptv/languages/ben.m3u` â€” active=`10`, reliability=`100.0%`, active_days=`0.0`
- `https://account19.livebox.co.in/Anandabarta2hls/live.m3u8` â€” active=`10`, reliability=`100.0%`, active_days=`0.0`
- `https://da86m1sqpm3o0.cloudfront.net/28072023/smil:starjalsha.smil/chunklist_b1928000.m3u8` â€” active=`8`, reliability=`100.0%`, active_days=`0.0`
- `https://raw.githubusercontent.com/iptv-org/iptv/master/streams/in.m3u` â€” active=`7`, reliability=`100.0%`, active_days=`0.0`
- `https://iptv-org.github.io/api/streams.json` â€” active=`7`, reliability=`25.0%`, active_days=`9.83`
- `https://iptv-org.github.io/iptv/countries/in.m3u` â€” active=`6`, reliability=`100.0%`, active_days=`0.0`
- `https://boishakhi.sonarbanglatv.com/boishakhi/boishakhitv/index.m3u8` â€” active=`6`, reliability=`100.0%`, active_days=`0.0`
- `https://dbcanada.sonarbanglatv.com/azantv/atv/index.m3u8` â€” active=`4`, reliability=`100.0%`, active_days=`0.0`
