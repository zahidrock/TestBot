# IPTV Historical Performance Dashboard

- **Updated At:** `2026-12-13 14:39:58 UTC` (`1797172798`)

## Granular Stream & Identity Breakdown

| Metric | Count | Notes / Scope |
| :--- | :---: | :--- |
| **Active Streams** | `328` | Current playlist entries |
| **Unique Primary Channels** | `238` | Distinct primary channels selected |
| **Unique Channel Identities** | `238` | Distinct canonical channel IDs |
| **Unique Playable Stream URLs** | `328` | Deduplicated playable stream URLs |
| **Verified Streams** | `328` | Passed full verification pipeline |
| **Recently Verified Streams** | `335` | Verified within `24.0h` window |
| **Temporarily Unavailable Streams** | `39` | Transient errors, timeouts, or backoff |
| **Permanently Dead Streams** | `18` | Dead / 404 / 410 / malformed streams |
| **DRM-Protected Streams** | `0` | Widevine / PlayReady / Sample-AES / CENC |
| **Authentication-Required Streams** | `5` | Auth / login / token / 401 / 403 required |

## FAST Premium-Brand Verification Audit
- **Verified FAST Premium-Brand Streams:** `349`
- **Verification Criteria:** Non-DRM playable stream (HLS/DASH/TS/Media) without auth/login wall; matched against curated FAST premium brand list
- **Last Verified Timestamp:** `2026-12-13 14:39:58 UTC`

## Rolling Window Averages
- **7-Day Avg Active Channels:** `229.8` (13 runs)
- **30-Day Avg Active Channels:** `229.8` (13 runs)
- **90-Day Avg Active Channels:** `229.8` (13 runs)

## Most Reliable Channels (30 Days)
- **0**: `100.0%` uptime (13/13 runs)
- **1**: `100.0%` uptime (13/13 runs)
- **2**: `100.0%` uptime (13/13 runs)
- **227 1**: `100.0%` uptime (13/13 runs)
- **227 2**: `100.0%` uptime (13/13 runs)
- **3**: `100.0%` uptime (13/13 runs)
- **4**: `100.0%` uptime (13/13 runs)
- **993 1**: `100.0%` uptime (13/13 runs)
- **993 2**: `100.0%` uptime (13/13 runs)
- **Africanews Fr Avc1 2000000 6 Mp4a 143200 Fra 15**: `100.0%` uptime (13/13 runs)

## Frequently Offline / Recovering Channels (30 Days)
- **RTV (Backup 3)**: `30.8%` uptime, recoveries=`2`
- **ABN**: `46.2%` uptime, recoveries=`2`
- **Accu Weather**: `46.2%` uptime, recoveries=`2`
- **Adventure Earth**: `46.2%` uptime, recoveries=`2`
- **Azan TV**: `46.2%` uptime, recoveries=`2`
- **C y G TV | CL**: `46.2%` uptime, recoveries=`2`
- **Deshe Bideshe**: `46.2%` uptime, recoveries=`2`
- **FIFA+**: `46.2%` uptime, recoveries=`2`
- **Movie Bangla**: `53.8%` uptime, recoveries=`2`
- **Islam TV**: `61.5%` uptime, recoveries=`2`

## Top Performing Sources
- `https://pb-wm04vonaerv0k.akamaized.net/billi.m3u8` — active=`6`, reliability=`100.0%`, active_days=`2.23`
- `https://bbb-aclco-victoryplus.otteravision.com/bbb/aclco/aclco.m3u8` — active=`6`, reliability=`100.0%`, active_days=`2.23`
- `https://d3b6q2ou5kp8ke.cloudfront.net/ESPNTheOcho.m3u8` — active=`6`, reliability=`100.0%`, active_days=`2.23`
- `https://d1yl6bf4hrzbr0.cloudfront.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-5km3zs4zs9sp0/allo.m3u8` — active=`6`, reliability=`100.0%`, active_days=`2.15`
- `https://dc1644a9jazgj.cloudfront.net/beIN_Sports_Xtra_Espanol.m3u8` — active=`5`, reliability=`100.0%`, active_days=`2.23`
- `https://kanal75xto-llhls.akamaized.net/live/Data/atg-kanal-15-02a-rr/HLS-Legacy-HL/atg-kanal-15-02a-rr.m3u8` — active=`5`, reliability=`100.0%`, active_days=`2.23`
- `https://cc-hqw8u5r1nshjc.akamaized.net/scheduler/scheduleMaster/352.m3u8` — active=`5`, reliability=`100.0%`, active_days=`2.15`
- `https://d2nq34q0i1r3la.cloudfront.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-awohw8g217ho8/CineWestern_ES.m3u8` — active=`5`, reliability=`100.0%`, active_days=`2.15`
- `https://d2mr4fu91mjx9m.cloudfront.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-rb0tx75ojbc5u/CineFriki_ES.m3u8` — active=`5`, reliability=`100.0%`, active_days=`2.15`
- `https://d1j2u714xk898n.cloudfront.net/scheduler/scheduleMaster/145.m3u8` — active=`5`, reliability=`100.0%`, active_days=`2.15`
