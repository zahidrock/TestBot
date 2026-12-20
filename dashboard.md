# IPTV Historical Performance Dashboard

- **Updated At:** `2026-12-20 04:47:01 UTC` (`1797742021`)

## Granular Stream & Identity Breakdown

| Metric | Count | Notes / Scope |
| :--- | :---: | :--- |
| **Active Streams** | `1328` | Current playlist entries |
| **Unique Primary Channels** | `1245` | Distinct primary channels selected |
| **Unique Channel Identities** | `1245` | Distinct canonical channel IDs |
| **Unique Playable Stream URLs** | `1328` | Deduplicated playable stream URLs |
| **Verified Streams** | `1328` | Passed full verification pipeline |
| **Recently Verified Streams** | `145` | Verified within `24.0h` window |
| **Temporarily Unavailable Streams** | `1` | Transient errors, timeouts, or backoff |
| **Permanently Dead Streams** | `2` | Dead / 404 / 410 / malformed streams |
| **DRM-Protected Streams** | `0` | Widevine / PlayReady / Sample-AES / CENC |
| **Authentication-Required Streams** | `2` | Auth / login / token / 401 / 403 required |

## FAST Premium-Brand Verification Audit
- **Verified FAST Premium-Brand Streams:** `292`
- **Verification Criteria:** Non-DRM playable stream (HLS/DASH/TS/Media) without auth/login wall; matched against curated FAST premium brand list
- **Last Verified Timestamp:** `2026-12-20 04:47:01 UTC`

## Rolling Window Averages
- **7-Day Avg Active Channels:** `1552.4` (8 runs)
- **30-Day Avg Active Channels:** `758.5` (20 runs)
- **90-Day Avg Active Channels:** `758.5` (20 runs)

## Most Reliable Channels (30 Days)
- **0**: `100.0%` uptime (20/20 runs)
- **2**: `100.0%` uptime (20/20 runs)
- **227 1**: `100.0%` uptime (20/20 runs)
- **227 2**: `100.0%` uptime (20/20 runs)
- **3**: `100.0%` uptime (20/20 runs)
- **4**: `100.0%` uptime (20/20 runs)
- **993 1**: `100.0%` uptime (20/20 runs)
- **993 2**: `100.0%` uptime (20/20 runs)
- **Africanews Fr Avc1 250000 1 Mp4a 143200 Fra 15**: `100.0%` uptime (20/20 runs)
- **Africanews Fr Avc1 360000 3 Mp4a 143200 Fra 15**: `100.0%` uptime (20/20 runs)

## Frequently Offline / Recovering Channels (30 Days)
- **RTV (Backup 10)**: `25.0%` uptime, recoveries=`2`
- **ABN**: `30.0%` uptime, recoveries=`2`
- **Accu Weather**: `30.0%` uptime, recoveries=`2`
- **Adventure Earth**: `30.0%` uptime, recoveries=`2`
- **Azan TV**: `30.0%` uptime, recoveries=`2`
- **C y G TV | CL**: `30.0%` uptime, recoveries=`2`
- **Deshe Bideshe**: `30.0%` uptime, recoveries=`2`
- **FIFA+**: `30.0%` uptime, recoveries=`2`
- **Movie Bangla**: `35.0%` uptime, recoveries=`2`
- **Islam TV**: `45.0%` uptime, recoveries=`2`

## Top Performing Sources
- `https://playout.vidiyo.com/api/v1/streams/m9a4ueygv2dtetpxmjicauwey8mn3e0c/playlist/1080p.m3u8` â€” active=`5`, reliability=`100.0%`, active_days=`8.98`
- `https://mediaserver.abnvideos.com/streams/abnsat.m3u8` â€” active=`4`, reliability=`100.0%`, active_days=`9.49`
- `https://livestream.telvue.com/riflecmttv2/f7b44cfafd5c52223d5498196c8a2e7b.sdp/playlist.m3u8` â€” active=`3`, reliability=`100.0%`, active_days=`0.0`
- `https://amg01076-lightningintern-actionhollywood-samsungnz-82rry.amagi.tv/ts-eu-w1-n2/playlist/amg01076-lightningintern-actionhollywood-samsungnz/cb513f007f707b8f9fcd2164d5d33bdd844c3bdd0b61cb3071aa448f1dc01e5295c0a89da803ff20549970d865137d201d27974cb92953bc873eb754377b09779c88c1239bc64f5cadd90d2a3ad02b4800bc570ad526543c8abf584cd46ae32d0146bb0d235334d8ee44ac7704c49d58827d7b96f9db636d2e530e9e0f59e1a53cf3c5c9659423a1939b2e2df63d7882dc1b8d8148abe3900ada16c554d92eafec81ab4ec44fb4bb5ed708f020011803709c927090c827d690fa3b7ff4f94f379d901d07d37e6c1cffdf70df3d04df87c5b57cef8420936934ba4fbb478d338b6ca533a68b658da2a1d64e4d38eb91153167e8ddf1dba0751fb468eebaa9c52b2aa6a0403107e87dc82e2e0f95ffe01d908c40c5e16dd6e2293e30d29e489ed2e3d1bff0be4b9a24d8cebbcd6e1500305270e137c7b664d53cc502c18c7405595e4fb99545cee48f0ed003aa7727e6b2eec3254643ae38cc591c5cd656a67636/60/1280x720_2657600/index.m3u8` â€” active=`2`, reliability=`100.0%`, active_days=`0.0`
- `https://iptv-org.github.io/iptv/index.m3u` â€” active=`2`, reliability=`100.0%`, active_days=`0.0`
- `https://amg01076-lightningintern-actionhollywood-samsungnz-82rry.amagi.tv/ts-eu-w1-n2/playlist/amg01076-lightningintern-actionhollywood-samsungnz/cb573e1e657b6c9098c93878d1f14682a07b3dcb0e6c886470af4a9765d9775884b7e1bfb415aa204cd717d80e0c69484d168b59822966928c01f1152b791473849bb46baac15056ef8d102b28b36a7d00a85f57893a56218ea7495ec779b6295740bc5f37037f88b85fae6b53c4d60b962d2cdafec034682e5a5b9e0e5de3a25daa9daa676de0bd5a7c2e62a74a26f5bf27978d58eed4c438da12c223b236b5a8c2f5a2301f525c51836acc3b1b4c2a3db88d7c81c05eb7a0fa2b4cf4cebec47c278494b284240b87544b55f6f8dfb06bb5739cc34d090746de54e919d89dad4bd3c771e3511958857f083218a9c1496824a1aa8c85e80a12b361feaeecce497df3dd39775dc061d423646ddead8b5cbc9244cdf60f8cba7c0578d8c913a4cbe6caaf919d5a9020fdc2f6b3345601365755c80ef4da4ed33bd275ad8142730c0d77ac9c54d68f960b633501d5d62cb3797e95d28596c7745288073f5ffb6bcd541566af653d25054c60179cd4ef1af70e10a5a55c5e6218af7911535847/119/1280x720_2657600/index.m3u8` â€” active=`2`, reliability=`100.0%`, active_days=`0.0`
- `https://amg01448-samsungin-tv9bangla-samsungin-9lgnh.amagi.tv/ts-eu-w1-n2/playlist/amg01448-samsungin-tv9bangla-samsungin/cb513f007f707b8f9fcd2164d5d33bdd844c3bdd0b61cb3071aa448f1dc01e5295c0a89da803ff20549970d865137d201d27974cb92953bc873eb754377b09779c88c1239bc64f5cadd90d2a3ad02b4800bc570ad526543c8abf584cd06ab0785742bd51235334d8ee44ac7704c49d0382787b96ad8c6568290f57985e5db1a63cf3c5c9659423a1939b2e2df63d7882dc1b8d8148abe3900ada16c554d92eafec81ab4ec44fb4bb5ed708f020011803709c927090c827d690fa3b7ff4f94f379d901d07d37e6c1cffdf70df3d04df87c5b57cef8420936934ba4fbb478d338b6ca533a68b658da2a1d64e4d38eb91153167e8ddf1dba0751fb468eebaa9c52b2aa6a0403107e87dc82e2e0f95ffe01d908c40c5e16dd6e2293e30d29e489ed2e3d1bff0be4b9a24d8cebbcd6e1500305270e137c7b664d53cc502c18c7405595e4fb99545cee5880968822e1471f96c7558151c67e20f00aa4e55d86de172cbde/178/1920x1080_5060000/index.m3u8` â€” active=`2`, reliability=`100.0%`, active_days=`0.0`
- `https://amg01076-lightningintern-actionhollywood-samsungnz-82rry.amagi.tv/ts-eu-w1-n2/playlist/amg01076-lightningintern-actionhollywood-samsungnz/cb513f007f707b8f9fcd2164d5d33bdd844c3bdd0b61cb3071aa448f1dc01e5295c0a89da803ff20549970d865137d201d27974cb92953bc873eb754377b09779c88c1239bc64f5cadd90d2a3ad02b4800bc570ad526543c8abf584cd46ae32d0146bb0d235334d8ee44ac7704c49d58827d7b96f9db636d2e530e9e0f59e1a53cf3c5c9659423a1939b2e2df63d7882dc1b8d8148abe3900ada16c554d92eafec81ab4ec44fb4bb5ed708f020011803709c927090c827d690fa3b7ff4f94f379d901d07d37e6c1cffdf70df3d04df87c5b57cef8420936934ba4fbb478d338b6ca533a68b658da2a1d64e4d38eb91153167e8ddf1dba0751fb468eebaa9c52b2aa6a0403107e87dc82e2e0f95ffe01d908c40c5e16dd6e2293e30d29e489ed2e3d1bff0be4b9a24d8cebbcd6e1500305270e137c7b664d53cc502c18c7405595e4fb99545cee48f0ed003aa7727e6b2eec3254643ae38cc591c5cd656a67636/60/1920x1080_4716800/index.m3u8` â€” active=`2`, reliability=`100.0%`, active_days=`0.0`
- `https://amg01076-lightningintern-actionhollywood-samsungnz-82rry.amagi.tv/ts-eu-w1-n2/playlist/amg01076-lightningintern-actionhollywood-samsungnz/cb573e1e657b6c9098c93878d1f14682a07b3dcb0e6c886470af4a9765d9775884b7e1bfb415aa204cd717d80e0c69484d168b59822966928c01f1152b791473849bb46baac15056ef8d102b28b36a7d00a85f57893a56218ea7495ec779b47a034ab95137547f88b85fae6b53c4d60b96777f8effc0373f74080bcc5908e7a15aa79daa676de0bd5a7c2e62a74a26f5bf27978d58eed4c438da12c223b236b5a8c2f5a2301f525c51836acc3b1b4c2a3db88d7c81c05eb7a0fa2b4cf4cebec47c278494b284240b87544b55f6f8dfb06bb5739cc34d090746de54e919d89dad4bd3c771e3511958857f083218a9c1496824a1aa8c85e80a12b361feaeecce497df3dd39775dc061d423646ddead8b5cbc9244cdf60f8cba7c0578d8c913a4cbe6caaf919d5a9020fdc2f6b3345601365755c80ef4da4ed33bd275ad8142730c0d77ac9c54d68f960b633501d5d62cb3797e95d28596c7745288073f5ffb6bcd541566ae62349c8494743a840a05b32a82193751b1e3f31e26c3f840b3/68/1920x1080_4716800/index.m3u8` â€” active=`2`, reliability=`100.0%`, active_days=`0.0`
- `http://stream.shariarsuvo.com/hls5/rajdhanicable.m3u8` â€” active=`2`, reliability=`100.0%`, active_days=`0.0`
