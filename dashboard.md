# IPTV Historical Performance Dashboard

- **Updated At:** `2026-12-27 06:41:39 UTC` (`1798353699`)

## Granular Stream & Identity Breakdown

| Metric | Count | Notes / Scope |
| :--- | :---: | :--- |
| **Active Streams** | `916` | Current playlist entries |
| **Unique Primary Channels** | `682` | Distinct primary channels selected |
| **Unique Channel Identities** | `682` | Distinct canonical channel IDs |
| **Unique Playable Stream URLs** | `916` | Deduplicated playable stream URLs |
| **Verified Streams** | `916` | Passed full verification pipeline |
| **Recently Verified Streams** | `452` | Verified within `24.0h` window |
| **Temporarily Unavailable Streams** | `37` | Transient errors, timeouts, or backoff |
| **Permanently Dead Streams** | `24` | Dead / 404 / 410 / malformed streams |
| **DRM-Protected Streams** | `0` | Widevine / PlayReady / Sample-AES / CENC |
| **Authentication-Required Streams** | `18` | Auth / login / token / 401 / 403 required |

## FAST Premium-Brand Verification Audit
- **Verified FAST Premium-Brand Streams:** `121`
- **Verification Criteria:** Non-DRM playable stream (HLS/DASH/TS/Media) without auth/login wall; matched against curated FAST premium brand list
- **Last Verified Timestamp:** `2026-12-27 06:41:39 UTC`

## Rolling Window Averages
- **7-Day Avg Active Channels:** `378.1` (17 runs)
- **30-Day Avg Active Channels:** `602.8` (38 runs)
- **90-Day Avg Active Channels:** `602.8` (38 runs)

## Most Reliable Channels (30 Days)
- **Россия 1 HD**: `86.8%` uptime (33/38 runs)

## Frequently Offline / Recovering Channels (30 Days)
- **Ziggo Sport 3 (1080p)**: `23.7%` uptime, recoveries=`5`
- **Tennis Channel +2 (720p)**: `26.3%` uptime, recoveries=`4`
- **Maverick Black Cinema**: `28.9%` uptime, recoveries=`4`
- **NTV**: `36.8%` uptime, recoveries=`4`
- **Espntheocho**: `42.1%` uptime, recoveries=`4`
- **Sony Max**: `10.5%` uptime, recoveries=`3`
- **24 TV (1080p)**: `18.4%` uptime, recoveries=`3`
- **All Time Movies**: `18.4%` uptime, recoveries=`3`
- **TVR Sport (1440p)**: `21.1%` uptime, recoveries=`3`
- **Trace Sport Stars SD**: `23.7%` uptime, recoveries=`3`

## Top Performing Sources
- `https://raw.githubusercontent.com/iptv-org/iptv/master/streams/in.m3u` - active=`128`, reliability=`36.4%`, active_days=`6.45`
- `https://livestream.telvue.com/riflecmttv2/f7b44cfafd5c52223d5498196c8a2e7b.sdp/playlist.m3u8` - active=`3`, reliability=`100.0%`, active_days=`0.0`
- `https://tvsen3.aynaott.com/EuEy5mBW/index.m3u8` - active=`2`, reliability=`78.6%`, active_days=`3.46`
- `https://30a-tv.com/feeds/vidaa/golf.m3u8` - active=`1`, reliability=`100.0%`, active_days=`2.79`
- `https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/434870/234891297/9df615a39d0ea2c1ebefc9976ea482dc/hls-v2/512-00408.ts` - active=`1`, reliability=`100.0%`, active_days=`0.0`
- `https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/434870/234891297/9df615a39d0ea2c1ebefc9976ea482dc/hls-v2/512-00402.ts` - active=`1`, reliability=`100.0%`, active_days=`0.0`
- `http://hz1.teleport.cc/HLS/SD8.ts` - active=`1`, reliability=`100.0%`, active_days=`0.0`
- `https://a-cdn.klowdtv.com/live1/smc_720p/l_91_17142000_84433.ts` - active=`1`, reliability=`100.0%`, active_days=`0.0`
- `https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/434870/234891297/9df615a39d0ea2c1ebefc9976ea482dc/hls-v2/1200-00409.ts` - active=`1`, reliability=`100.0%`, active_days=`0.0`
- `https://a-cdn.klowdtv.com/live1/smc_720p/l_91_17160000_84436.ts` - active=`1`, reliability=`100.0%`, active_days=`0.0`
