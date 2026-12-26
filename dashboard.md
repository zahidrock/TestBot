# IPTV Historical Performance Dashboard

- **Updated At:** `2026-12-26 10:23:07 UTC` (`1798280587`)

## Granular Stream & Identity Breakdown

| Metric | Count | Notes / Scope |
| :--- | :---: | :--- |
| **Active Streams** | `788` | Current playlist entries |
| **Unique Primary Channels** | `654` | Distinct primary channels selected |
| **Unique Channel Identities** | `654` | Distinct canonical channel IDs |
| **Unique Playable Stream URLs** | `788` | Deduplicated playable stream URLs |
| **Verified Streams** | `788` | Passed full verification pipeline |
| **Recently Verified Streams** | `329` | Verified within `24.0h` window |
| **Temporarily Unavailable Streams** | `76` | Transient errors, timeouts, or backoff |
| **Permanently Dead Streams** | `37` | Dead / 404 / 410 / malformed streams |
| **DRM-Protected Streams** | `0` | Widevine / PlayReady / Sample-AES / CENC |
| **Authentication-Required Streams** | `40` | Auth / login / token / 401 / 403 required |

## FAST Premium-Brand Verification Audit
- **Verified FAST Premium-Brand Streams:** `93`
- **Verification Criteria:** Non-DRM playable stream (HLS/DASH/TS/Media) without auth/login wall; matched against curated FAST premium brand list
- **Last Verified Timestamp:** `2026-12-26 10:23:07 UTC`

## Rolling Window Averages
- **7-Day Avg Active Channels:** `392.1` (15 runs)
- **30-Day Avg Active Channels:** `582.5` (34 runs)
- **90-Day Avg Active Channels:** `582.5` (34 runs)

## Most Reliable Channels (30 Days)
- **Россия 1 HD**: `85.3%` uptime (29/34 runs)

## Frequently Offline / Recovering Channels (30 Days)
- **Ziggo Sport 3 (1080p)**: `26.5%` uptime, recoveries=`5`
- **Cartoonnetworkhd**: `41.2%` uptime, recoveries=`5`
- **Tennis Channel +2 (720p)**: `29.4%` uptime, recoveries=`4`
- **Maverick Black Cinema**: `32.4%` uptime, recoveries=`4`
- **Espntheocho**: `47.1%` uptime, recoveries=`4`
- **TVR Sport (1440p)**: `23.5%` uptime, recoveries=`3`
- **Trace Sport Stars SD**: `26.5%` uptime, recoveries=`3`
- **NTV (Ivory Coast) (1080p) [Not 24/7]**: `29.4%` uptime, recoveries=`3`
- **Deepto TV**: `35.3%` uptime, recoveries=`3`
- **Nickelodeon (France) (720p)**: `35.3%` uptime, recoveries=`3`

## Top Performing Sources
- `https://raw.githubusercontent.com/Free-TV/IPTV/master/playlist.m3u8` - active=`51`, reliability=`33.3%`, active_days=`6.01`
- `https://livestream.telvue.com/riflecmttv2/f7b44cfafd5c52223d5498196c8a2e7b.sdp/playlist.m3u8` - active=`3`, reliability=`100.0%`, active_days=`0.0`
- `https://iptv-org.github.io/iptv/categories/sports.m3u` - active=`3`, reliability=`76.9%`, active_days=`6.19`
- `discovered_imported.m3u` - active=`3`, reliability=`17.6%`, active_days=`12.82`
- `https://tvsen3.aynaott.com/EuEy5mBW/index.m3u8` - active=`2`, reliability=`78.6%`, active_days=`3.46`
- `https://iptv-org.github.io/iptv/categories/kids.m3u` - active=`2`, reliability=`33.3%`, active_days=`6.01`
- `https://iptv-org.github.io/iptv/index.m3u` - active=`2`, reliability=`30.0%`, active_days=`6.23`
- `https://30a-tv.com/feeds/vidaa/golf.m3u8` - active=`1`, reliability=`100.0%`, active_days=`2.79`
- `https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/434870/234891297/9df615a39d0ea2c1ebefc9976ea482dc/hls-v2/512-00408.ts` - active=`1`, reliability=`100.0%`, active_days=`0.0`
- `https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/434870/234891297/9df615a39d0ea2c1ebefc9976ea482dc/hls-v2/512-00402.ts` - active=`1`, reliability=`100.0%`, active_days=`0.0`
