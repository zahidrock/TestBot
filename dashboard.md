# IPTV Historical Performance Dashboard

- **Updated At:** `2026-12-20 05:28:42 UTC` (`1797744522`)

## Granular Stream & Identity Breakdown

| Metric | Count | Notes / Scope |
| :--- | :---: | :--- |
| **Active Streams** | `1383` | Current playlist entries |
| **Unique Primary Channels** | `1307` | Distinct primary channels selected |
| **Unique Channel Identities** | `1307` | Distinct canonical channel IDs |
| **Unique Playable Stream URLs** | `1383` | Deduplicated playable stream URLs |
| **Verified Streams** | `1383` | Passed full verification pipeline |
| **Recently Verified Streams** | `286` | Verified within `24.0h` window |
| **Temporarily Unavailable Streams** | `4` | Transient errors, timeouts, or backoff |
| **Permanently Dead Streams** | `1` | Dead / 404 / 410 / malformed streams |
| **DRM-Protected Streams** | `0` | Widevine / PlayReady / Sample-AES / CENC |
| **Authentication-Required Streams** | `4` | Auth / login / token / 401 / 403 required |

## FAST Premium-Brand Verification Audit
- **Verified FAST Premium-Brand Streams:** `320`
- **Verification Criteria:** Non-DRM playable stream (HLS/DASH/TS/Media) without auth/login wall; matched against curated FAST premium brand list
- **Last Verified Timestamp:** `2026-12-20 05:28:42 UTC`

## Rolling Window Averages
- **7-Day Avg Active Channels:** `1525.1` (9 runs)
- **30-Day Avg Active Channels:** `784.6` (21 runs)
- **90-Day Avg Active Channels:** `784.6` (21 runs)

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
- `https://dbcanada.sonarbanglatv.com/deshebideshe/dbtv/index.m3u8` â€” active=`4`, reliability=`100.0%`, active_days=`0.0`
- `https://a-cdn.klowdtv.com/live1/smc_720p/chunks.m3u8` â€” active=`4`, reliability=`100.0%`, active_days=`0.0`
- `https://livestream.telvue.com/riflecmttv2/f7b44cfafd5c52223d5498196c8a2e7b.sdp/playlist.m3u8` â€” active=`3`, reliability=`100.0%`, active_days=`0.0`
- `https://mediaserver.abnvideos.com/streams/abnsat.m3u8` â€” active=`2`, reliability=`100.0%`, active_days=`9.52`
- `https://playout.vidiyo.com/api/v1/streams/m9a4ueygv2dtetpxmjicauwey8mn3e0c/playlist/1080p.m3u8` â€” active=`2`, reliability=`100.0%`, active_days=`9.01`
- `http://highmedia.livebox.co.in:80/HIGHNEWShls/LIVE.m3u8` â€” active=`2`, reliability=`100.0%`, active_days=`0.0`
- `https://iptv-org.github.io/iptv/categories/sports.m3u` â€” active=`2`, reliability=`100.0%`, active_days=`0.0`
- `https://amg00627-amg00627c29-rakuten-it-3989.playouts.now.amagi.tv/ts-eu-w1-n2/playlist/amg00627-banijayfast-mrbeanitcc-rakutenit/cb513f007f707b8f9fcd2164d5d33bdd844c3bdd0b61cb3071aa448f1dc01e5295c0a89da803ff20549970d865137d201d27974cb92953bc873eb754377b09779c88c1239bc64f5cadd90d2a3ad02b4800bc570ad526543c8abf584cd66bb77a5712b90d235334d8ee44ac7704c49d588c762996ffdb613178580ccb0c0ce3f43cf3c5c9659423a1939b2e2df63d7882dc1b8d8148abe3900ada16c554d92eafec81ab4ec44fb4bb5ed708f020011803709c927090c827d690fa3b7ff4f94f379d901d07d37e6c1cffdf70df3d04df87c5b57cef8420936934ba4fbb478d338b6ca533a68b658da2a1d64e4d38eb91153167e8ddf1dba0751fb468eebaa9c52b2aa6a0403107e87dc82e2e0f95ffe01d908c40c5e16dd6e2293e30d29e489ed2e3d1bff0be4b9a24d8cebbcd6e1500305270e137c7b664d53cc502c18c7405595e4fb99545cee5880a60822e5c71f96c7557c91b5ca5fe61a4c21c655a5713560e/140/1920x1080_6046040/index.m3u8` â€” active=`2`, reliability=`100.0%`, active_days=`0.0`
- `https://amg00627-amg00627c29-rakuten-it-3989.playouts.now.amagi.tv/ts-eu-w1-n2/playlist/amg00627-banijayfast-mrbeanitcc-rakutenit/cb573e1e657b6c9098c93878d1f14682a07b3dcb0e6c886470af4a9765d9775884b7e1bfb415aa204cd717d80e0c69484d168b59822966928c01f1152b791473849bb46baac15056ef8d102b28b36a7d00a85f57893a56218ea7495ec779b6780016ed5f3e507f88b85fae6b53c4d60b9677218dfbc0653f2c5c09975559e3f35faa9daa676de0bd5a7c2e62a74a26f5bf27978d58eed4c438da12c223b236b5a8c2f5a2301f525c51836acc3b1b4c2a3db88d7c81c05eb7a0fa2b4cf4cebec47c278494b284240b87544b55f6f8dfb06bb5739cc34d090746de54e919d89dad4bd3c771e3511958857f083218a9c1496824a1aa8c85e80a12b361feaeecce497df3dd39775dc061d423646ddead8b5cbc9244cdf60f8cba7c0578d8c913a4cbe6caaf919d5a9020fdc2f6b3345601365755c80ef4da4ed33bd275ad8142730c0d77ac9c54d68f960b633501d5d62cb3797e95d28596c7745288073f5ffb6bcd541566af65392e054c12149cd4ef0898a8d2c3e370b12714c2da749b05f8/152/1920x1080_6046040/index.m3u8` â€” active=`2`, reliability=`100.0%`, active_days=`0.0`
- `http://unlimited1-us.dps.live/canal2/canal2.smil/canal2/livestream1/chunks.m3u8` â€” active=`2`, reliability=`100.0%`, active_days=`0.0`
