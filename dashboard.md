# IPTV Historical Performance Dashboard

- **Updated At:** `2026-12-20 22:01:33 UTC` (`1797804093`)

## Granular Stream & Identity Breakdown

| Metric | Count | Notes / Scope |
| :--- | :---: | :--- |
| **Active Streams** | `104` | Current playlist entries |
| **Unique Primary Channels** | `98` | Distinct primary channels selected |
| **Unique Channel Identities** | `98` | Distinct canonical channel IDs |
| **Unique Playable Stream URLs** | `104` | Deduplicated playable stream URLs |
| **Verified Streams** | `104` | Passed full verification pipeline |
| **Recently Verified Streams** | `386` | Verified within `24.0h` window |
| **Temporarily Unavailable Streams** | `28` | Transient errors, timeouts, or backoff |
| **Permanently Dead Streams** | `3` | Dead / 404 / 410 / malformed streams |
| **DRM-Protected Streams** | `0` | Widevine / PlayReady / Sample-AES / CENC |
| **Authentication-Required Streams** | `19` | Auth / login / token / 401 / 403 required |

## FAST Premium-Brand Verification Audit
- **Verified FAST Premium-Brand Streams:** `18`
- **Verification Criteria:** Non-DRM playable stream (HLS/DASH/TS/Media) without auth/login wall; matched against curated FAST premium brand list
- **Last Verified Timestamp:** `2026-12-20 22:01:33 UTC`

## Rolling Window Averages
- **7-Day Avg Active Channels:** `1192.2` (12 runs)
- **30-Day Avg Active Channels:** `691.8` (25 runs)
- **90-Day Avg Active Channels:** `691.8` (25 runs)

## Most Reliable Channels (30 Days)
- **0**: `100.0%` uptime (25/25 runs)
- **Chunks**: `100.0%` uptime (25/25 runs)
- **Index**: `100.0%` uptime (25/25 runs)
- **Mono**: `100.0%` uptime (25/25 runs)
- **Россия 1**: `100.0%` uptime (25/25 runs)
- **Playlist**: `96.0%` uptime (24/25 runs)
- **2**: `92.0%` uptime (23/25 runs)
- **3**: `88.0%` uptime (22/25 runs)
- **Master**: `88.0%` uptime (22/25 runs)

## Frequently Offline / Recovering Channels (30 Days)
- **9XM**: `48.0%` uptime, recoveries=`5`
- **DD Bangla**: `48.0%` uptime, recoveries=`5`
- **Sangeet Bangla**: `48.0%` uptime, recoveries=`5`
- **Zee Bangla (Backup 1)**: `52.0%` uptime, recoveries=`5`
- **Playlist**: `96.0%` uptime, recoveries=`5`
- **Dhoom Music**: `44.0%` uptime, recoveries=`4`
- **Rupasi Bangla**: `44.0%` uptime, recoveries=`4`
- **Jalsha Bangla BD**: `44.0%` uptime, recoveries=`4`
- **Cartoon Network**: `44.0%` uptime, recoveries=`4`
- **Maverick Black Cinema**: `44.0%` uptime, recoveries=`4`

## Top Performing Sources
- `https://iptv-org.github.io/iptv/categories/movies.m3u` â€” active=`93`, reliability=`33.3%`, active_days=`0.72`
- `https://livestream.telvue.com/riflecmttv2/f7b44cfafd5c52223d5498196c8a2e7b.sdp/playlist.m3u8` â€” active=`3`, reliability=`100.0%`, active_days=`0.0`
- `https://tvsen3.aynaott.com/EuEy5mBW/index.m3u8` â€” active=`2`, reliability=`78.6%`, active_days=`3.46`
- `https://30a-tv.com/feeds/vidaa/golf.m3u8` â€” active=`1`, reliability=`100.0%`, active_days=`2.79`
- `https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/434870/234891297/9df615a39d0ea2c1ebefc9976ea482dc/hls-v2/512-00408.ts` â€” active=`1`, reliability=`100.0%`, active_days=`0.0`
- `https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/434870/234891297/9df615a39d0ea2c1ebefc9976ea482dc/hls-v2/512-00402.ts` â€” active=`1`, reliability=`100.0%`, active_days=`0.0`
- `http://hz1.teleport.cc/HLS/SD8.ts` â€” active=`1`, reliability=`100.0%`, active_days=`0.0`
- `https://a-cdn.klowdtv.com/live1/smc_720p/l_91_17142000_84433.ts` â€” active=`1`, reliability=`100.0%`, active_days=`0.0`
- `https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/434870/234891297/9df615a39d0ea2c1ebefc9976ea482dc/hls-v2/1200-00409.ts` â€” active=`1`, reliability=`100.0%`, active_days=`0.0`
- `https://a-cdn.klowdtv.com/live1/smc_720p/l_91_17160000_84436.ts` â€” active=`1`, reliability=`100.0%`, active_days=`0.0`
