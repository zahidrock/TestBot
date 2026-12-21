# IPTV Historical Performance Dashboard

- **Updated At:** `2026-12-21 06:09:53 UTC` (`1797833393`)

## Granular Stream & Identity Breakdown

| Metric | Count | Notes / Scope |
| :--- | :---: | :--- |
| **Active Streams** | `144` | Current playlist entries |
| **Unique Primary Channels** | `138` | Distinct primary channels selected |
| **Unique Channel Identities** | `138` | Distinct canonical channel IDs |
| **Unique Playable Stream URLs** | `144` | Deduplicated playable stream URLs |
| **Verified Streams** | `144` | Passed full verification pipeline |
| **Recently Verified Streams** | `244` | Verified within `24.0h` window |
| **Temporarily Unavailable Streams** | `24` | Transient errors, timeouts, or backoff |
| **Permanently Dead Streams** | `8` | Dead / 404 / 410 / malformed streams |
| **DRM-Protected Streams** | `0` | Widevine / PlayReady / Sample-AES / CENC |
| **Authentication-Required Streams** | `18` | Auth / login / token / 401 / 403 required |

## FAST Premium-Brand Verification Audit
- **Verified FAST Premium-Brand Streams:** `36`
- **Verification Criteria:** Non-DRM playable stream (HLS/DASH/TS/Media) without auth/login wall; matched against curated FAST premium brand list
- **Last Verified Timestamp:** `2026-12-21 06:09:53 UTC`

## Rolling Window Averages
- **7-Day Avg Active Channels:** `1035.5` (14 runs)
- **30-Day Avg Active Channels:** `634.7` (28 runs)
- **90-Day Avg Active Channels:** `634.7` (28 runs)

## Most Reliable Channels (30 Days)
- **0**: `92.9%` uptime (26/28 runs)
- **Chunks**: `92.9%` uptime (26/28 runs)
- **Index**: `92.9%` uptime (26/28 runs)
- **Mono**: `92.9%` uptime (26/28 runs)
- **Россия 1**: `92.9%` uptime (26/28 runs)
- **Playlist**: `85.7%` uptime (24/28 runs)

## Frequently Offline / Recovering Channels (30 Days)
- **9XM**: `42.9%` uptime, recoveries=`5`
- **DD Bangla**: `42.9%` uptime, recoveries=`5`
- **Sangeet Bangla**: `42.9%` uptime, recoveries=`5`
- **Zee Bangla (Backup 1)**: `46.4%` uptime, recoveries=`5`
- **Playlist**: `85.7%` uptime, recoveries=`5`
- **0**: `92.9%` uptime, recoveries=`5`
- **Россия 1**: `92.9%` uptime, recoveries=`5`
- **Chunks**: `92.9%` uptime, recoveries=`5`
- **Index**: `92.9%` uptime, recoveries=`5`
- **Mono**: `92.9%` uptime, recoveries=`5`

## Top Performing Sources
- `https://iptv-org.github.io/iptv/categories/sports.m3u` ÃƒÂ¢Ã¢â€šÂ¬Ã¢â‚¬Â active=`56`, reliability=`57.1%`, active_days=`1.02`
- `https://iptv-org.github.io/iptv/categories/movies.m3u` ÃƒÂ¢Ã¢â€šÂ¬Ã¢â‚¬Â active=`23`, reliability=`66.7%`, active_days=`1.06`
- `https://livestream.telvue.com/riflecmttv2/f7b44cfafd5c52223d5498196c8a2e7b.sdp/playlist.m3u8` ÃƒÂ¢Ã¢â€šÂ¬Ã¢â‚¬Â active=`3`, reliability=`100.0%`, active_days=`0.0`
- `https://tvsen3.aynaott.com/EuEy5mBW/index.m3u8` ÃƒÂ¢Ã¢â€šÂ¬Ã¢â‚¬Â active=`2`, reliability=`78.6%`, active_days=`3.46`
- `https://30a-tv.com/feeds/vidaa/golf.m3u8` ÃƒÂ¢Ã¢â€šÂ¬Ã¢â‚¬Â active=`1`, reliability=`100.0%`, active_days=`2.79`
- `https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/434870/234891297/9df615a39d0ea2c1ebefc9976ea482dc/hls-v2/512-00408.ts` ÃƒÂ¢Ã¢â€šÂ¬Ã¢â‚¬Â active=`1`, reliability=`100.0%`, active_days=`0.0`
- `https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/434870/234891297/9df615a39d0ea2c1ebefc9976ea482dc/hls-v2/512-00402.ts` ÃƒÂ¢Ã¢â€šÂ¬Ã¢â‚¬Â active=`1`, reliability=`100.0%`, active_days=`0.0`
- `http://hz1.teleport.cc/HLS/SD8.ts` ÃƒÂ¢Ã¢â€šÂ¬Ã¢â‚¬Â active=`1`, reliability=`100.0%`, active_days=`0.0`
- `https://a-cdn.klowdtv.com/live1/smc_720p/l_91_17142000_84433.ts` ÃƒÂ¢Ã¢â€šÂ¬Ã¢â‚¬Â active=`1`, reliability=`100.0%`, active_days=`0.0`
- `https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/434870/234891297/9df615a39d0ea2c1ebefc9976ea482dc/hls-v2/1200-00409.ts` ÃƒÂ¢Ã¢â€šÂ¬Ã¢â‚¬Â active=`1`, reliability=`100.0%`, active_days=`0.0`
