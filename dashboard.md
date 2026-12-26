# IPTV Historical Performance Dashboard

- **Updated At:** `2026-12-26 14:03:34 UTC` (`1798293814`)

## Granular Stream & Identity Breakdown

| Metric | Count | Notes / Scope |
| :--- | :---: | :--- |
| **Active Streams** | `937` | Current playlist entries |
| **Unique Primary Channels** | `790` | Distinct primary channels selected |
| **Unique Channel Identities** | `790` | Distinct canonical channel IDs |
| **Unique Playable Stream URLs** | `937` | Deduplicated playable stream URLs |
| **Verified Streams** | `937` | Passed full verification pipeline |
| **Recently Verified Streams** | `422` | Verified within `24.0h` window |
| **Temporarily Unavailable Streams** | `76` | Transient errors, timeouts, or backoff |
| **Permanently Dead Streams** | `24` | Dead / 404 / 410 / malformed streams |
| **DRM-Protected Streams** | `0` | Widevine / PlayReady / Sample-AES / CENC |
| **Authentication-Required Streams** | `18` | Auth / login / token / 401 / 403 required |

## FAST Premium-Brand Verification Audit
- **Verified FAST Premium-Brand Streams:** `148`
- **Verification Criteria:** Non-DRM playable stream (HLS/DASH/TS/Media) without auth/login wall; matched against curated FAST premium brand list
- **Last Verified Timestamp:** `2026-12-26 14:03:34 UTC`

## Rolling Window Averages
- **7-Day Avg Active Channels:** `417.0` (16 runs)
- **30-Day Avg Active Channels:** `588.5` (35 runs)
- **90-Day Avg Active Channels:** `588.5` (35 runs)

## Most Reliable Channels (30 Days)
- **Россия 1 HD**: `85.7%` uptime (30/35 runs)

## Frequently Offline / Recovering Channels (30 Days)
- **Ziggo Sport 3 (1080p)**: `25.7%` uptime, recoveries=`5`
- **Cartoon Network**: `42.9%` uptime, recoveries=`5`
- **Tennis Channel +2 (720p)**: `28.6%` uptime, recoveries=`4`
- **Maverick Black Cinema**: `31.4%` uptime, recoveries=`4`
- **Espntheocho**: `45.7%` uptime, recoveries=`4`
- **TVR Sport (1440p)**: `22.9%` uptime, recoveries=`3`
- **Trace Sport Stars SD**: `25.7%` uptime, recoveries=`3`
- **NTV (Turkiye) (1080p)**: `31.4%` uptime, recoveries=`3`
- **Disney Channel (United States) (720p)**: `34.3%` uptime, recoveries=`3`
- **Deepto TV**: `37.1%` uptime, recoveries=`3`

## Top Performing Sources
- `https://raw.githubusercontent.com/Free-TV/IPTV/master/playlist.m3u8` - active=`82`, reliability=`42.9%`, active_days=`6.17`
- `https://livestream.telvue.com/riflecmttv2/f7b44cfafd5c52223d5498196c8a2e7b.sdp/playlist.m3u8` - active=`3`, reliability=`100.0%`, active_days=`0.0`
- `https://iptv-org.github.io/iptv/categories/kids.m3u` - active=`3`, reliability=`42.9%`, active_days=`6.17`
- `discovered_imported.m3u` - active=`3`, reliability=`22.2%`, active_days=`12.97`
- `https://tvsen3.aynaott.com/EuEy5mBW/index.m3u8` - active=`2`, reliability=`78.6%`, active_days=`3.46`
- `https://iptv-org.github.io/iptv/index.m3u` - active=`2`, reliability=`36.4%`, active_days=`6.39`
- `https://30a-tv.com/feeds/vidaa/golf.m3u8` - active=`1`, reliability=`100.0%`, active_days=`2.79`
- `https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/434870/234891297/9df615a39d0ea2c1ebefc9976ea482dc/hls-v2/512-00408.ts` - active=`1`, reliability=`100.0%`, active_days=`0.0`
- `https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/434870/234891297/9df615a39d0ea2c1ebefc9976ea482dc/hls-v2/512-00402.ts` - active=`1`, reliability=`100.0%`, active_days=`0.0`
- `http://hz1.teleport.cc/HLS/SD8.ts` - active=`1`, reliability=`100.0%`, active_days=`0.0`
