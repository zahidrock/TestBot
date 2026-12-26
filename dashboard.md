# IPTV Historical Performance Dashboard

- **Updated At:** `2026-12-26 06:57:12 UTC` (`1798268232`)

## Granular Stream & Identity Breakdown

| Metric | Count | Notes / Scope |
| :--- | :---: | :--- |
| **Active Streams** | `672` | Current playlist entries |
| **Unique Primary Channels** | `547` | Distinct primary channels selected |
| **Unique Channel Identities** | `547` | Distinct canonical channel IDs |
| **Unique Playable Stream URLs** | `672` | Deduplicated playable stream URLs |
| **Verified Streams** | `672` | Passed full verification pipeline |
| **Recently Verified Streams** | `266` | Verified within `24.0h` window |
| **Temporarily Unavailable Streams** | `91` | Transient errors, timeouts, or backoff |
| **Permanently Dead Streams** | `30` | Dead / 404 / 410 / malformed streams |
| **DRM-Protected Streams** | `0` | Widevine / PlayReady / Sample-AES / CENC |
| **Authentication-Required Streams** | `28` | Auth / login / token / 401 / 403 required |

## FAST Premium-Brand Verification Audit
- **Verified FAST Premium-Brand Streams:** `59`
- **Verification Criteria:** Non-DRM playable stream (HLS/DASH/TS/Media) without auth/login wall; matched against curated FAST premium brand list
- **Last Verified Timestamp:** `2026-12-26 06:57:12 UTC`

## Rolling Window Averages
- **7-Day Avg Active Channels:** `373.4` (14 runs)
- **30-Day Avg Active Channels:** `580.4` (33 runs)
- **90-Day Avg Active Channels:** `580.4` (33 runs)

## Most Reliable Channels (30 Days)

## Frequently Offline / Recovering Channels (30 Days)
- **Cartoon Network (United Kingdom) (1080p)**: `39.4%` uptime, recoveries=`5`
- **Ziggo Sport 3 (1080p)**: `24.2%` uptime, recoveries=`4`
- **Tennis Channel +2 (720p)**: `30.3%` uptime, recoveries=`4`
- **Maverick Black Cinema**: `33.3%` uptime, recoveries=`4`
- **Espntheocho**: `48.5%` uptime, recoveries=`4`
- **TVR Sport (1440p)**: `24.2%` uptime, recoveries=`3`
- **Trace Sport Stars SD**: `27.3%` uptime, recoveries=`3`
- **Deepto TV**: `33.3%` uptime, recoveries=`3`
- **Nickelodeon (Czech Republic)**: `33.3%` uptime, recoveries=`3`
- **Aclco**: `45.5%` uptime, recoveries=`3`

## Top Performing Sources
- `https://raw.githubusercontent.com/Free-TV/IPTV/master/playlist.m3u8` - active=`55`, reliability=`20.0%`, active_days=`5.87`
- `https://iptv-org.github.io/iptv/categories/kids.m3u` - active=`7`, reliability=`20.0%`, active_days=`5.87`
- `discovered_imported.m3u` - active=`4`, reliability=`12.5%`, active_days=`12.68`
- `https://livestream.telvue.com/riflecmttv2/f7b44cfafd5c52223d5498196c8a2e7b.sdp/playlist.m3u8` - active=`3`, reliability=`100.0%`, active_days=`0.0`
- `https://tvsen3.aynaott.com/EuEy5mBW/index.m3u8` - active=`2`, reliability=`78.6%`, active_days=`3.46`
- `https://30a-tv.com/feeds/vidaa/golf.m3u8` - active=`1`, reliability=`100.0%`, active_days=`2.79`
- `https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/434870/234891297/9df615a39d0ea2c1ebefc9976ea482dc/hls-v2/512-00408.ts` - active=`1`, reliability=`100.0%`, active_days=`0.0`
- `https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/434870/234891297/9df615a39d0ea2c1ebefc9976ea482dc/hls-v2/512-00402.ts` - active=`1`, reliability=`100.0%`, active_days=`0.0`
- `http://hz1.teleport.cc/HLS/SD8.ts` - active=`1`, reliability=`100.0%`, active_days=`0.0`
- `https://a-cdn.klowdtv.com/live1/smc_720p/l_91_17142000_84433.ts` - active=`1`, reliability=`100.0%`, active_days=`0.0`
