# IPTV Historical Performance Dashboard

- **Updated At:** `2026-12-27 14:12:15 UTC` (`1798380735`)

## Granular Stream & Identity Breakdown

| Metric | Count | Notes / Scope |
| :--- | :---: | :--- |
| **Active Streams** | `892` | Current playlist entries |
| **Unique Primary Channels** | `597` | Distinct primary channels selected |
| **Unique Channel Identities** | `597` | Distinct canonical channel IDs |
| **Unique Playable Stream URLs** | `892` | Deduplicated playable stream URLs |
| **Verified Streams** | `892` | Passed full verification pipeline |
| **Recently Verified Streams** | `339` | Verified within `24.0h` window |
| **Temporarily Unavailable Streams** | `38` | Transient errors, timeouts, or backoff |
| **Permanently Dead Streams** | `32` | Dead / 404 / 410 / malformed streams |
| **DRM-Protected Streams** | `0` | Widevine / PlayReady / Sample-AES / CENC |
| **Authentication-Required Streams** | `22` | Auth / login / token / 401 / 403 required |

## FAST Premium-Brand Verification Audit
- **Verified FAST Premium-Brand Streams:** `118`
- **Verification Criteria:** Non-DRM playable stream (HLS/DASH/TS/Media) without auth/login wall; matched against curated FAST premium brand list
- **Last Verified Timestamp:** `2026-12-27 14:12:15 UTC`

## Rolling Window Averages
- **7-Day Avg Active Channels:** `391.5` (17 runs)
- **30-Day Avg Active Channels:** `602.7` (39 runs)
- **90-Day Avg Active Channels:** `602.7` (39 runs)

## Most Reliable Channels (30 Days)
- **Россия 1 HD**: `87.2%` uptime (34/39 runs)

## Frequently Offline / Recovering Channels (30 Days)
- **Ziggo Sport 3 (1080p)**: `23.1%` uptime, recoveries=`5`
- **24 TV (1080p)**: `20.5%` uptime, recoveries=`4`
- **Tennis Channel +2 (720p)**: `25.6%` uptime, recoveries=`4`
- **Maverick Black Cinema**: `28.2%` uptime, recoveries=`4`
- **NTV**: `38.5%` uptime, recoveries=`4`
- **Espntheocho**: `41.0%` uptime, recoveries=`4`
- **Sony Max**: `10.3%` uptime, recoveries=`3`
- **TVR Sport (1440p)**: `20.5%` uptime, recoveries=`3`
- **All Time Movies**: `20.5%` uptime, recoveries=`3`
- **Trace Sport Stars SD**: `23.1%` uptime, recoveries=`3`

## Top Performing Sources
- `https://raw.githubusercontent.com/iptv-org/iptv/master/streams/in.m3u` - active=`114`, reliability=`41.7%`, active_days=`6.76`
- `https://livestream.telvue.com/riflecmttv2/f7b44cfafd5c52223d5498196c8a2e7b.sdp/playlist.m3u8` - active=`3`, reliability=`100.0%`, active_days=`0.0`
- `https://tvsen3.aynaott.com/EuEy5mBW/index.m3u8` - active=`2`, reliability=`78.6%`, active_days=`3.46`
- `https://30a-tv.com/feeds/vidaa/golf.m3u8` - active=`1`, reliability=`100.0%`, active_days=`2.79`
- `https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/434870/234891297/9df615a39d0ea2c1ebefc9976ea482dc/hls-v2/512-00408.ts` - active=`1`, reliability=`100.0%`, active_days=`0.0`
- `https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/434870/234891297/9df615a39d0ea2c1ebefc9976ea482dc/hls-v2/512-00402.ts` - active=`1`, reliability=`100.0%`, active_days=`0.0`
- `http://hz1.teleport.cc/HLS/SD8.ts` - active=`1`, reliability=`100.0%`, active_days=`0.0`
- `https://a-cdn.klowdtv.com/live1/smc_720p/l_91_17142000_84433.ts` - active=`1`, reliability=`100.0%`, active_days=`0.0`
- `https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/434870/234891297/9df615a39d0ea2c1ebefc9976ea482dc/hls-v2/1200-00409.ts` - active=`1`, reliability=`100.0%`, active_days=`0.0`
- `https://a-cdn.klowdtv.com/live1/smc_720p/l_91_17160000_84436.ts` - active=`1`, reliability=`100.0%`, active_days=`0.0`
