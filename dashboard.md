# IPTV Historical Performance Dashboard

- **Updated At:** `2026-12-20 15:39:26 UTC` (`1797781166`)

## Granular Stream & Identity Breakdown

| Metric | Count | Notes / Scope |
| :--- | :---: | :--- |
| **Active Streams** | `305` | Current playlist entries |
| **Unique Primary Channels** | `278` | Distinct primary channels selected |
| **Unique Channel Identities** | `278` | Distinct canonical channel IDs |
| **Unique Playable Stream URLs** | `305` | Deduplicated playable stream URLs |
| **Verified Streams** | `305` | Passed full verification pipeline |
| **Recently Verified Streams** | `288` | Verified within `24.0h` window |
| **Temporarily Unavailable Streams** | `0` | Transient errors, timeouts, or backoff |
| **Permanently Dead Streams** | `0` | Dead / 404 / 410 / malformed streams |
| **DRM-Protected Streams** | `0` | Widevine / PlayReady / Sample-AES / CENC |
| **Authentication-Required Streams** | `0` | Auth / login / token / 401 / 403 required |

## FAST Premium-Brand Verification Audit
- **Verified FAST Premium-Brand Streams:** `44`
- **Verification Criteria:** Non-DRM playable stream (HLS/DASH/TS/Media) without auth/login wall; matched against curated FAST premium brand list
- **Last Verified Timestamp:** `2026-12-20 15:39:26 UTC`

## Rolling Window Averages
- **7-Day Avg Active Channels:** `1413.8` (10 runs)
- **30-Day Avg Active Channels:** `744.6` (23 runs)
- **90-Day Avg Active Channels:** `744.6` (23 runs)

## Most Reliable Channels (30 Days)
- **0**: `100.0%` uptime (23/23 runs)
- **2**: `100.0%` uptime (23/23 runs)
- **Chunks**: `100.0%` uptime (23/23 runs)
- **Index HD**: `100.0%` uptime (23/23 runs)
- **Mono**: `100.0%` uptime (23/23 runs)
- **Playlist**: `100.0%` uptime (23/23 runs)
- **Россия 1**: `100.0%` uptime (23/23 runs)
- **3**: `95.7%` uptime (22/23 runs)
- **Master**: `95.7%` uptime (22/23 runs)
- **227 1**: `91.3%` uptime (21/23 runs)

## Frequently Offline / Recovering Channels (30 Days)
- **9XM**: `52.2%` uptime, recoveries=`5`
- **DD Bangla**: `52.2%` uptime, recoveries=`5`
- **Sangeet Bangla**: `52.2%` uptime, recoveries=`5`
- **Dhoom Music**: `47.8%` uptime, recoveries=`4`
- **Rupasi Bangla**: `47.8%` uptime, recoveries=`4`
- **Jalsha Bangla BD**: `47.8%` uptime, recoveries=`4`
- **Zee Bangla (Backup 1)**: `52.2%` uptime, recoveries=`4`
- **Playlist**: `100.0%` uptime, recoveries=`4`
- **Sony Max (Backup 1)**: `43.5%` uptime, recoveries=`3`
- **Zee Bangla Cinema**: `43.5%` uptime, recoveries=`3`

## Top Performing Sources
- `https://livestream.telvue.com/riflecmttv2/f7b44cfafd5c52223d5498196c8a2e7b.sdp/playlist.m3u8` â€” active=`3`, reliability=`100.0%`, active_days=`0.0`
- `https://tvsen3.aynaott.com/EuEy5mBW/index.m3u8` â€” active=`2`, reliability=`78.6%`, active_days=`3.46`
- `https://30a-tv.com/feeds/vidaa/golf.m3u8` â€” active=`1`, reliability=`100.0%`, active_days=`2.79`
- `https://iptv-org.github.io/iptv/categories/sports.m3u` â€” active=`1`, reliability=`100.0%`, active_days=`0.41`
- `https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/434870/234891297/9df615a39d0ea2c1ebefc9976ea482dc/hls-v2/512-00408.ts` â€” active=`1`, reliability=`100.0%`, active_days=`0.0`
- `https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/434870/234891297/9df615a39d0ea2c1ebefc9976ea482dc/hls-v2/512-00402.ts` â€” active=`1`, reliability=`100.0%`, active_days=`0.0`
- `http://hz1.teleport.cc/HLS/SD8.ts` â€” active=`1`, reliability=`100.0%`, active_days=`0.0`
- `https://a-cdn.klowdtv.com/live1/smc_720p/l_91_17142000_84433.ts` â€” active=`1`, reliability=`100.0%`, active_days=`0.0`
- `https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/434870/234891297/9df615a39d0ea2c1ebefc9976ea482dc/hls-v2/1200-00409.ts` â€” active=`1`, reliability=`100.0%`, active_days=`0.0`
- `https://a-cdn.klowdtv.com/live1/smc_720p/l_91_17160000_84436.ts` â€” active=`1`, reliability=`100.0%`, active_days=`0.0`
