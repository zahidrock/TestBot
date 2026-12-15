# IPTV Historical Performance Dashboard

- **Updated At:** `2026-12-15 13:07:25 UTC` (`1797340045`)

## Granular Stream & Identity Breakdown

| Metric | Count | Notes / Scope |
| :--- | :---: | :--- |
| **Active Streams** | `4009` | Current playlist entries |
| **Unique Primary Channels** | `3939` | Distinct primary channels selected |
| **Unique Channel Identities** | `3939` | Distinct canonical channel IDs |
| **Unique Playable Stream URLs** | `4009` | Deduplicated playable stream URLs |
| **Verified Streams** | `4009` | Passed full verification pipeline |
| **Recently Verified Streams** | `1044` | Verified within `24.0h` window |
| **Temporarily Unavailable Streams** | `584` | Transient errors, timeouts, or backoff |
| **Permanently Dead Streams** | `168` | Dead / 404 / 410 / malformed streams |
| **DRM-Protected Streams** | `0` | Widevine / PlayReady / Sample-AES / CENC |
| **Authentication-Required Streams** | `204` | Auth / login / token / 401 / 403 required |

## FAST Premium-Brand Verification Audit
- **Verified FAST Premium-Brand Streams:** `910`
- **Verification Criteria:** Non-DRM playable stream (HLS/DASH/TS/Media) without auth/login wall; matched against curated FAST premium brand list
- **Last Verified Timestamp:** `2026-12-15 13:07:25 UTC`

## Rolling Window Averages
- **7-Day Avg Active Channels:** `647.2` (16 runs)
- **30-Day Avg Active Channels:** `647.2` (16 runs)
- **90-Day Avg Active Channels:** `647.2` (16 runs)

## Most Reliable Channels (30 Days)
- **0**: `100.0%` uptime (16/16 runs)
- **2**: `100.0%` uptime (16/16 runs)
- **227 1**: `100.0%` uptime (16/16 runs)
- **227 2**: `100.0%` uptime (16/16 runs)
- **3**: `100.0%` uptime (16/16 runs)
- **4**: `100.0%` uptime (16/16 runs)
- **993 1**: `100.0%` uptime (16/16 runs)
- **993 2**: `100.0%` uptime (16/16 runs)
- **Africanews Fr Avc1 250000 1 Mp4a 143200 Fra 15**: `100.0%` uptime (16/16 runs)
- **Africanews Fr Avc1 360000 3 Mp4a 143200 Fra 15**: `100.0%` uptime (16/16 runs)

## Frequently Offline / Recovering Channels (30 Days)
- **N Sports**: `12.5%` uptime, recoveries=`2`
- **NTV**: `18.8%` uptime, recoveries=`2`
- **ABP Ananda**: `18.8%` uptime, recoveries=`2`
- **Discovery Channel**: `31.2%` uptime, recoveries=`2`
- **RTV**: `31.2%` uptime, recoveries=`2`
- **9X Tashan**: `31.2%` uptime, recoveries=`2`
- **9XM**: `31.2%` uptime, recoveries=`2`
- **DD Bangla**: `31.2%` uptime, recoveries=`2`
- **Dhoom Music**: `31.2%` uptime, recoveries=`2`
- **High News**: `31.2%` uptime, recoveries=`2`

## Top Performing Sources
- `https://raw.githubusercontent.com/Free-TV/IPTV/master/playlist.m3u8` — active=`965`, reliability=`100.0%`, active_days=`0.0`
- `https://cdn.pishow.tv/ott/live/234/master.m3u8` — active=`2`, reliability=`85.7%`, active_days=`4.84`
- `https://tvsen3.aynaott.com/EuEy5mBW/index.m3u8` — active=`2`, reliability=`78.6%`, active_days=`3.46`
- `https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/434870/234891297/9df615a39d0ea2c1ebefc9976ea482dc/hls-v2/512-00408.ts` — active=`1`, reliability=`100.0%`, active_days=`0.0`
- `https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/434870/234891297/9df615a39d0ea2c1ebefc9976ea482dc/hls-v2/512-00402.ts` — active=`1`, reliability=`100.0%`, active_days=`0.0`
- `http://hz1.teleport.cc/HLS/SD8.ts` — active=`1`, reliability=`100.0%`, active_days=`0.0`
- `https://a-cdn.klowdtv.com/live1/smc_720p/l_91_17142000_84433.ts` — active=`1`, reliability=`100.0%`, active_days=`0.0`
- `https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/434870/234891297/9df615a39d0ea2c1ebefc9976ea482dc/hls-v2/1200-00409.ts` — active=`1`, reliability=`100.0%`, active_days=`0.0`
- `https://a-cdn.klowdtv.com/live1/smc_720p/l_91_17160000_84436.ts` — active=`1`, reliability=`100.0%`, active_days=`0.0`
- `https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/434870/234891297/9df615a39d0ea2c1ebefc9976ea482dc/hls-v2/512-00404.ts` — active=`1`, reliability=`100.0%`, active_days=`0.0`
