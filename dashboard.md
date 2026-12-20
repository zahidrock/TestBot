# IPTV Historical Performance Dashboard

- **Updated At:** `2026-12-20 23:24:46 UTC` (`1797809086`)

## Granular Stream & Identity Breakdown

| Metric | Count | Notes / Scope |
| :--- | :---: | :--- |
| **Active Streams** | `179` | Current playlist entries |
| **Unique Primary Channels** | `173` | Distinct primary channels selected |
| **Unique Channel Identities** | `173` | Distinct canonical channel IDs |
| **Unique Playable Stream URLs** | `179` | Deduplicated playable stream URLs |
| **Verified Streams** | `179` | Passed full verification pipeline |
| **Recently Verified Streams** | `472` | Verified within `24.0h` window |
| **Temporarily Unavailable Streams** | `35` | Transient errors, timeouts, or backoff |
| **Permanently Dead Streams** | `7` | Dead / 404 / 410 / malformed streams |
| **DRM-Protected Streams** | `0` | Widevine / PlayReady / Sample-AES / CENC |
| **Authentication-Required Streams** | `13` | Auth / login / token / 401 / 403 required |

## FAST Premium-Brand Verification Audit
- **Verified FAST Premium-Brand Streams:** `27`
- **Verification Criteria:** Non-DRM playable stream (HLS/DASH/TS/Media) without auth/login wall; matched against curated FAST premium brand list
- **Last Verified Timestamp:** `2026-12-20 23:24:46 UTC`

## Rolling Window Averages
- **7-Day Avg Active Channels:** `1113.9` (13 runs)
- **30-Day Avg Active Channels:** `671.9` (26 runs)
- **90-Day Avg Active Channels:** `671.9` (26 runs)

## Most Reliable Channels (30 Days)
- **0**: `100.0%` uptime (26/26 runs)
- **Chunks**: `100.0%` uptime (26/26 runs)
- **Index**: `100.0%` uptime (26/26 runs)
- **Mono**: `100.0%` uptime (26/26 runs)
- **Россия 1**: `100.0%` uptime (26/26 runs)
- **Playlist**: `92.3%` uptime (24/26 runs)
- **2**: `88.5%` uptime (23/26 runs)

## Frequently Offline / Recovering Channels (30 Days)
- **9XM**: `46.2%` uptime, recoveries=`5`
- **DD Bangla**: `46.2%` uptime, recoveries=`5`
- **Sangeet Bangla**: `46.2%` uptime, recoveries=`5`
- **Zee Bangla (Backup 1)**: `50.0%` uptime, recoveries=`5`
- **Playlist**: `92.3%` uptime, recoveries=`5`
- **0**: `100.0%` uptime, recoveries=`5`
- **Россия 1**: `100.0%` uptime, recoveries=`5`
- **Chunks**: `100.0%` uptime, recoveries=`5`
- **Index**: `100.0%` uptime, recoveries=`5`
- **Mono**: `100.0%` uptime, recoveries=`5`

## Top Performing Sources
- `https://iptv-org.github.io/iptv/categories/movies.m3u` ÃƒÂ¢Ã¢â€šÂ¬Ã¢â‚¬Â active=`93`, reliability=`50.0%`, active_days=`0.78`
- `https://livestream.telvue.com/riflecmttv2/f7b44cfafd5c52223d5498196c8a2e7b.sdp/playlist.m3u8` ÃƒÂ¢Ã¢â€šÂ¬Ã¢â‚¬Â active=`3`, reliability=`100.0%`, active_days=`0.0`
- `https://tvsen3.aynaott.com/EuEy5mBW/index.m3u8` ÃƒÂ¢Ã¢â€šÂ¬Ã¢â‚¬Â active=`2`, reliability=`78.6%`, active_days=`3.46`
- `https://30a-tv.com/feeds/vidaa/golf.m3u8` ÃƒÂ¢Ã¢â€šÂ¬Ã¢â‚¬Â active=`1`, reliability=`100.0%`, active_days=`2.79`
- `https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/434870/234891297/9df615a39d0ea2c1ebefc9976ea482dc/hls-v2/512-00408.ts` ÃƒÂ¢Ã¢â€šÂ¬Ã¢â‚¬Â active=`1`, reliability=`100.0%`, active_days=`0.0`
- `https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/434870/234891297/9df615a39d0ea2c1ebefc9976ea482dc/hls-v2/512-00402.ts` ÃƒÂ¢Ã¢â€šÂ¬Ã¢â‚¬Â active=`1`, reliability=`100.0%`, active_days=`0.0`
- `http://hz1.teleport.cc/HLS/SD8.ts` ÃƒÂ¢Ã¢â€šÂ¬Ã¢â‚¬Â active=`1`, reliability=`100.0%`, active_days=`0.0`
- `https://a-cdn.klowdtv.com/live1/smc_720p/l_91_17142000_84433.ts` ÃƒÂ¢Ã¢â€šÂ¬Ã¢â‚¬Â active=`1`, reliability=`100.0%`, active_days=`0.0`
- `https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/434870/234891297/9df615a39d0ea2c1ebefc9976ea482dc/hls-v2/1200-00409.ts` ÃƒÂ¢Ã¢â€šÂ¬Ã¢â‚¬Â active=`1`, reliability=`100.0%`, active_days=`0.0`
- `https://a-cdn.klowdtv.com/live1/smc_720p/l_91_17160000_84436.ts` ÃƒÂ¢Ã¢â€šÂ¬Ã¢â‚¬Â active=`1`, reliability=`100.0%`, active_days=`0.0`
