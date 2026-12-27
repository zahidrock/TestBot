# IPTV Historical Performance Dashboard

- **Updated At:** `2026-12-27 04:58:14 UTC` (`1798347494`)

## Granular Stream & Identity Breakdown

| Metric | Count | Notes / Scope |
| :--- | :---: | :--- |
| **Active Streams** | `919` | Current playlist entries |
| **Unique Primary Channels** | `768` | Distinct primary channels selected |
| **Unique Channel Identities** | `768` | Distinct canonical channel IDs |
| **Unique Playable Stream URLs** | `919` | Deduplicated playable stream URLs |
| **Verified Streams** | `919` | Passed full verification pipeline |
| **Recently Verified Streams** | `509` | Verified within `24.0h` window |
| **Temporarily Unavailable Streams** | `105` | Transient errors, timeouts, or backoff |
| **Permanently Dead Streams** | `41` | Dead / 404 / 410 / malformed streams |
| **DRM-Protected Streams** | `0` | Widevine / PlayReady / Sample-AES / CENC |
| **Authentication-Required Streams** | `56` | Auth / login / token / 401 / 403 required |

## FAST Premium-Brand Verification Audit
- **Verified FAST Premium-Brand Streams:** `138`
- **Verification Criteria:** Non-DRM playable stream (HLS/DASH/TS/Media) without auth/login wall; matched against curated FAST premium brand list
- **Last Verified Timestamp:** `2026-12-27 04:58:14 UTC`

## Rolling Window Averages
- **7-Day Avg Active Channels:** `415.1` (17 runs)
- **30-Day Avg Active Channels:** `600.7` (37 runs)
- **90-Day Avg Active Channels:** `600.7` (37 runs)

## Most Reliable Channels (30 Days)
- **Россия 1 HD**: `86.5%` uptime (32/37 runs)

## Frequently Offline / Recovering Channels (30 Days)
- **Ziggo Sport 3 (1080p)**: `24.3%` uptime, recoveries=`5`
- **Tennis Channel +2 (720p)**: `27.0%` uptime, recoveries=`4`
- **Maverick Black Cinema**: `29.7%` uptime, recoveries=`4`
- **NTV**: `35.1%` uptime, recoveries=`4`
- **Espntheocho**: `43.2%` uptime, recoveries=`4`
- **Sony Max (Backup 1)**: `10.8%` uptime, recoveries=`3`
- **TVR Sport (1440p)**: `21.6%` uptime, recoveries=`3`
- **Trace Sport Stars SD**: `24.3%` uptime, recoveries=`3`
- **RTV (Ecuador) (720p) [Not 24/7]**: `32.4%` uptime, recoveries=`3`
- **Aclco**: `40.5%` uptime, recoveries=`3`

## Top Performing Sources
- `https://livestream.telvue.com/riflecmttv2/f7b44cfafd5c52223d5498196c8a2e7b.sdp/playlist.m3u8` - active=`3`, reliability=`100.0%`, active_days=`0.0`
- `https://iptv-org.github.io/iptv/categories/kids.m3u` - active=`3`, reliability=`55.6%`, active_days=`6.79`
- `https://tvsen3.aynaott.com/EuEy5mBW/index.m3u8` - active=`2`, reliability=`78.6%`, active_days=`3.46`
- `https://raw.githubusercontent.com/Free-TV/IPTV/master/playlist.m3u8` - active=`2`, reliability=`55.6%`, active_days=`6.79`
- `https://raw.githubusercontent.com/iptv-org/iptv/master/streams/in.m3u` - active=`2`, reliability=`30.0%`, active_days=`6.38`
- `https://30a-tv.com/feeds/vidaa/golf.m3u8` - active=`1`, reliability=`100.0%`, active_days=`2.79`
- `https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/434870/234891297/9df615a39d0ea2c1ebefc9976ea482dc/hls-v2/512-00408.ts` - active=`1`, reliability=`100.0%`, active_days=`0.0`
- `https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/434870/234891297/9df615a39d0ea2c1ebefc9976ea482dc/hls-v2/512-00402.ts` - active=`1`, reliability=`100.0%`, active_days=`0.0`
- `http://hz1.teleport.cc/HLS/SD8.ts` - active=`1`, reliability=`100.0%`, active_days=`0.0`
- `https://a-cdn.klowdtv.com/live1/smc_720p/l_91_17142000_84433.ts` - active=`1`, reliability=`100.0%`, active_days=`0.0`
