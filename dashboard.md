# IPTV Historical Performance Dashboard

- **Updated At:** `2026-12-18 03:59:12 UTC` (`1797566352`)

## Granular Stream & Identity Breakdown

| Metric | Count | Notes / Scope |
| :--- | :---: | :--- |
| **Active Streams** | `1292` | Current playlist entries |
| **Unique Primary Channels** | `1213` | Distinct primary channels selected |
| **Unique Channel Identities** | `1213` | Distinct canonical channel IDs |
| **Unique Playable Stream URLs** | `1292` | Deduplicated playable stream URLs |
| **Verified Streams** | `1292` | Passed full verification pipeline |
| **Recently Verified Streams** | `111` | Verified within `24.0h` window |
| **Temporarily Unavailable Streams** | `0` | Transient errors, timeouts, or backoff |
| **Permanently Dead Streams** | `0` | Dead / 404 / 410 / malformed streams |
| **DRM-Protected Streams** | `0` | Widevine / PlayReady / Sample-AES / CENC |
| **Authentication-Required Streams** | `1` | Auth / login / token / 401 / 403 required |

## FAST Premium-Brand Verification Audit
- **Verified FAST Premium-Brand Streams:** `231`
- **Verification Criteria:** Non-DRM playable stream (HLS/DASH/TS/Media) without auth/login wall; matched against curated FAST premium brand list
- **Last Verified Timestamp:** `2026-12-18 03:59:12 UTC`

## Rolling Window Averages
- **7-Day Avg Active Channels:** `841.8` (16 runs)
- **30-Day Avg Active Channels:** `732.8` (19 runs)
- **90-Day Avg Active Channels:** `732.8` (19 runs)

## Most Reliable Channels (30 Days)
- **0**: `100.0%` uptime (19/19 runs)
- **2**: `100.0%` uptime (19/19 runs)
- **227 1**: `100.0%` uptime (19/19 runs)
- **227 2**: `100.0%` uptime (19/19 runs)
- **3**: `100.0%` uptime (19/19 runs)
- **4**: `100.0%` uptime (19/19 runs)
- **993 1**: `100.0%` uptime (19/19 runs)
- **993 2**: `100.0%` uptime (19/19 runs)
- **Africanews Fr Avc1 250000 1 Mp4a 143200 Fra 15**: `100.0%` uptime (19/19 runs)
- **Africanews Fr Avc1 360000 3 Mp4a 143200 Fra 15**: `100.0%` uptime (19/19 runs)

## Frequently Offline / Recovering Channels (30 Days)
- **RTV (Backup 10)**: `26.3%` uptime, recoveries=`2`
- **ABN**: `31.6%` uptime, recoveries=`2`
- **Accu Weather**: `31.6%` uptime, recoveries=`2`
- **Adventure Earth**: `31.6%` uptime, recoveries=`2`
- **Azan TV**: `31.6%` uptime, recoveries=`2`
- **C y G TV | CL**: `31.6%` uptime, recoveries=`2`
- **Deshe Bideshe**: `31.6%` uptime, recoveries=`2`
- **FIFA+**: `31.6%` uptime, recoveries=`2`
- **Movie Bangla**: `36.8%` uptime, recoveries=`2`
- **9X Tashan**: `42.1%` uptime, recoveries=`2`

## Top Performing Sources
- `https://playout.vidiyo.com/api/v1/streams/m9a4ueygv2dtetpxmjicauwey8mn3e0c/playlist/1080p.m3u8` — active=`5`, reliability=`100.0%`, active_days=`6.95`
- `https://mediaserver.abnvideos.com/streams/abnsat.m3u8` — active=`4`, reliability=`100.0%`, active_days=`7.45`
- `https://livestream.telvue.com/riflecmttv2/f7b44cfafd5c52223d5498196c8a2e7b.sdp/playlist.m3u8` — active=`3`, reliability=`100.0%`, active_days=`0.0`
- `https://cdn.pishow.tv/ott/live/234/master.m3u8` — active=`2`, reliability=`85.7%`, active_days=`7.45`
- `https://tvsen3.aynaott.com/EuEy5mBW/index.m3u8` — active=`2`, reliability=`78.6%`, active_days=`3.46`
- `https://30a-tv.com/feeds/vidaa/golf.m3u8` — active=`1`, reliability=`100.0%`, active_days=`2.79`
- `https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/434870/234891297/9df615a39d0ea2c1ebefc9976ea482dc/hls-v2/512-00408.ts` — active=`1`, reliability=`100.0%`, active_days=`0.0`
- `https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/434870/234891297/9df615a39d0ea2c1ebefc9976ea482dc/hls-v2/512-00402.ts` — active=`1`, reliability=`100.0%`, active_days=`0.0`
- `http://hz1.teleport.cc/HLS/SD8.ts` — active=`1`, reliability=`100.0%`, active_days=`0.0`
- `https://a-cdn.klowdtv.com/live1/smc_720p/l_91_17142000_84433.ts` — active=`1`, reliability=`100.0%`, active_days=`0.0`
