# IPTV Historical Performance Dashboard

- **Updated At:** `2026-12-18 02:56:11 UTC` (`1797562571`)

## Granular Stream & Identity Breakdown

| Metric | Count | Notes / Scope |
| :--- | :---: | :--- |
| **Active Streams** | `1284` | Current playlist entries |
| **Unique Primary Channels** | `1213` | Distinct primary channels selected |
| **Unique Channel Identities** | `1213` | Distinct canonical channel IDs |
| **Unique Playable Stream URLs** | `1284` | Deduplicated playable stream URLs |
| **Verified Streams** | `1284` | Passed full verification pipeline |
| **Recently Verified Streams** | `134` | Verified within `24.0h` window |
| **Temporarily Unavailable Streams** | `8` | Transient errors, timeouts, or backoff |
| **Permanently Dead Streams** | `4` | Dead / 404 / 410 / malformed streams |
| **DRM-Protected Streams** | `0` | Widevine / PlayReady / Sample-AES / CENC |
| **Authentication-Required Streams** | `4` | Auth / login / token / 401 / 403 required |

## FAST Premium-Brand Verification Audit
- **Verified FAST Premium-Brand Streams:** `230`
- **Verification Criteria:** Non-DRM playable stream (HLS/DASH/TS/Media) without auth/login wall; matched against curated FAST premium brand list
- **Last Verified Timestamp:** `2026-12-18 02:56:11 UTC`

## Rolling Window Averages
- **7-Day Avg Active Channels:** `775.6` (16 runs)
- **30-Day Avg Active Channels:** `706.2` (18 runs)
- **90-Day Avg Active Channels:** `706.2` (18 runs)

## Most Reliable Channels (30 Days)
- **0**: `100.0%` uptime (18/18 runs)
- **2**: `100.0%` uptime (18/18 runs)
- **227 1**: `100.0%` uptime (18/18 runs)
- **227 2**: `100.0%` uptime (18/18 runs)
- **3**: `100.0%` uptime (18/18 runs)
- **4**: `100.0%` uptime (18/18 runs)
- **993 1**: `100.0%` uptime (18/18 runs)
- **993 2**: `100.0%` uptime (18/18 runs)
- **Africanews Fr Avc1 250000 1 Mp4a 143200 Fra 15**: `100.0%` uptime (18/18 runs)
- **Africanews Fr Avc1 360000 3 Mp4a 143200 Fra 15**: `100.0%` uptime (18/18 runs)

## Frequently Offline / Recovering Channels (30 Days)
- **RTV (Backup 10)**: `27.8%` uptime, recoveries=`2`
- **ABN**: `33.3%` uptime, recoveries=`2`
- **Accu Weather**: `33.3%` uptime, recoveries=`2`
- **Adventure Earth**: `33.3%` uptime, recoveries=`2`
- **Azan TV**: `33.3%` uptime, recoveries=`2`
- **C y G TV | CL**: `33.3%` uptime, recoveries=`2`
- **Deshe Bideshe**: `33.3%` uptime, recoveries=`2`
- **FIFA+**: `33.3%` uptime, recoveries=`2`
- **Movie Bangla**: `38.9%` uptime, recoveries=`2`
- **9X Tashan**: `38.9%` uptime, recoveries=`2`

## Top Performing Sources
- `https://playout.vidiyo.com/api/v1/streams/m9a4ueygv2dtetpxmjicauwey8mn3e0c/playlist/1080p.m3u8` — active=`5`, reliability=`100.0%`, active_days=`6.91`
- `https://mediaserver.abnvideos.com/streams/abnsat.m3u8` — active=`4`, reliability=`100.0%`, active_days=`7.41`
- `https://freem3u.xyz/api/live/play.m3u8?vid=106` — active=`4`, reliability=`57.1%`, active_days=`6.89`
- `https://livestream.telvue.com/riflecmttv2/f7b44cfafd5c52223d5498196c8a2e7b.sdp/playlist.m3u8` — active=`3`, reliability=`100.0%`, active_days=`0.0`
- `https://cdn.pishow.tv/ott/live/234/master.m3u8` — active=`2`, reliability=`85.7%`, active_days=`7.41`
- `https://tvsen3.aynaott.com/EuEy5mBW/index.m3u8` — active=`2`, reliability=`78.6%`, active_days=`3.46`
- `https://freem3u.xyz/api/live/play.m3u8?vid=10007` — active=`2`, reliability=`75.0%`, active_days=`6.91`
- `https://30a-tv.com/feeds/vidaa/golf.m3u8` — active=`1`, reliability=`100.0%`, active_days=`2.79`
- `https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/434870/234891297/9df615a39d0ea2c1ebefc9976ea482dc/hls-v2/512-00408.ts` — active=`1`, reliability=`100.0%`, active_days=`0.0`
- `https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/434870/234891297/9df615a39d0ea2c1ebefc9976ea482dc/hls-v2/512-00402.ts` — active=`1`, reliability=`100.0%`, active_days=`0.0`
