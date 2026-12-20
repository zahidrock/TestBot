# IPTV Historical Performance Dashboard

- **Updated At:** `2026-12-20 05:47:00 UTC` (`1797745620`)

## Granular Stream & Identity Breakdown

| Metric | Count | Notes / Scope |
| :--- | :---: | :--- |
| **Active Streams** | `1386` | Current playlist entries |
| **Unique Primary Channels** | `1311` | Distinct primary channels selected |
| **Unique Channel Identities** | `1311` | Distinct canonical channel IDs |
| **Unique Playable Stream URLs** | `1386` | Deduplicated playable stream URLs |
| **Verified Streams** | `1386` | Passed full verification pipeline |
| **Recently Verified Streams** | `288` | Verified within `24.0h` window |
| **Temporarily Unavailable Streams** | `6` | Transient errors, timeouts, or backoff |
| **Permanently Dead Streams** | `1` | Dead / 404 / 410 / malformed streams |
| **DRM-Protected Streams** | `0` | Widevine / PlayReady / Sample-AES / CENC |
| **Authentication-Required Streams** | `0` | Auth / login / token / 401 / 403 required |

## FAST Premium-Brand Verification Audit
- **Verified FAST Premium-Brand Streams:** `325`
- **Verification Criteria:** Non-DRM playable stream (HLS/DASH/TS/Media) without auth/login wall; matched against curated FAST premium brand list
- **Last Verified Timestamp:** `2026-12-20 05:47:00 UTC`

## Rolling Window Averages
- **7-Day Avg Active Channels:** `1525.6` (9 runs)
- **30-Day Avg Active Channels:** `784.8` (21 runs)
- **90-Day Avg Active Channels:** `784.8` (21 runs)

## Most Reliable Channels (30 Days)
- **0**: `100.0%` uptime (21/21 runs)
- **2**: `100.0%` uptime (21/21 runs)
- **227 1**: `100.0%` uptime (21/21 runs)
- **227 2**: `100.0%` uptime (21/21 runs)
- **3**: `100.0%` uptime (21/21 runs)
- **993 1**: `100.0%` uptime (21/21 runs)
- **993 2**: `100.0%` uptime (21/21 runs)
- **Africanews Fr Avc1 250000 1 Mp4a 143200 Fra 15**: `100.0%` uptime (21/21 runs)
- **Africanews Fr Avc1 360000 3 Mp4a 143200 Fra 15**: `100.0%` uptime (21/21 runs)
- **Chunklist B1500000**: `100.0%` uptime (21/21 runs)

## Frequently Offline / Recovering Channels (30 Days)
- **9XM**: `47.6%` uptime, recoveries=`3`
- **DD Bangla**: `47.6%` uptime, recoveries=`3`
- **Dhoom Music**: `47.6%` uptime, recoveries=`3`
- **Rupasi Bangla**: `47.6%` uptime, recoveries=`3`
- **Sangeet Bangla**: `47.6%` uptime, recoveries=`3`
- **Sony Max (Backup 1)**: `47.6%` uptime, recoveries=`3`
- **Jalsha Bangla BD**: `47.6%` uptime, recoveries=`3`
- **Zee Bangla Cinema**: `47.6%` uptime, recoveries=`3`
- **RTV (Backup 10)**: `23.8%` uptime, recoveries=`2`
- **ABN**: `28.6%` uptime, recoveries=`2`

## Top Performing Sources
- `https://livestream.telvue.com/riflecmttv2/f7b44cfafd5c52223d5498196c8a2e7b.sdp/playlist.m3u8` â€” active=`3`, reliability=`100.0%`, active_days=`0.0`
- `https://mediaserver.abnvideos.com/streams/abnsat.m3u8` â€” active=`2`, reliability=`100.0%`, active_days=`9.53`
- `https://playout.vidiyo.com/api/v1/streams/m9a4ueygv2dtetpxmjicauwey8mn3e0c/playlist/1080p.m3u8` â€” active=`2`, reliability=`100.0%`, active_days=`9.02`
- `https://amg01314-cgtn-amg01314c2-rakuten-us-1319.playouts.now.amagi.tv/cgtn-fr-rakuten/playlist480p.m3u8` â€” active=`2`, reliability=`100.0%`, active_days=`0.0`
- `https://5ed325193d4e1.streamlock.net:444/LiveTV/KTVHD/chunklist.m3u8` â€” active=`2`, reliability=`100.0%`, active_days=`0.0`
- `https://afrafhls.wns.live/hls/stream.m3u8` â€” active=`2`, reliability=`100.0%`, active_days=`0.0`
- `https://iptv-org.github.io/iptv/categories/sports.m3u` â€” active=`2`, reliability=`100.0%`, active_days=`0.0`
- `http://103.190.133.68:1935/news21live/live/chunklist_w870394000.m3u8` â€” active=`2`, reliability=`100.0%`, active_days=`0.0`
- `http://wms.shared.streamshow.it:1935/supertv/supertv/chunklist_w576569944.m3u8` â€” active=`2`, reliability=`100.0%`, active_days=`0.0`
- `https://amg01448-samsungin-news18bangla-samsungin-ad-qy.amagi.tv/ts-eu-w1-n2/playlist/amg01448-samsungin-news18bangla-samsungin/cb513f007f707b8f9fcd2164d5d33bdd844c3bdd0b61cb3071aa448f1dc01e5295c0a89da803ff20549970d865137d201d27974cb92953bc873eb754377b09779c88c1239bc64f5cadd90d2a3ad02b4800bc570ad526543c8abf584cd06be42d0612b850235334d8ee44ac7704c49d03d82e2c96f8db626878095d9c0b5ceda43cf3c5c9659423a1939b2e2df63d7882dc1b8d8148abe3900ada16c554d92eafec81ab4ec44fb4bb5ed708f020011803709c927090c827d690fa3b7ff4f94f379d901d07d37e6c1cffdf70df3d04df87c5b57cef8420936934ba4fbb478d338b6ca533a68b658da2a1d64e4d38eb91153167e8ddf1dba0751fb468eebaa9c52b2aa6a0403107e87dc82e2e0f95ffe01d908c40c5e16dd6e2293e30d29e489ed2e3d1bff0be4b9a24d8cebbcd6e1500305270e137c7b664d53cc502c18c7405595e4fb99545cee48d0ad003c07727e6b2789007a3967b9d11160a0a568db80437/44/1280x720_1599000/index.m3u8` â€” active=`2`, reliability=`100.0%`, active_days=`0.0`
