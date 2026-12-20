# IPTV Historical Performance Dashboard

- **Updated At:** `2026-12-20 06:08:05 UTC` (`1797746885`)

## Granular Stream & Identity Breakdown

| Metric | Count | Notes / Scope |
| :--- | :---: | :--- |
| **Active Streams** | `493` | Current playlist entries |
| **Unique Primary Channels** | `432` | Distinct primary channels selected |
| **Unique Channel Identities** | `432` | Distinct canonical channel IDs |
| **Unique Playable Stream URLs** | `493` | Deduplicated playable stream URLs |
| **Verified Streams** | `493` | Passed full verification pipeline |
| **Recently Verified Streams** | `433` | Verified within `24.0h` window |
| **Temporarily Unavailable Streams** | `3` | Transient errors, timeouts, or backoff |
| **Permanently Dead Streams** | `1` | Dead / 404 / 410 / malformed streams |
| **DRM-Protected Streams** | `0` | Widevine / PlayReady / Sample-AES / CENC |
| **Authentication-Required Streams** | `0` | Auth / login / token / 401 / 403 required |

## FAST Premium-Brand Verification Audit
- **Verified FAST Premium-Brand Streams:** `150`
- **Verification Criteria:** Non-DRM playable stream (HLS/DASH/TS/Media) without auth/login wall; matched against curated FAST premium brand list
- **Last Verified Timestamp:** `2026-12-20 06:08:05 UTC`

## Rolling Window Averages
- **7-Day Avg Active Channels:** `1416.2` (10 runs)
- **30-Day Avg Active Channels:** `768.7` (22 runs)
- **90-Day Avg Active Channels:** `768.7` (22 runs)

## Most Reliable Channels (30 Days)
- **0**: `100.0%` uptime (22/22 runs)
- **2**: `100.0%` uptime (22/22 runs)
- **3**: `100.0%` uptime (22/22 runs)
- **Chunks**: `100.0%` uptime (22/22 runs)
- **Index HD**: `100.0%` uptime (22/22 runs)
- **Master**: `100.0%` uptime (22/22 runs)
- **Mono**: `100.0%` uptime (22/22 runs)
- **Playlist**: `100.0%` uptime (22/22 runs)
- **Россия 1**: `100.0%` uptime (22/22 runs)
- **227 1**: `95.5%` uptime (21/22 runs)

## Frequently Offline / Recovering Channels (30 Days)
- **9XM**: `50.0%` uptime, recoveries=`4`
- **DD Bangla**: `50.0%` uptime, recoveries=`4`
- **Dhoom Music**: `50.0%` uptime, recoveries=`4`
- **Rupasi Bangla**: `50.0%` uptime, recoveries=`4`
- **Sangeet Bangla**: `50.0%` uptime, recoveries=`4`
- **Jalsha Bangla BD**: `50.0%` uptime, recoveries=`4`
- **Sony Max (Backup 1)**: `45.5%` uptime, recoveries=`3`
- **Zee Bangla Cinema**: `45.5%` uptime, recoveries=`3`
- **日テレNEWS**: `50.0%` uptime, recoveries=`3`
- **Zee Bangla (Backup 1)**: `50.0%` uptime, recoveries=`3`

## Top Performing Sources
- `https://aajtaklive-amd.akamaized.net/hls/live/2014416/aajtak/aajtaklive/live_720p/chunks.m3u8` â€” active=`6`, reliability=`100.0%`, active_days=`0.0`
- `https://amg01334-beinsportsllc-beinxtraesp-localnow-aekzc.amagi.tv/playlistR1080p.m3u8` â€” active=`6`, reliability=`100.0%`, active_days=`0.0`
- `https://d7x8z4yuq42qn.cloudfront.net/index_7.m3u8` â€” active=`6`, reliability=`100.0%`, active_days=`0.0`
- `https://amg01448-samsungin-news18bangla-samsungin-ad-qy.amagi.tv/ts-eu-w1-n2/playlist/amg01448-samsungin-news18bangla-samsungin/cb513f007f707b8f9fcd2164d5d33bdd844c3bdd0b61cb3071aa448f1dc01e5295c0a89da803ff20549970d865137d201d27974cb92953bc873eb754377b09779c88c1239bc64f5cadd90d2a3ad02b4800bc570ad526543c8abf584cd06be42d0612b850235334d8ee44ac7704c49d03d82e2c96f8db626878095d9c0b5ceda43cf3c5c9659423a1939b2e2df63d7882dc1b8d8148abe3900ada16c554d92eafec81ab4ec44fb4bb5ed708f020011803709c927090c827d690fa3b7ff4f94f379d901d07d37e6c1cffdf70df3d04df87c5b57cef8420936934ba4fbb478d338b6ca533a68b658da2a1d64e4d38eb91153167e8ddf1dba0751fb468eebaa9c52b2aa6a0403107e87dc82e2e0f95ffe01d908c40c5e16dd6e2293e30d29e489ed2e3d1bff0be4b9a24d8cebbcd6e1500305270e137c7b664d53cc502c18c7405595e4fb99545cee48d0ad003c07727e6b2789007a3967b9d11160a0a568db80437/44/1920x1080_2790000/index.m3u8` â€” active=`6`, reliability=`100.0%`, active_days=`0.0`
- `https://amg01448-samsungin-news18bangla-samsungin-ad-qy.amagi.tv/ts-eu-w1-n2/playlist/amg01448-samsungin-news18bangla-samsungin/cb513f007f707b8f9fcd2164d5d33bdd844c3bdd0b61cb3071aa448f1dc01e5295c0a89da803ff20549970d865137d201d27974cb92953bc873eb754377b09779c88c1239bc64f5cadd90d2a3ad02b4800bc570ad526543c8abf584cd06be42d0612b850235334d8ee44ac7704c49d03d82e2c96f8db626878095d9c0b5ceda43cf3c5c9659423a1939b2e2df63d7882dc1b8d8148abe3900ada16c554d92eafec81ab4ec44fb4bb5ed708f020011803709c927090c827d690fa3b7ff4f94f379d901d07d37e6c1cffdf70df3d04df87c5b57cef8420936934ba4fbb478d338b6ca533a68b658da2a1d64e4d38eb91153167e8ddf1dba0751fb468eebaa9c52b2aa6a0403107e87dc82e2e0f95ffe01d908c40c5e16dd6e2293e30d29e489ed2e3d1bff0be4b9a24d8cebbcd6e1500305270e137c7b664d53cc502c18c7405595e4fb99545cee48d0ad003c07727e6b2789007a3967b9d11160a0a568db80437/44/640x360_467000/index.m3u8` â€” active=`6`, reliability=`100.0%`, active_days=`0.0`
- `https://amg01076-lightningintern-actionhollywood-samsungnz-82rry.amagi.tv/ts-eu-w1-n2/playlist/amg01076-lightningintern-actionhollywood-samsungnz/cb543d19796c678e9cd43e66d2ef49a6f97d1fde1d6988693eb5518975d1073184bdfad39112b12d148f57d667656b554477ba599e2054a08b28d308706312779d86b17dc9ea4a4bed855a352bb17a0e32af5844927c4c278abe545bd37ff12e0615b10a3b046bc0b808fe254fc4815c8a62208caada7c3b285d599f0c08e1a557a7a983357ff1540e6a8c79bf1d3295907cac8a45ffd5804be51ad821a54bc0b0d1b1e165e7a60db7646598522c4d3072898503f3833de49ef2e15eed10962477bf398ab3876594e11ab869272081d240ea01c19920ce4c38b5049741be31e0408706bde842acacf48a0c1179ecfc0a307ce0c9a984ee2d73a53ead9dbf893a3cb8e6047442fe68da09222cdfa89843ca9043d6952b97bb64187791c315dbaeb385eea28405c9769d89a7ce4f252406280b8848bae004994ef97dbbc5072e4c4726fec2b5a553589688043438b51b6ecc167e75665fe91899da9f/38/1280x720_2657600/index.m3u8` â€” active=`6`, reliability=`100.0%`, active_days=`0.0`
- `https://amg01076-lightningintern-actionhollywood-samsungnz-82rry.amagi.tv/ts-eu-w1-n2/playlist/amg01076-lightningintern-actionhollywood-samsungnz/cb513f007f707b8f9fcd2164d5d33bdd844c3bdd0b61cb3071aa448f1dc01e5295c0a89da803ff20549970d865137d201d27974cb92953bc873eb754377b09779c88c1239bc64f5cadd90d2a3ad02b4800bc570ad526543c8abf584cd73fb42e5412be0f235334d8ee44ac7704c49d03de2b2996a9df696c7452599a5d58e7a03cf3c5c9659423a1939b2e2df63d7882dc1b8d8148abe3900ada16c554d92eafec81ab4ec44fb4bb5ed708f020011803709c927090c827d690fa3b7ff4f94f379d901d07d37e6c1cffdf70df3d04df87c5b57cef8420936934ba4fbb478d338b6ca533a68b658da2a1d64e4d38eb91153167e8ddf1dba0751fb468eebaa9c52b2aa6a0403107e87dc82e2e0f95ffe01d908c40c5e16dd6e2293e30d29e489ed2e3d1bff0be4b9a24d8cebbcd6e1500305270e137c7b664d53cc502c18c7405595e4fb99545cee5880d60822e4171f96c75427391b14fa639b026037138d427cc24/130/848x480_1249600/index.m3u8` â€” active=`6`, reliability=`100.0%`, active_days=`0.0`
- `https://amg00627-amg00627c29-rakuten-it-3989.playouts.now.amagi.tv/ts-eu-w1-n2/playlist/amg00627-banijayfast-mrbeanitcc-rakutenit/cb513f007f707b8f9fcd2164d5d33bdd844c3bdd0b61cb3071aa448f1dc01e5295c0a89da803ff20549970d865137d201d27974cb92953bc873eb754377b09779c88c1239bc64f5cadd90d2a3ad02b4800bc570ad526543c8abf584cd66bb77a5712b90d235334d8ee44ac7704c49d588c762996ffdb613178580ccb0c0ce3f43cf3c5c9659423a1939b2e2df63d7882dc1b8d8148abe3900ada16c554d92eafec81ab4ec44fb4bb5ed708f020011803709c927090c827d690fa3b7ff4f94f379d901d07d37e6c1cffdf70df3d04df87c5b57cef8420936934ba4fbb478d338b6ca533a68b658da2a1d64e4d38eb91153167e8ddf1dba0751fb468eebaa9c52b2aa6a0403107e87dc82e2e0f95ffe01d908c40c5e16dd6e2293e30d29e489ed2e3d1bff0be4b9a24d8cebbcd6e1500305270e137c7b664d53cc502c18c7405595e4fb99545cee5880a60822e5c71f96c7557c91b5ca5fe61a4c21c655a5713560e/140/426x240_511680/index.m3u8` â€” active=`6`, reliability=`100.0%`, active_days=`0.0`
- `https://amg01448-samsungin-news18bangla-samsungin-ad-qy.amagi.tv/ts-eu-w1-n2/playlist/amg01448-samsungin-news18bangla-samsungin/cb563f1b6573628a84c83778d2f562dba65928d80b6c852a6ab454876da91e588eac8d9ab30ea778149719b1670e74412c278b458b1b5495a523ec4e317f106a999ea20881db4d54e7c70e282aa3194f07af4c4ccf20502597ba4c4ac138e1200741bd5e3e1b378ee85fb07753938117da782182b08f6339780e0d9b5c5aeca308c141d0676de0bd5a7c2e62a74a26f5bf27978d58eed4c438da12c223b236b5a8c2f5a2301f525c51836acc3b1b4c2a3db88d7c81c05eb7a0f401ff31b04a347974f5ab91eb5c32c4342bec7a62a9cd07c932b4e113887230b20e914ece57e00ef859f6b517f2e7d35725305abcaf1f29c183c5d9caf8bb099f58c802a9421036e9d7197d55c06ed96d053d87c2f21b96c82f97dc08a8bb731434cc900aced3e2c3a788dc1bc765e6cefa8d2502563b523dd009ebda4ccb39d17d9fcb110a55590bf8c9028ad58f1e136a5d898d5b9b4249e99bb882d90f29c32f4e09bf2e8a0d770ba6514075eb38e1e0552eee020f963e29f4483fe313aee8cc942e3736be5dfdf689a52f4d135159b6cb0ecfce7272/120/1280x720_1599000/index.m3u8` â€” active=`6`, reliability=`100.0%`, active_days=`0.0`
- `https://amg01448-samsungin-news18bangla-samsungin-ad-qy.amagi.tv/ts-eu-w1-n2/playlist/amg01448-samsungin-news18bangla-samsungin/cb573e1e657b6c9098c93878d1f14682a07b3dcb0e6c886470af4a9765d9775884b7e1bfb415aa204cd717d80e0c69484d168b59822966928c01f1152b791473849bb46baac15056ef8d102b28b36a7d00a85f57893a56218ea7495ec779b0205246b05e6d507f88b85fae6b53c4d60b96772ddfaec0633b75090a9f555bb0a05af09daa676de0bd5a7c2e62a74a26f5bf27978d58eed4c438da12c223b236b5a8c2f5a2301f525c51836acc3b1b4c2a3db88d7c81c05eb7a0fa2b4cf4cebec47c278494b284240b87544b55f6f8dfb06bb5739cc34d090746de54e919d89dad4bd3c771e3511958857f083218a9c1496824a1aa8c85e80a12b361feaeecce497df3dd39775dc061d423646ddead8b5cbc9244cdf60f8cba7c0578d8c913a4cbe6caaf919d5a9020fdc2f6b3345601365755c80ef4da4ed33bd275ad8142730c0d77ac9c54d68f960b633501d5d62cb3797e95d28596c7745288073f5ffb6bcd541566af65392a054c26149cd4efba0bd56dbd853c3ddb50f381351eccd3/156/1280x720_1599000/index.m3u8` â€” active=`6`, reliability=`100.0%`, active_days=`0.0`
