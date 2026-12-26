# IPTV Historical Performance Dashboard

- **Updated At:** `2026-12-26 05:44:04 UTC` (`1798263844`)

## Granular Stream & Identity Breakdown

| Metric | Count | Notes / Scope |
| :--- | :---: | :--- |
| **Active Streams** | `613` | Current playlist entries |
| **Unique Primary Channels** | `513` | Distinct primary channels selected |
| **Unique Channel Identities** | `513` | Distinct canonical channel IDs |
| **Unique Playable Stream URLs** | `613` | Deduplicated playable stream URLs |
| **Verified Streams** | `613` | Passed full verification pipeline |
| **Recently Verified Streams** | `192` | Verified within `24.0h` window |
| **Temporarily Unavailable Streams** | `46` | Transient errors, timeouts, or backoff |
| **Permanently Dead Streams** | `22` | Dead / 404 / 410 / malformed streams |
| **DRM-Protected Streams** | `0` | Widevine / PlayReady / Sample-AES / CENC |
| **Authentication-Required Streams** | `13` | Auth / login / token / 401 / 403 required |

## FAST Premium-Brand Verification Audit
- **Verified FAST Premium-Brand Streams:** `107`
- **Verification Criteria:** Non-DRM playable stream (HLS/DASH/TS/Media) without auth/login wall; matched against curated FAST premium brand list
- **Last Verified Timestamp:** `2026-12-26 05:44:04 UTC`

## Rolling Window Averages
- **7-Day Avg Active Channels:** `360.1` (13 runs)
- **30-Day Avg Active Channels:** `581.4` (32 runs)
- **90-Day Avg Active Channels:** `581.4` (32 runs)

## Most Reliable Channels (30 Days)

## Frequently Offline / Recovering Channels (30 Days)
- **Cartoon Network (Turkiye)**: `37.5%` uptime, recoveries=`5`
- **Tennis Channel +2 (720p)**: `31.2%` uptime, recoveries=`4`
- **Maverick Black Cinema**: `34.4%` uptime, recoveries=`4`
- **Espntheocho**: `50.0%` uptime, recoveries=`4`
- **Ziggo Sport 2 (1080p)**: `21.9%` uptime, recoveries=`3`
- **TVR Sport (1440p)**: `25.0%` uptime, recoveries=`3`
- **Trace Sport Stars SD**: `28.1%` uptime, recoveries=`3`
- **Deepto TV**: `31.2%` uptime, recoveries=`3`
- **Nickelodeon (Brazil) (480p)**: `31.2%` uptime, recoveries=`3`
- **Aclco**: `46.9%` uptime, recoveries=`3`

## Top Performing Sources
- `https://iptv-org.github.io/iptv/index.m3u` - active=`136`, reliability=`25.0%`, active_days=`6.04`
- `discovered_imported.m3u` - active=`16`, reliability=`6.7%`, active_days=`12.63`
- `https://iptv-org.github.io/iptv/categories/movies.m3u` - active=`8`, reliability=`70.0%`, active_days=`6.04`
- `https://livestream.telvue.com/riflecmttv2/f7b44cfafd5c52223d5498196c8a2e7b.sdp/playlist.m3u8` - active=`3`, reliability=`100.0%`, active_days=`0.0`
- `https://tvsen3.aynaott.com/EuEy5mBW/index.m3u8` - active=`2`, reliability=`78.6%`, active_days=`3.46`
- `https://30a-tv.com/feeds/vidaa/golf.m3u8` - active=`1`, reliability=`100.0%`, active_days=`2.79`
- `https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/434870/234891297/9df615a39d0ea2c1ebefc9976ea482dc/hls-v2/512-00408.ts` - active=`1`, reliability=`100.0%`, active_days=`0.0`
- `https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/434870/234891297/9df615a39d0ea2c1ebefc9976ea482dc/hls-v2/512-00402.ts` - active=`1`, reliability=`100.0%`, active_days=`0.0`
- `http://hz1.teleport.cc/HLS/SD8.ts` - active=`1`, reliability=`100.0%`, active_days=`0.0`
- `https://a-cdn.klowdtv.com/live1/smc_720p/l_91_17142000_84433.ts` - active=`1`, reliability=`100.0%`, active_days=`0.0`
