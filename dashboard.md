# IPTV Historical Performance Dashboard

- **Updated At:** `2026-12-18 02:23:50 UTC` (`1797560630`)

## Granular Stream & Identity Breakdown

| Metric | Count | Notes / Scope |
| :--- | :---: | :--- |
| **Active Streams** | `1295` | Current playlist entries |
| **Unique Primary Channels** | `1143` | Distinct primary channels selected |
| **Unique Channel Identities** | `1143` | Distinct canonical channel IDs |
| **Unique Playable Stream URLs** | `1295` | Deduplicated playable stream URLs |
| **Verified Streams** | `1295` | Passed full verification pipeline |
| **Recently Verified Streams** | `145` | Verified within `24.0h` window |
| **Temporarily Unavailable Streams** | `1` | Transient errors, timeouts, or backoff |
| **Permanently Dead Streams** | `0` | Dead / 404 / 410 / malformed streams |
| **DRM-Protected Streams** | `0` | Widevine / PlayReady / Sample-AES / CENC |
| **Authentication-Required Streams** | `3` | Auth / login / token / 401 / 403 required |

## FAST Premium-Brand Verification Audit
- **Verified FAST Premium-Brand Streams:** `211`
- **Verification Criteria:** Non-DRM playable stream (HLS/DASH/TS/Media) without auth/login wall; matched against curated FAST premium brand list
- **Last Verified Timestamp:** `2026-12-18 02:23:50 UTC`

## Rolling Window Averages
- **7-Day Avg Active Channels:** `746.4` (15 runs)
- **30-Day Avg Active Channels:** `676.4` (17 runs)
- **90-Day Avg Active Channels:** `676.4` (17 runs)

## Most Reliable Channels (30 Days)
- **0**: `100.0%` uptime (17/17 runs)
- **1**: `100.0%` uptime (17/17 runs)
- **2**: `100.0%` uptime (17/17 runs)
- **227 1**: `100.0%` uptime (17/17 runs)
- **227 2**: `100.0%` uptime (17/17 runs)
- **3**: `100.0%` uptime (17/17 runs)
- **4**: `100.0%` uptime (17/17 runs)
- **993 1**: `100.0%` uptime (17/17 runs)
- **993 2**: `100.0%` uptime (17/17 runs)
- **Africanews Fr Avc1 250000 1 Mp4a 143200 Fra 15**: `100.0%` uptime (17/17 runs)

## Frequently Offline / Recovering Channels (30 Days)
- **RTV (Backup 10)**: `29.4%` uptime, recoveries=`2`
- **ABN**: `35.3%` uptime, recoveries=`2`
- **Accu Weather**: `35.3%` uptime, recoveries=`2`
- **Adventure Earth**: `35.3%` uptime, recoveries=`2`
- **Azan TV**: `35.3%` uptime, recoveries=`2`
- **C y G TV | CL**: `35.3%` uptime, recoveries=`2`
- **Deshe Bideshe**: `35.3%` uptime, recoveries=`2`
- **FIFA+**: `35.3%` uptime, recoveries=`2`
- **9X Tashan**: `35.3%` uptime, recoveries=`2`
- **9XM**: `35.3%` uptime, recoveries=`2`

## Top Performing Sources
- `https://playout.vidiyo.com/api/v1/streams/m9a4ueygv2dtetpxmjicauwey8mn3e0c/playlist/1080p.m3u8` — active=`18`, reliability=`100.0%`, active_days=`6.88`
- `https://mediaserver.abnvideos.com/streams/abnsat.m3u8` — active=`5`, reliability=`100.0%`, active_days=`7.39`
- `https://freem3u.xyz/api/live/play.m3u8?vid=194` — active=`5`, reliability=`100.0%`, active_days=`6.88`
- `https://freem3u.xyz/api/live/play.m3u8?vid=91` — active=`5`, reliability=`100.0%`, active_days=`6.88`
- `https://freem3u.xyz/api/live/play.m3u8?vid=178` — active=`5`, reliability=`100.0%`, active_days=`6.88`
- `https://freem3u.xyz/api/live/play.m3u8?vid=181` — active=`5`, reliability=`100.0%`, active_days=`6.88`
- `https://freem3u.xyz/api/live/play.m3u8?vid=179` — active=`5`, reliability=`100.0%`, active_days=`6.87`
- `https://freem3u.xyz/api/live/play.m3u8?vid=216` — active=`5`, reliability=`100.0%`, active_days=`6.87`
- `https://freem3u.xyz/api/live/play.m3u8?vid=9901` — active=`5`, reliability=`100.0%`, active_days=`6.82`
- `https://ads.its-newid.net/api/manifest.m3u8?ads.service_id=GB1700007PK&channel_id=newid_343&tp=samsung_tvplus` — active=`3`, reliability=`100.0%`, active_days=`6.88`
