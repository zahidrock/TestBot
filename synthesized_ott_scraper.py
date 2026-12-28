"""
Auto-Synthesized OTT & IPTV Scraper Module
Generated automatically by script_analyzer_builder.py (V2.5)
"""
from __future__ import annotations
from typing import Any, Dict, List

SYNTHESIZED_VERIFIED_ENDPOINTS: List[str] = [
    "http://103.190.133.68:1935/news21live/live/chunklist_w870394000.m3u8",
    "http://115.187.41.216:8080/hls/amardigital/index.m3u8#fb:M3U_World_4K",
    "http://173.225.32.123/Cozi-2358/index.m3u8",
    "http://178.33.224.197:1935/euroindiemusic/euroindiemusic/playlist.m3u8",
    "http://23.237.104.106:8080/USA_NAT_GEO/index.m3u8",
    "http://23.237.104.27:8080/USA_DISCOVERY/index.m3u8",
    "http://31.42.176.223:80/live.ts?channelId=132160&uid=10223&deviceMac=00:1A:79:07:07:43#K3NDC",
    "http://85.237.89.160:9590/usa-s/ESPN-HD/index.m3u8",
    "http://85.237.89.160:9590/usa-s/FOX-SPORTS-1/index.m3u8#fb:M3U_World_4K",
    "http://88.212.15.50/live/test_black/playlist.m3u8",
    "http://88.212.7.14/live/travel_xp/index.m3u8",
    "http://amg00627-banijaygroup-surviour-uk-samsunguk-uyz22.amagi.tv/ts-eu-w1-n2/playlist/amg00627-banijaygroup-survivor-samsunguk/playlist.m3u8",
    "http://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/anandatv.stream/index.m3u8",
    "http://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/rtv-sg.stream/index.m3u8",
    "http://htvajyalint.mada.ps:8888/ajyalint/index.m3u8",
    "http://hz1.teleport.cc/HLS/SD0.ts",
    "http://stream.mediawork.cz/retrotv//retrotvHQ1/playlist.m3u8",
    "http://team-tv.co:81/milan/index.m3u8",
    "http://v.cdntv.online/video_error/block.m3u8",
    "https://183.giatvcdn.com/giatvplayout7/giatv-212178/playlist.m3u8",
    "https://37ed58e7.wurl.com/master/f36d25e7e52f1ba8d7e56eb859c636563214f541/Vml6aW9fTVNHU3BvcnRzWm9uZV9ITFM/playlist.m3u8",
    "https://5dd3981940faa.streamlock.net/thikanatv/thikanatv/playlist.m3u8",
    "https://5ed325193d4e1.streamlock.net:444/LiveTV/KTVHD/chunklist.m3u8",
    "https://a-cdn.herringnetwork.com/affiliate/awee/playlist.m3u8",
    "https://a-cdn.klowdtv.com/live2/gsn_720p/playlist.m3u8",
    "https://aasthaott.akamaized.net/110923/smil:aasthausa.smil/playlist.m3u8",
    "https://abpmitv.akamaized.net/hls/live/2042842/abpnews/master.m3u8",
    "https://account19.livebox.co.in/Anandabarta2hls/live.m3u8",
    "https://ads.its-newid.net/api/manifest.m3u8?ads.service_id=GB1700007PK&channel_id=newid_343&tp=samsung_tvplus",
    "https://amg00056-amg00056c13-rakuten-es-3246.playouts.now.amagi.tv/playlist.m3u8",
    "https://amg00312-amg00312c30-amgplt0022.playout.now3.amagi.tv/ts-us-e2-n2/playlist/amg00312-amg00312c30-amgplt0022/playlist.m3u8",
    "https://amg00627-amg00627c29-rakuten-it-3989.playouts.now.amagi.tv/ts-eu-w1-n2/playlist/amg00627-banijayfast-mrbeanitcc-rakutenit/cb573e1e657b6c9098c93878d1f14682a07b3dcb0e6c886470af4a9765d9775884b7e1bfb415aa204cd717d80e0c69484d168b59822966928c01f1152b791473849bb46baac15056ef8d102b28b36a7d00a85f57893a56218ea7495ec779b6780016ed5f3e507f88b85fae6b53c4d60b9677218dfbc0653f2c5c09975559e3f35faa9daa676de0bd5a7c2e62a74a26f5bf27978d58eed4c438da12c223b236b5a8c2f5a2301f525c51836acc3b1b4c2a3db88d7c81c05eb7a0fa2b4cf4cebec47c278494b284240b87544b55f6f8dfb06bb5739cc34d090746de54e919d89dad4bd3c771e3511958857f083218a9c1496824a1aa8c85e80a12b361feaeecce497df3dd39775dc061d423646ddead8b5cbc9244cdf60f8cba7c0578d8c913a4cbe6caaf919d5a9020fdc2f6b3345601365755c80ef4da4ed33bd275ad8142730c0d77ac9c54d68f960b633501d5d62cb3797e95d28596c7745288073f5ffb6bcd541566af65392e054c12149cd4ef0898a8d2c3e370b12714c2da749b05f8/152/1920x1080_6046040/index.m3u8",
    "https://amg00841-aenetworksukane-mysterytv-samsunguk-mggb7.amagi.tv/ts-eu-w1-n2/playlist/amg00841-aenetworksukane-mysterytv-samsunguk/playlist.m3u8",
    "https://amg00841-aenetworksukane-worldwartv-samsunguk-fiod1.amagi.tv/ts-eu-w1-n2/playlist/amg00841-aenetworksukane-worldwartv-samsunguk/playlist.m3u8",
    "https://amg00841-amg00841c7-rakuten-uk-2820.playouts.now.amagi.tv/playlist/amg00841-aeemeafast-historyhuntersrakuten-rakutenuk/playlist.m3u8",
    "https://amg00861-terninternation-inwild-samsunguk-w5wic.amagi.tv/playlist/amg00861-terninternation-inwild-samsunguk/playlist.m3u8",
    "https://amg00966-amg00966c1-freelivesports-emea-7712.playouts.now.amagi.tv/ts-eu-w1-n2/playlist/amg00966-anthem-tnawrestling-freelivesportsemea/playlist.m3u8",
    "https://amg01074-fueltv-fueltvau-samsungau-g09kq.amagi.tv/playlist/amg01074-fueltv-fueltvau-samsungau/playlist.m3u8",
    "https://amg01076-amg01076c16-samsung-gb-4793.playouts.now.amagi.tv/playlist/amg01076-lightning-kcvideogameseng-samsunggb/playlist.m3u8",
    "https://amg01076-lightningintern-actionhollywood-samsungnz-82rry.amagi.tv/playlist/amg01076-lightningintern-actionhollywood-samsungnz/playlist.m3u8",
    "https://amg01076-lightningintern-actionhollywood-samsungnz-82rry.amagi.tv/ts-eu-w1-n2/playlist/amg01076-lightningintern-actionhollywood-samsungnz/cb513f007f707b8f9fcd2164d5d33bdd844c3bdd0b61cb3071aa448f1dc01e5295c0a89da803ff20549970d865137d201d27974cb92953bc873eb754377b09779c88c1239bc64f5cadd90d2a3ad02b4800bc570ad526543c8abf584cd46ae32d0146bb0d235334d8ee44ac7704c49d58827d7b96f9db636d2e530e9e0f59e1a53cf3c5c9659423a1939b2e2df63d7882dc1b8d8148abe3900ada16c554d92eafec81ab4ec44fb4bb5ed708f020011803709c927090c827d690fa3b7ff4f94f379d901d07d37e6c1cffdf70df3d04df87c5b57cef8420936934ba4fbb478d338b6ca533a68b658da2a1d64e4d38eb91153167e8ddf1dba0751fb468eebaa9c52b2aa6a0403107e87dc82e2e0f95ffe01d908c40c5e16dd6e2293e30d29e489ed2e3d1bff0be4b9a24d8cebbcd6e1500305270e137c7b664d53cc502c18c7405595e4fb99545cee48f0ed003aa7727e6b2eec3254643ae38cc591c5cd656a67636/60/1920x1080_4716800/index.m3u8",
    "https://amg01076-lightningintern-actionhollywood-samsungnz-82rry.amagi.tv/ts-eu-w1-n2/playlist/amg01076-lightningintern-actionhollywood-samsungnz/cb513f007f707b8f9fcd2164d5d33bdd844c3bdd0b61cb3071aa448f1dc01e5295c0a89da803ff20549970d865137d201d27974cb92953bc873eb754377b09779c88c1239bc64f5cadd90d2a3ad02b4800bc570ad526543c8abf584cd73fb42e5412be0f235334d8ee44ac7704c49d03de2b2996a9df696c7452599a5d58e7a03cf3c5c9659423a1939b2e2df63d7882dc1b8d8148abe3900ada16c554d92eafec81ab4ec44fb4bb5ed708f020011803709c927090c827d690fa3b7ff4f94f379d901d07d37e6c1cffdf70df3d04df87c5b57cef8420936934ba4fbb478d338b6ca533a68b658da2a1d64e4d38eb91153167e8ddf1dba0751fb468eebaa9c52b2aa6a0403107e87dc82e2e0f95ffe01d908c40c5e16dd6e2293e30d29e489ed2e3d1bff0be4b9a24d8cebbcd6e1500305270e137c7b664d53cc502c18c7405595e4fb99545cee5880d60822e4171f96c75427391b14fa639b026037138d427cc24/130/640x360_1020800/index.m3u8",
    "https://amg01131-tracetv-tracelatina-klowdtv-v10em.amagi.tv/playlist/amg01131-tracetv-tracelatina-klowdtv/playlist.m3u8",
    "https://amg01269-amg01269c1-distrotv-us-5379.playouts.now.amagi.tv/playlist/amg01269-willowtvfast-willowplus-distrotvus/playlist.m3u8",
    "https://amg01314-cgtn-amg01314c2-rakuten-us-1319.playouts.now.amagi.tv/cgtn-fr-rakuten/playlist480p.m3u8",
    "https://amg01329-otterainc-toongoggles-samsungau-ad-4c.amagi.tv/playlist/amg01329-otterainc-toongoggles-samsungau/playlist.m3u8",
    "https://amg01334-beinsportsllc-beinxtraesp-localnow-aekzc.amagi.tv/playlist.m3u8",
    "https://amg01412-xiaomiasia-abpananda-xiaomi-lzyzw.amagi.tv/ts-ap-s1-n1/playlist/amg01412-xiaomiasia-abpananda-xiaomi/playlist.m3u8",
    "https://amg01412-xiaomiasia-abpnews-xiaomi-szg3x.amagi.tv/ts-eu-w1-n2/playlist/amg01412-xiaomiasia-abpnews-xiaomi/playlist.m3u8",
    "https://amg01412-xiaomiasia-sagamusicharyanvi-xiaomi-0v34j.amagi.tv/playlist/amg01412-xiaomiasia-sagamusicharyanvi-xiaomi/playlist.m3u8",
    "https://amg01412-xiaomiasia-yrfmusic-xiaomi-1rmk2.amagi.tv/playlist/amg01412-xiaomiasia-yrfmusic-xiaomi/playlist.m3u8",
    "https://amg01412-xiaomiasia-zeebusiness-xiaomi-ywrtm.amagi.tv/playlist/amg01412-xiaomiasia-zeebusiness-xiaomi/playlist.m3u8",
    "https://amg01412-xiaomiasia-zeenews-xiaomi-nkeug.amagi.tv/ts-ap-s1-n1/playlist/amg01412-xiaomiasia-zeenews-xiaomi/playlist.m3u8",
    "https://amg01438-amg01438c29-vizio-us-10903.playouts.now.amagi.tv/playlist.m3u8",
    "https://amg01438-ewscrippscompan-courttv-tablo-nbcc7.amagi.tv/playlist/amg01438-ewscrippscompan-courttv-tablo/playlist.m3u8",
    "https://amg01438-ewscrippscompan-courttv-tablo-nbcc7.amagi.tv/ts-us-e2-n2/playlist/amg01438-ewscrippscompan-courttv-tablo/playlist.m3u8?route_version=v2",
    "https://amg01444-tennischannelth-tennischannelnl-samsungnl-x3dq1.amagi.tv/playlist/amg01444-tennischannelth-tennischannelnl-samsungnl/playlist.m3u8",
    "https://amg01448-samsungin-news18bangla-samsungin-ad-qy.amagi.tv/ts-eu-w1-n2/playlist/amg01448-samsungin-news18bangla-samsungin/cb573e1e657b6c9098c93878d1f14682a07b3dcb0e6c886470af4a9765d9775884b7e1bfb415aa204cd717d80e0c69484d168b59822966928c01f1152b791473849bb46baac15056ef8d102b28b36a7d00a85f57893a56218ea7495ec779b0205246b05e6d507f88b85fae6b53c4d60b96772ddfaec0633b75090a9f555bb0a05af09daa676de0bd5a7c2e62a74a26f5bf27978d58eed4c438da12c223b236b5a8c2f5a2301f525c51836acc3b1b4c2a3db88d7c81c05eb7a0fa2b4cf4cebec47c278494b284240b87544b55f6f8dfb06bb5739cc34d090746de54e919d89dad4bd3c771e3511958857f083218a9c1496824a1aa8c85e80a12b361feaeecce497df3dd39775dc061d423646ddead8b5cbc9244cdf60f8cba7c0578d8c913a4cbe6caaf919d5a9020fdc2f6b3345601365755c80ef4da4ed33bd275ad8142730c0d77ac9c54d68f960b633501d5d62cb3797e95d28596c7745288073f5ffb6bcd541566af65392a054c26149cd4efba0bd56dbd853c3ddb50f381351eccd3/156/1920x1080_2790000/index.m3u8",
    "https://amg01448-samsungin-tv9bangla-samsungin-9lgnh.amagi.tv/playlist/amg01448-samsungin-tv9bangla-samsungin/playlist.m3u8",
    "https://asianet-prasarbharati.vgcdn.net/out/v1/bd05c931d9d94d288bbe455cc0f7e229/playlist.m3u8",
    "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/1200-00183.ts",
    "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/1200-00185.ts",
    "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/1200-00186.ts",
    "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/512-00188.ts",
    "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/512-00190.ts",
    "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/512-00192.ts",
    "https://banglajagotv.livebox.co.in/banglajagohls/24x7.m3u8",
    "https://cc-3cyxq80qusspd.akamaized.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-3cyxq80qusspd/playlist.m3u8",
    "https://cc-pisq3rszc5kpz.akamaized.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-pisq3rszc5kpz/OTM/OTM_BhaktiFlix-SCTE_SAMSUNG/playlist.m3u8",
    "https://cc-szrmqvu8zkg16.akamaized.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-szrmqvu8zkg16/greengold/stream/grngld/playlist.m3u8",
    "https://cc-wsuyg2uxeak04.akamaized.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-wsuyg2uxeak04/master.m3u8",
    "https://cdn-euronews.akamaized.net/live/eds/africanews-fr/25050/index.m3u8",
    "https://cdn-ue1-prod.tsv2.amagi.tv/linear/amg01415-waterbearnetwor-waterbear-samsungnl/playlist.m3u8",
    "https://cdn.pishow.tv/ott/live/14/master.m3u8",
    "https://cdn.pishow.tv/ott/live/227/master.m3u8",
    "https://cdn.pishow.tv/ott/live/234/master.m3u8",
    "https://cdn.pishow.tv/ott/live/969/master.m3u8",
    "https://cdn.pishow.tv/ott/live/993/master.m3u8",
    "https://d1dclv062w81ra.cloudfront.net/playlist.m3u8",
    "https://d1y1fq5zo7b6pt.cloudfront.net/v1/master/071c0467fcd02420cdf0d8a1ca3524b96c27a151/hkmusic/HKTV/HKMusic/playlist.m3u8",
    "https://d2gvyg6lvauoko.cloudfront.net/230226/studiooneplus/playlist.m3u8?hdnts=st=1735898689~exp=1835898688~acl=*~hmac=f5fe24724fe05481e3841f9eb5ab8efdee0a3dd83645ae9dcf45703f525bab7b",
    "https://d2lk5u59tns74c.cloudfront.net/out/v1/218f9e64bdce42369500e93cff50572f/index.m3u8",
    "https://d2lk5u59tns74c.cloudfront.net/out/v1/29c92e0bef954a6d9b0908d1be29c1f0/index.m3u8",
    "https://d2lk5u59tns74c.cloudfront.net/out/v1/40f46fa036df45ee9d28b6eda42eb27c/index.m3u8",
    "https://d2lk5u59tns74c.cloudfront.net/out/v1/60ab07b02a2942498cdd81f045a625a1/index.m3u8",
    "https://d2lk5u59tns74c.cloudfront.net/out/v1/6938ef4f35324389bf08c16b7e8cd1f7/index.m3u8",
    "https://d2lk5u59tns74c.cloudfront.net/out/v1/75f3183e143240a29fbddd502a6a3f8d/index.m3u8",
    "https://d2lk5u59tns74c.cloudfront.net/out/v1/8b75afc6576f450e8f554b6c877681d2/index.m3u8",
    "https://d2lk5u59tns74c.cloudfront.net/out/v1/aed713462c734923aac946a547265288/index.m3u8",
    "https://d2lk5u59tns74c.cloudfront.net/out/v1/f5846689505a485a8d4d4c424009c1b3/index.m3u8",
    "https://d2lk5u59tns74c.cloudfront.net/out/v1/ffc601b3dc8d41c5b09115702538d75a/index.m3u8",
    "https://d3c7vdfq3tyeyw.cloudfront.net/v1/master/071c0467fcd02420cdf0d8a1ca3524b96c27a151/rusk_media/v1/channel/ruskmedia/germane.m3u8",
    "https://d3f088nnrrvkwf.cloudfront.net/v1/amc_anime_x_hidive_1/samsungheadend_us/latest/main/hls/playlist.m3u8",
    "https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/2774c390ad884e06a7b0257c8489e23d/index.m3u8",
    "https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/4f81bc8d13dd49b484da35988abb8729/index.m3u8",
    "https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/4f8d92312b9a4783bbd706cf7ed86085/index.m3u8",
    "https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/52b998e9510d41c29ad2ceca8ea3d849/index.m3u8",
    "https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/a3e6a5fec4354ec4ae0ca5ed539ff641/index.m3u8",
    "https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/b17adfe543354fdd8d189b110617cddd/index.m3u8",
    "https://da86m1sqpm3o0.cloudfront.net/28072023/smil:starasianet.smil/chunklist_b1928000.m3u8",
    "https://da86m1sqpm3o0.cloudfront.net/28072023/smil:starjalsha.smil/chunklist_b1928000.m3u8",
    "https://dash2.antik.sk/live/1plus1_marathon/playlist.m3u8",
    "https://dbcanada.sonarbanglatv.com/azantv/atv/index.m3u8",
    "https://dcn72a38509t.cloudfront.net/v1/master/071c0467fcd02420cdf0d8a1ca3524b96c27a151/hkpravachan/HKTV/HKPravachan/playlist.m3u8",
    "https://de3osy3rc63bo.cloudfront.net/v1/master/071c0467fcd02420cdf0d8a1ca3524b96c27a151/hktv/HKTV/HKWebApp/playlist.m3u8",
    "https://deshitv.deshitv24.net/live/myStream/playlist.m3u8",
    "https://edge15.vedge.infomaniak.com/livecast/tvm3/playlist.m3u8",
    "https://fta.ektv.in/live/15/master.m3u8",
    "https://fta.ektv.in/live/469/master.m3u8",
    "https://fta.ektv.in/live/577/master.m3u8",
    "https://fta.ektv.in/live/584/master.m3u8",
    "https://fta.ektv.in/live/592/master.m3u8",
    "https://fta.ektv.in/live/700/master.m3u8",
    "https://iptv-org.github.io/iptv/categories/kids.m3u",
    "https://iptv-org.github.io/iptv/categories/movies.m3u",
    "https://iptv-org.github.io/iptv/categories/sports.m3u",
    "https://iptv-org.github.io/iptv/countries/bd.m3u",
    "https://iptv-org.github.io/iptv/countries/in.m3u",
    "https://iptv-org.github.io/iptv/index.m3u",
    "https://iptv-org.github.io/iptv/languages/ben.m3u",
    "https://janya-digimix.akamaized.net/vglive-sk-351398/spanish/ngrp:angelspanish_all/playlist.m3u8",
    "https://jmp2.uk/plu-5dbfedccc563080009b60f4a.m3u8",
    "https://jmp2.uk/plu-60dafb9a0df1ba000758d37b.m3u8",
    "https://jmp2.uk/plu-642abea1283aa4000805bb5b.m3u8",
    "https://jmp2.uk/plu-6514346fa76507000887d441.m3u8",
    "https://jmp2.uk/plu-654a4ab92c1d330008657ae5.m3u8",
    "https://jmp2.uk/plu-655ca7405812e80008883d4e.m3u8",
    "https://jmp2.uk/plu-6578843432c1b300089a9a98.m3u8",
    "https://jmp2.uk/plu-65790cda6e4f6a0008768764.m3u8",
    "https://jmp2.uk/plu-65d87a908145cb0008265c6d.m3u8",
    "https://jmp2.uk/plu-65d87fa0f7f0af0008b2358b.m3u8",
    "https://jmp2.uk/plu-6759eeb1bd523200083b4f29.m3u8",
    "https://jmp2.uk/plu-6850408053d981d1fdb01696.m3u8",
    "https://jmp2.uk/plu-686e7499e0ecf0e0cc25dbe3.m3u8",
    "https://jmp2.uk/plu-68bb162bb3900870ec364cbe.m3u8",
    "https://jmp2.uk/plu-691b023a7613e09a8b209539.m3u8",
    "https://jmp2.uk/plu-69a164f76c0414a7ec68de54.m3u8",
    "https://jmp2.uk/plu-69dd5d7bfcb9bf5e3063cb16.m3u8",
    "https://linear-888.frequency.stream/dist/xumo/888/hls/master/playlist.m3u8",
    "https://live.skystream.in/live/vbcthdpza/index.m3u8",
    "https://live.we2live.in/dheerantv/dheerantv/playlist.m3u8",
    "https://livelegitpro.in/hls2/newstime/index.m3u8",
    "https://livetv.tarangplus.in/alankar-origin/live/playlist.m3u8",
    "https://livingindiaottlive.akamaized.net/livingindia/index.m3u8",
    "https://mcncdndigital.com/WorldPunjabiTV/livestream/playlist.m3u8",
    "https://mediaserver.abnvideos.com/streams/abnsat.m3u8",
    "https://mumbai-edge.smartplaytv.in/AdhyatmTV/index.m3u8",
    "https://mumbai-edge.smartplaytv.in/AnjaliTV/index.m3u8",
    "https://mumt04.tangotv.in/m18aqlK4GOLDMINEMOVIES/index.m3u8",
    "https://mumt04.tangotv.in/m18aqlK4SVBCTELUGU/index.m3u8",
    "https://mumt05.tangotv.in/87NeALx2GYANDARSHAN/index.m3u8",
    "https://mumt06.tangotv.in/qYyB8fXVREPUBLICBHARAT/index.m3u8",
    "https://origin.dpsgo.com/ssai/event/f4TrySe8SoiGF8Lu3EIq1g/master.m3u8",
    "https://raw.githubusercontent.com/Free-TV/IPTV/master/playlist.m3u8",
    "https://raw.githubusercontent.com/iptv-org/iptv/master/streams/bd.m3u",
    "https://raw.githubusercontent.com/iptv-org/iptv/master/streams/in.m3u",
    "https://rtvelivestream.rtve.es/rtvesec/24h/24h_main_dvr.m3u8",
    "https://samitaorigin.tangotv.in/APNAPUNJAB/SAMITAORIGIN/index.m3u8",
    "https://samsungau-rialtosamsungaustralia-al2rg.amagi.tv/playlist/samsungau-rialtosamsungaustralia/playlist.m3u8",
    "https://server.thelegitpro.in/kalingatv/kalingatv/index.m3u8",
    "https://server.zillarbarta.com/zbbhakti/index.m3u8",
    "https://server.zillarbarta.com/zbcatun/video.m3u8",
    "https://ssai.aniview.com/api/v1/hls/stream.m3u8?AVS_SSAIID=67c0c39764ad6f7dab07aa0b&AV_APPNAME=[ADS.APP_NAME",
    "https://stream.diyatvinc.com/diya.m3u8",
    "https://stream.ottlive.co.in/aajkikhabar/index.m3u8",
    "https://stream.ottlive.co.in/aryatvtamil/index.m3u8",
    "https://stream.ottlive.co.in/rplusgold/index.m3u8",
    "https://streams.tangotv.in/REPUBLICBHARAT/ORIGIN/index.m3u8",
    "https://streams.tangotv.in/SHEMAROOTV/ORIGIN/index.m3u8",
    "https://toffeelive.com/en",
    "https://vglivessai.akamaized.net/sg/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/7c8ab820-a4ad-4c48-b326-2d7bc6639cef/index.m3u8",
    "https://vglivessai.akamaized.net/sg/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/e5dcc9dc-3a33-4b19-a361-5a5b3aa022f7/index.m3u8",
    "https://www.cloudflare-terms-of-service-abuse.com/stream.ts",
    "https://yuppnimrestreammum.akamaized.net/181224/smil:aradanatv.smil/playlist.m3u8?hdnts=st=1735898689~exp=1835898688~acl=*~hmac=f5fe24724fe05481e3841f9eb5ab8efdee0a3dd83645ae9dcf45703f525bab7b",
]

SYNTHESIZED_ENDPOINT_DETAILS: List[Dict[str, Any]] = [
  {
    "url": "http://103.190.133.68:1935/news21live/live/chunklist_w870394000.m3u8",
    "verified_count": 1,
    "score": 33.13,
    "verified_streams": [
      {
        "url": "http://103.190.133.68:1935/news21live/live/chunklist_w870394000.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "http://115.187.41.216:8080/hls/amardigital/index.m3u8#fb:M3U_World_4K",
    "verified_count": 1,
    "score": 24.34,
    "verified_streams": [
      {
        "url": "http://115.187.41.216:8080/hls/amardigital/index.m3u8#fb:M3U_World_4K",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "http://173.225.32.123/Cozi-2358/index.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "http://173.225.32.123/Cozi-2358/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "http://178.33.224.197:1935/euroindiemusic/euroindiemusic/playlist.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "http://178.33.224.197:1935/euroindiemusic/euroindiemusic/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "http://23.237.104.106:8080/USA_NAT_GEO/index.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "http://23.237.104.106:8080/USA_NAT_GEO/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "http://23.237.104.27:8080/USA_DISCOVERY/index.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "http://23.237.104.27:8080/USA_DISCOVERY/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "http://31.42.176.223:80/live.ts?channelId=132160&uid=10223&deviceMac=00:1A:79:07:07:43#K3NDC",
    "verified_count": 1,
    "score": 31.17,
    "verified_streams": [
      {
        "url": "http://31.42.176.223:80/live.ts?channelId=132160&uid=10223&deviceMac=00:1A:79:07:07:43#K3NDC",
        "kind": "ts",
        "reason": "verified_mpeg_ts"
      }
    ]
  },
  {
    "url": "http://85.237.89.160:9590/usa-s/ESPN-HD/index.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "http://85.237.89.160:9590/usa-s/ESPN-HD/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "http://85.237.89.160:9590/usa-s/FOX-SPORTS-1/index.m3u8#fb:M3U_World_4K",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "http://85.237.89.160:9590/usa-s/FOX-SPORTS-1/index.m3u8#fb:M3U_World_4K",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "http://88.212.15.50/live/test_black/playlist.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "http://88.212.15.50/live/test_black/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "http://88.212.7.14/live/travel_xp/index.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "http://88.212.7.14/live/travel_xp/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "http://amg00627-banijaygroup-surviour-uk-samsunguk-uyz22.amagi.tv/ts-eu-w1-n2/playlist/amg00627-banijaygroup-survivor-samsunguk/playlist.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "http://amg00627-banijaygroup-surviour-uk-samsunguk-uyz22.amagi.tv/ts-eu-w1-n2/playlist/amg00627-banijaygroup-survivor-samsunguk/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "http://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/anandatv.stream/index.m3u8",
    "verified_count": 1,
    "score": 29.98,
    "verified_streams": [
      {
        "url": "http://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/anandatv.stream/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "http://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/rtv-sg.stream/index.m3u8",
    "verified_count": 1,
    "score": 33.08,
    "verified_streams": [
      {
        "url": "http://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/rtv-sg.stream/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "http://htvajyalint.mada.ps:8888/ajyalint/index.m3u8",
    "verified_count": 1,
    "score": 33.3,
    "verified_streams": [
      {
        "url": "http://htvajyalint.mada.ps:8888/ajyalint/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "http://hz1.teleport.cc/HLS/SD0.ts",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "http://hz1.teleport.cc/HLS/SD0.ts",
        "kind": "ts",
        "reason": "verified_mpeg_ts"
      }
    ]
  },
  {
    "url": "http://stream.mediawork.cz/retrotv//retrotvHQ1/playlist.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "http://stream.mediawork.cz/retrotv//retrotvHQ1/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "http://team-tv.co:81/milan/index.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "http://team-tv.co:81/milan/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "http://v.cdntv.online/video_error/block.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "http://v.cdntv.online/video_error/block.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://183.giatvcdn.com/giatvplayout7/giatv-212178/playlist.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://183.giatvcdn.com/giatvplayout7/giatv-212178/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://37ed58e7.wurl.com/master/f36d25e7e52f1ba8d7e56eb859c636563214f541/Vml6aW9fTVNHU3BvcnRzWm9uZV9ITFM/playlist.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://37ed58e7.wurl.com/master/f36d25e7e52f1ba8d7e56eb859c636563214f541/Vml6aW9fTVNHU3BvcnRzWm9uZV9ITFM/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://5dd3981940faa.streamlock.net/thikanatv/thikanatv/playlist.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://5dd3981940faa.streamlock.net/thikanatv/thikanatv/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://5ed325193d4e1.streamlock.net:444/LiveTV/KTVHD/chunklist.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://5ed325193d4e1.streamlock.net:444/LiveTV/KTVHD/chunklist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://a-cdn.herringnetwork.com/affiliate/awee/playlist.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://a-cdn.herringnetwork.com/affiliate/awee/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://a-cdn.klowdtv.com/live2/gsn_720p/playlist.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://a-cdn.klowdtv.com/live2/gsn_720p/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://aasthaott.akamaized.net/110923/smil:aasthausa.smil/playlist.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://aasthaott.akamaized.net/110923/smil:aasthausa.smil/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://abpmitv.akamaized.net/hls/live/2042842/abpnews/master.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://abpmitv.akamaized.net/hls/live/2042842/abpnews/master.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://account19.livebox.co.in/Anandabarta2hls/live.m3u8",
    "verified_count": 1,
    "score": 33.31,
    "verified_streams": [
      {
        "url": "https://account19.livebox.co.in/Anandabarta2hls/live.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://ads.its-newid.net/api/manifest.m3u8?ads.service_id=GB1700007PK&channel_id=newid_343&tp=samsung_tvplus",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://ads.its-newid.net/api/manifest.m3u8?ads.service_id=GB1700007PK&channel_id=newid_343&tp=samsung_tvplus",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://amg00056-amg00056c13-rakuten-es-3246.playouts.now.amagi.tv/playlist.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://amg00056-amg00056c13-rakuten-es-3246.playouts.now.amagi.tv/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://amg00312-amg00312c30-amgplt0022.playout.now3.amagi.tv/ts-us-e2-n2/playlist/amg00312-amg00312c30-amgplt0022/playlist.m3u8",
    "verified_count": 1,
    "score": 33.16,
    "verified_streams": [
      {
        "url": "https://amg00312-amg00312c30-amgplt0022.playout.now3.amagi.tv/ts-us-e2-n2/playlist/amg00312-amg00312c30-amgplt0022/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://amg00627-amg00627c29-rakuten-it-3989.playouts.now.amagi.tv/ts-eu-w1-n2/playlist/amg00627-banijayfast-mrbeanitcc-rakutenit/cb573e1e657b6c9098c93878d1f14682a07b3dcb0e6c886470af4a9765d9775884b7e1bfb415aa204cd717d80e0c69484d168b59822966928c01f1152b791473849bb46baac15056ef8d102b28b36a7d00a85f57893a56218ea7495ec779b6780016ed5f3e507f88b85fae6b53c4d60b9677218dfbc0653f2c5c09975559e3f35faa9daa676de0bd5a7c2e62a74a26f5bf27978d58eed4c438da12c223b236b5a8c2f5a2301f525c51836acc3b1b4c2a3db88d7c81c05eb7a0fa2b4cf4cebec47c278494b284240b87544b55f6f8dfb06bb5739cc34d090746de54e919d89dad4bd3c771e3511958857f083218a9c1496824a1aa8c85e80a12b361feaeecce497df3dd39775dc061d423646ddead8b5cbc9244cdf60f8cba7c0578d8c913a4cbe6caaf919d5a9020fdc2f6b3345601365755c80ef4da4ed33bd275ad8142730c0d77ac9c54d68f960b633501d5d62cb3797e95d28596c7745288073f5ffb6bcd541566af65392e054c12149cd4ef0898a8d2c3e370b12714c2da749b05f8/152/1920x1080_6046040/index.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://amg00627-amg00627c29-rakuten-it-3989.playouts.now.amagi.tv/ts-eu-w1-n2/playlist/amg00627-banijayfast-mrbeanitcc-rakutenit/cb573e1e657b6c9098c93878d1f14682a07b3dcb0e6c886470af4a9765d9775884b7e1bfb415aa204cd717d80e0c69484d168b59822966928c01f1152b791473849bb46baac15056ef8d102b28b36a7d00a85f57893a56218ea7495ec779b6780016ed5f3e507f88b85fae6b53c4d60b9677218dfbc0653f2c5c09975559e3f35faa9daa676de0bd5a7c2e62a74a26f5bf27978d58eed4c438da12c223b236b5a8c2f5a2301f525c51836acc3b1b4c2a3db88d7c81c05eb7a0fa2b4cf4cebec47c278494b284240b87544b55f6f8dfb06bb5739cc34d090746de54e919d89dad4bd3c771e3511958857f083218a9c1496824a1aa8c85e80a12b361feaeecce497df3dd39775dc061d423646ddead8b5cbc9244cdf60f8cba7c0578d8c913a4cbe6caaf919d5a9020fdc2f6b3345601365755c80ef4da4ed33bd275ad8142730c0d77ac9c54d68f960b633501d5d62cb3797e95d28596c7745288073f5ffb6bcd541566af65392e054c12149cd4ef0898a8d2c3e370b12714c2da749b05f8/152/1920x1080_6046040/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://amg00841-aenetworksukane-mysterytv-samsunguk-mggb7.amagi.tv/ts-eu-w1-n2/playlist/amg00841-aenetworksukane-mysterytv-samsunguk/playlist.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://amg00841-aenetworksukane-mysterytv-samsunguk-mggb7.amagi.tv/ts-eu-w1-n2/playlist/amg00841-aenetworksukane-mysterytv-samsunguk/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://amg00841-aenetworksukane-worldwartv-samsunguk-fiod1.amagi.tv/ts-eu-w1-n2/playlist/amg00841-aenetworksukane-worldwartv-samsunguk/playlist.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://amg00841-aenetworksukane-worldwartv-samsunguk-fiod1.amagi.tv/ts-eu-w1-n2/playlist/amg00841-aenetworksukane-worldwartv-samsunguk/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://amg00841-amg00841c7-rakuten-uk-2820.playouts.now.amagi.tv/playlist/amg00841-aeemeafast-historyhuntersrakuten-rakutenuk/playlist.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://amg00841-amg00841c7-rakuten-uk-2820.playouts.now.amagi.tv/playlist/amg00841-aeemeafast-historyhuntersrakuten-rakutenuk/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://amg00861-terninternation-inwild-samsunguk-w5wic.amagi.tv/playlist/amg00861-terninternation-inwild-samsunguk/playlist.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://amg00861-terninternation-inwild-samsunguk-w5wic.amagi.tv/playlist/amg00861-terninternation-inwild-samsunguk/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://amg00966-amg00966c1-freelivesports-emea-7712.playouts.now.amagi.tv/ts-eu-w1-n2/playlist/amg00966-anthem-tnawrestling-freelivesportsemea/playlist.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://amg00966-amg00966c1-freelivesports-emea-7712.playouts.now.amagi.tv/ts-eu-w1-n2/playlist/amg00966-anthem-tnawrestling-freelivesportsemea/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://amg01074-fueltv-fueltvau-samsungau-g09kq.amagi.tv/playlist/amg01074-fueltv-fueltvau-samsungau/playlist.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://amg01074-fueltv-fueltvau-samsungau-g09kq.amagi.tv/playlist/amg01074-fueltv-fueltvau-samsungau/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://amg01076-amg01076c16-samsung-gb-4793.playouts.now.amagi.tv/playlist/amg01076-lightning-kcvideogameseng-samsunggb/playlist.m3u8",
    "verified_count": 1,
    "score": 33.16,
    "verified_streams": [
      {
        "url": "https://amg01076-amg01076c16-samsung-gb-4793.playouts.now.amagi.tv/playlist/amg01076-lightning-kcvideogameseng-samsunggb/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://amg01076-lightningintern-actionhollywood-samsungnz-82rry.amagi.tv/playlist/amg01076-lightningintern-actionhollywood-samsungnz/playlist.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://amg01076-lightningintern-actionhollywood-samsungnz-82rry.amagi.tv/playlist/amg01076-lightningintern-actionhollywood-samsungnz/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://amg01076-lightningintern-actionhollywood-samsungnz-82rry.amagi.tv/ts-eu-w1-n2/playlist/amg01076-lightningintern-actionhollywood-samsungnz/cb513f007f707b8f9fcd2164d5d33bdd844c3bdd0b61cb3071aa448f1dc01e5295c0a89da803ff20549970d865137d201d27974cb92953bc873eb754377b09779c88c1239bc64f5cadd90d2a3ad02b4800bc570ad526543c8abf584cd46ae32d0146bb0d235334d8ee44ac7704c49d58827d7b96f9db636d2e530e9e0f59e1a53cf3c5c9659423a1939b2e2df63d7882dc1b8d8148abe3900ada16c554d92eafec81ab4ec44fb4bb5ed708f020011803709c927090c827d690fa3b7ff4f94f379d901d07d37e6c1cffdf70df3d04df87c5b57cef8420936934ba4fbb478d338b6ca533a68b658da2a1d64e4d38eb91153167e8ddf1dba0751fb468eebaa9c52b2aa6a0403107e87dc82e2e0f95ffe01d908c40c5e16dd6e2293e30d29e489ed2e3d1bff0be4b9a24d8cebbcd6e1500305270e137c7b664d53cc502c18c7405595e4fb99545cee48f0ed003aa7727e6b2eec3254643ae38cc591c5cd656a67636/60/1920x1080_4716800/index.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://amg01076-lightningintern-actionhollywood-samsungnz-82rry.amagi.tv/ts-eu-w1-n2/playlist/amg01076-lightningintern-actionhollywood-samsungnz/cb513f007f707b8f9fcd2164d5d33bdd844c3bdd0b61cb3071aa448f1dc01e5295c0a89da803ff20549970d865137d201d27974cb92953bc873eb754377b09779c88c1239bc64f5cadd90d2a3ad02b4800bc570ad526543c8abf584cd46ae32d0146bb0d235334d8ee44ac7704c49d58827d7b96f9db636d2e530e9e0f59e1a53cf3c5c9659423a1939b2e2df63d7882dc1b8d8148abe3900ada16c554d92eafec81ab4ec44fb4bb5ed708f020011803709c927090c827d690fa3b7ff4f94f379d901d07d37e6c1cffdf70df3d04df87c5b57cef8420936934ba4fbb478d338b6ca533a68b658da2a1d64e4d38eb91153167e8ddf1dba0751fb468eebaa9c52b2aa6a0403107e87dc82e2e0f95ffe01d908c40c5e16dd6e2293e30d29e489ed2e3d1bff0be4b9a24d8cebbcd6e1500305270e137c7b664d53cc502c18c7405595e4fb99545cee48f0ed003aa7727e6b2eec3254643ae38cc591c5cd656a67636/60/1920x1080_4716800/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://amg01076-lightningintern-actionhollywood-samsungnz-82rry.amagi.tv/ts-eu-w1-n2/playlist/amg01076-lightningintern-actionhollywood-samsungnz/cb513f007f707b8f9fcd2164d5d33bdd844c3bdd0b61cb3071aa448f1dc01e5295c0a89da803ff20549970d865137d201d27974cb92953bc873eb754377b09779c88c1239bc64f5cadd90d2a3ad02b4800bc570ad526543c8abf584cd73fb42e5412be0f235334d8ee44ac7704c49d03de2b2996a9df696c7452599a5d58e7a03cf3c5c9659423a1939b2e2df63d7882dc1b8d8148abe3900ada16c554d92eafec81ab4ec44fb4bb5ed708f020011803709c927090c827d690fa3b7ff4f94f379d901d07d37e6c1cffdf70df3d04df87c5b57cef8420936934ba4fbb478d338b6ca533a68b658da2a1d64e4d38eb91153167e8ddf1dba0751fb468eebaa9c52b2aa6a0403107e87dc82e2e0f95ffe01d908c40c5e16dd6e2293e30d29e489ed2e3d1bff0be4b9a24d8cebbcd6e1500305270e137c7b664d53cc502c18c7405595e4fb99545cee5880d60822e4171f96c75427391b14fa639b026037138d427cc24/130/640x360_1020800/index.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://amg01076-lightningintern-actionhollywood-samsungnz-82rry.amagi.tv/ts-eu-w1-n2/playlist/amg01076-lightningintern-actionhollywood-samsungnz/cb513f007f707b8f9fcd2164d5d33bdd844c3bdd0b61cb3071aa448f1dc01e5295c0a89da803ff20549970d865137d201d27974cb92953bc873eb754377b09779c88c1239bc64f5cadd90d2a3ad02b4800bc570ad526543c8abf584cd73fb42e5412be0f235334d8ee44ac7704c49d03de2b2996a9df696c7452599a5d58e7a03cf3c5c9659423a1939b2e2df63d7882dc1b8d8148abe3900ada16c554d92eafec81ab4ec44fb4bb5ed708f020011803709c927090c827d690fa3b7ff4f94f379d901d07d37e6c1cffdf70df3d04df87c5b57cef8420936934ba4fbb478d338b6ca533a68b658da2a1d64e4d38eb91153167e8ddf1dba0751fb468eebaa9c52b2aa6a0403107e87dc82e2e0f95ffe01d908c40c5e16dd6e2293e30d29e489ed2e3d1bff0be4b9a24d8cebbcd6e1500305270e137c7b664d53cc502c18c7405595e4fb99545cee5880d60822e4171f96c75427391b14fa639b026037138d427cc24/130/640x360_1020800/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://amg01131-tracetv-tracelatina-klowdtv-v10em.amagi.tv/playlist/amg01131-tracetv-tracelatina-klowdtv/playlist.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://amg01131-tracetv-tracelatina-klowdtv-v10em.amagi.tv/playlist/amg01131-tracetv-tracelatina-klowdtv/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://amg01269-amg01269c1-distrotv-us-5379.playouts.now.amagi.tv/playlist/amg01269-willowtvfast-willowplus-distrotvus/playlist.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://amg01269-amg01269c1-distrotv-us-5379.playouts.now.amagi.tv/playlist/amg01269-willowtvfast-willowplus-distrotvus/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://amg01314-cgtn-amg01314c2-rakuten-us-1319.playouts.now.amagi.tv/cgtn-fr-rakuten/playlist480p.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://amg01314-cgtn-amg01314c2-rakuten-us-1319.playouts.now.amagi.tv/cgtn-fr-rakuten/playlist480p.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://amg01329-otterainc-toongoggles-samsungau-ad-4c.amagi.tv/playlist/amg01329-otterainc-toongoggles-samsungau/playlist.m3u8",
    "verified_count": 1,
    "score": 32.39,
    "verified_streams": [
      {
        "url": "https://amg01329-otterainc-toongoggles-samsungau-ad-4c.amagi.tv/playlist/amg01329-otterainc-toongoggles-samsungau/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://amg01334-beinsportsllc-beinxtraesp-localnow-aekzc.amagi.tv/playlist.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://amg01334-beinsportsllc-beinxtraesp-localnow-aekzc.amagi.tv/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://amg01412-xiaomiasia-abpananda-xiaomi-lzyzw.amagi.tv/ts-ap-s1-n1/playlist/amg01412-xiaomiasia-abpananda-xiaomi/playlist.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://amg01412-xiaomiasia-abpananda-xiaomi-lzyzw.amagi.tv/ts-ap-s1-n1/playlist/amg01412-xiaomiasia-abpananda-xiaomi/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://amg01412-xiaomiasia-abpnews-xiaomi-szg3x.amagi.tv/ts-eu-w1-n2/playlist/amg01412-xiaomiasia-abpnews-xiaomi/playlist.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://amg01412-xiaomiasia-abpnews-xiaomi-szg3x.amagi.tv/ts-eu-w1-n2/playlist/amg01412-xiaomiasia-abpnews-xiaomi/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://amg01412-xiaomiasia-sagamusicharyanvi-xiaomi-0v34j.amagi.tv/playlist/amg01412-xiaomiasia-sagamusicharyanvi-xiaomi/playlist.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://amg01412-xiaomiasia-sagamusicharyanvi-xiaomi-0v34j.amagi.tv/playlist/amg01412-xiaomiasia-sagamusicharyanvi-xiaomi/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://amg01412-xiaomiasia-yrfmusic-xiaomi-1rmk2.amagi.tv/playlist/amg01412-xiaomiasia-yrfmusic-xiaomi/playlist.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://amg01412-xiaomiasia-yrfmusic-xiaomi-1rmk2.amagi.tv/playlist/amg01412-xiaomiasia-yrfmusic-xiaomi/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://amg01412-xiaomiasia-zeebusiness-xiaomi-ywrtm.amagi.tv/playlist/amg01412-xiaomiasia-zeebusiness-xiaomi/playlist.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://amg01412-xiaomiasia-zeebusiness-xiaomi-ywrtm.amagi.tv/playlist/amg01412-xiaomiasia-zeebusiness-xiaomi/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://amg01412-xiaomiasia-zeenews-xiaomi-nkeug.amagi.tv/ts-ap-s1-n1/playlist/amg01412-xiaomiasia-zeenews-xiaomi/playlist.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://amg01412-xiaomiasia-zeenews-xiaomi-nkeug.amagi.tv/ts-ap-s1-n1/playlist/amg01412-xiaomiasia-zeenews-xiaomi/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://amg01438-amg01438c29-vizio-us-10903.playouts.now.amagi.tv/playlist.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://amg01438-amg01438c29-vizio-us-10903.playouts.now.amagi.tv/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://amg01438-ewscrippscompan-courttv-tablo-nbcc7.amagi.tv/playlist/amg01438-ewscrippscompan-courttv-tablo/playlist.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://amg01438-ewscrippscompan-courttv-tablo-nbcc7.amagi.tv/playlist/amg01438-ewscrippscompan-courttv-tablo/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://amg01438-ewscrippscompan-courttv-tablo-nbcc7.amagi.tv/ts-us-e2-n2/playlist/amg01438-ewscrippscompan-courttv-tablo/playlist.m3u8?route_version=v2",
    "verified_count": 1,
    "score": 33.3,
    "verified_streams": [
      {
        "url": "https://amg01438-ewscrippscompan-courttv-tablo-nbcc7.amagi.tv/ts-us-e2-n2/playlist/amg01438-ewscrippscompan-courttv-tablo/playlist.m3u8?route_version=v2",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://amg01444-tennischannelth-tennischannelnl-samsungnl-x3dq1.amagi.tv/playlist/amg01444-tennischannelth-tennischannelnl-samsungnl/playlist.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://amg01444-tennischannelth-tennischannelnl-samsungnl-x3dq1.amagi.tv/playlist/amg01444-tennischannelth-tennischannelnl-samsungnl/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://amg01448-samsungin-news18bangla-samsungin-ad-qy.amagi.tv/ts-eu-w1-n2/playlist/amg01448-samsungin-news18bangla-samsungin/cb573e1e657b6c9098c93878d1f14682a07b3dcb0e6c886470af4a9765d9775884b7e1bfb415aa204cd717d80e0c69484d168b59822966928c01f1152b791473849bb46baac15056ef8d102b28b36a7d00a85f57893a56218ea7495ec779b0205246b05e6d507f88b85fae6b53c4d60b96772ddfaec0633b75090a9f555bb0a05af09daa676de0bd5a7c2e62a74a26f5bf27978d58eed4c438da12c223b236b5a8c2f5a2301f525c51836acc3b1b4c2a3db88d7c81c05eb7a0fa2b4cf4cebec47c278494b284240b87544b55f6f8dfb06bb5739cc34d090746de54e919d89dad4bd3c771e3511958857f083218a9c1496824a1aa8c85e80a12b361feaeecce497df3dd39775dc061d423646ddead8b5cbc9244cdf60f8cba7c0578d8c913a4cbe6caaf919d5a9020fdc2f6b3345601365755c80ef4da4ed33bd275ad8142730c0d77ac9c54d68f960b633501d5d62cb3797e95d28596c7745288073f5ffb6bcd541566af65392a054c26149cd4efba0bd56dbd853c3ddb50f381351eccd3/156/1920x1080_2790000/index.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://amg01448-samsungin-news18bangla-samsungin-ad-qy.amagi.tv/ts-eu-w1-n2/playlist/amg01448-samsungin-news18bangla-samsungin/cb573e1e657b6c9098c93878d1f14682a07b3dcb0e6c886470af4a9765d9775884b7e1bfb415aa204cd717d80e0c69484d168b59822966928c01f1152b791473849bb46baac15056ef8d102b28b36a7d00a85f57893a56218ea7495ec779b0205246b05e6d507f88b85fae6b53c4d60b96772ddfaec0633b75090a9f555bb0a05af09daa676de0bd5a7c2e62a74a26f5bf27978d58eed4c438da12c223b236b5a8c2f5a2301f525c51836acc3b1b4c2a3db88d7c81c05eb7a0fa2b4cf4cebec47c278494b284240b87544b55f6f8dfb06bb5739cc34d090746de54e919d89dad4bd3c771e3511958857f083218a9c1496824a1aa8c85e80a12b361feaeecce497df3dd39775dc061d423646ddead8b5cbc9244cdf60f8cba7c0578d8c913a4cbe6caaf919d5a9020fdc2f6b3345601365755c80ef4da4ed33bd275ad8142730c0d77ac9c54d68f960b633501d5d62cb3797e95d28596c7745288073f5ffb6bcd541566af65392a054c26149cd4efba0bd56dbd853c3ddb50f381351eccd3/156/1920x1080_2790000/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://amg01448-samsungin-tv9bangla-samsungin-9lgnh.amagi.tv/playlist/amg01448-samsungin-tv9bangla-samsungin/playlist.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://amg01448-samsungin-tv9bangla-samsungin-9lgnh.amagi.tv/playlist/amg01448-samsungin-tv9bangla-samsungin/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://asianet-prasarbharati.vgcdn.net/out/v1/bd05c931d9d94d288bbe455cc0f7e229/playlist.m3u8",
    "verified_count": 1,
    "score": 33.11,
    "verified_streams": [
      {
        "url": "https://asianet-prasarbharati.vgcdn.net/out/v1/bd05c931d9d94d288bbe455cc0f7e229/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/1200-00183.ts",
    "verified_count": 1,
    "score": 33.3,
    "verified_streams": [
      {
        "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/1200-00183.ts",
        "kind": "ts",
        "reason": "verified_mpeg_ts"
      }
    ]
  },
  {
    "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/1200-00185.ts",
    "verified_count": 1,
    "score": 33.3,
    "verified_streams": [
      {
        "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/1200-00185.ts",
        "kind": "ts",
        "reason": "verified_mpeg_ts"
      }
    ]
  },
  {
    "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/1200-00186.ts",
    "verified_count": 1,
    "score": 33.3,
    "verified_streams": [
      {
        "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/1200-00186.ts",
        "kind": "ts",
        "reason": "verified_mpeg_ts"
      }
    ]
  },
  {
    "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/512-00188.ts",
    "verified_count": 1,
    "score": 33.3,
    "verified_streams": [
      {
        "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/512-00188.ts",
        "kind": "ts",
        "reason": "verified_mpeg_ts"
      }
    ]
  },
  {
    "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/512-00190.ts",
    "verified_count": 1,
    "score": 33.3,
    "verified_streams": [
      {
        "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/512-00190.ts",
        "kind": "ts",
        "reason": "verified_mpeg_ts"
      }
    ]
  },
  {
    "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/512-00192.ts",
    "verified_count": 1,
    "score": 33.3,
    "verified_streams": [
      {
        "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/512-00192.ts",
        "kind": "ts",
        "reason": "verified_mpeg_ts"
      }
    ]
  },
  {
    "url": "https://banglajagotv.livebox.co.in/banglajagohls/24x7.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://banglajagotv.livebox.co.in/banglajagohls/24x7.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://cc-3cyxq80qusspd.akamaized.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-3cyxq80qusspd/playlist.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://cc-3cyxq80qusspd.akamaized.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-3cyxq80qusspd/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://cc-pisq3rszc5kpz.akamaized.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-pisq3rszc5kpz/OTM/OTM_BhaktiFlix-SCTE_SAMSUNG/playlist.m3u8",
    "verified_count": 1,
    "score": 32.87,
    "verified_streams": [
      {
        "url": "https://cc-pisq3rszc5kpz.akamaized.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-pisq3rszc5kpz/OTM/OTM_BhaktiFlix-SCTE_SAMSUNG/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://cc-szrmqvu8zkg16.akamaized.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-szrmqvu8zkg16/greengold/stream/grngld/playlist.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://cc-szrmqvu8zkg16.akamaized.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-szrmqvu8zkg16/greengold/stream/grngld/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://cc-wsuyg2uxeak04.akamaized.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-wsuyg2uxeak04/master.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://cc-wsuyg2uxeak04.akamaized.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-wsuyg2uxeak04/master.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://cdn-euronews.akamaized.net/live/eds/africanews-fr/25050/index.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://cdn-euronews.akamaized.net/live/eds/africanews-fr/25050/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://cdn-ue1-prod.tsv2.amagi.tv/linear/amg01415-waterbearnetwor-waterbear-samsungnl/playlist.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://amg01415-waterbearnetwor-waterbear-samsungnl-dkx60.amagi.tv/playlist/amg01415-waterbearnetwor-waterbear-samsungnl/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://cdn.pishow.tv/ott/live/14/master.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://cdn.pishow.tv/ott/live/14/master.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://cdn.pishow.tv/ott/live/227/master.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://cdn.pishow.tv/ott/live/227/master.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://cdn.pishow.tv/ott/live/234/master.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://cdn.pishow.tv/ott/live/234/master.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://cdn.pishow.tv/ott/live/969/master.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://cdn.pishow.tv/ott/live/969/master.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://cdn.pishow.tv/ott/live/993/master.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://cdn.pishow.tv/ott/live/993/master.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d1dclv062w81ra.cloudfront.net/playlist.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://d1dclv062w81ra.cloudfront.net/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d1y1fq5zo7b6pt.cloudfront.net/v1/master/071c0467fcd02420cdf0d8a1ca3524b96c27a151/hkmusic/HKTV/HKMusic/playlist.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://d1y1fq5zo7b6pt.cloudfront.net/v1/master/071c0467fcd02420cdf0d8a1ca3524b96c27a151/hkmusic/HKTV/HKMusic/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d2gvyg6lvauoko.cloudfront.net/230226/studiooneplus/playlist.m3u8?hdnts=st=1735898689~exp=1835898688~acl=*~hmac=f5fe24724fe05481e3841f9eb5ab8efdee0a3dd83645ae9dcf45703f525bab7b",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://d2gvyg6lvauoko.cloudfront.net/230226/studiooneplus/playlist.m3u8?hdnts=st=1735898689~exp=1835898688~acl=*~hmac=f5fe24724fe05481e3841f9eb5ab8efdee0a3dd83645ae9dcf45703f525bab7b",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d2lk5u59tns74c.cloudfront.net/out/v1/218f9e64bdce42369500e93cff50572f/index.m3u8",
    "verified_count": 1,
    "score": 33.26,
    "verified_streams": [
      {
        "url": "https://d2lk5u59tns74c.cloudfront.net/out/v1/218f9e64bdce42369500e93cff50572f/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d2lk5u59tns74c.cloudfront.net/out/v1/29c92e0bef954a6d9b0908d1be29c1f0/index.m3u8",
    "verified_count": 1,
    "score": 21.9,
    "verified_streams": [
      {
        "url": "https://d2lk5u59tns74c.cloudfront.net/out/v1/29c92e0bef954a6d9b0908d1be29c1f0/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d2lk5u59tns74c.cloudfront.net/out/v1/40f46fa036df45ee9d28b6eda42eb27c/index.m3u8",
    "verified_count": 1,
    "score": 30.59,
    "verified_streams": [
      {
        "url": "https://d2lk5u59tns74c.cloudfront.net/out/v1/40f46fa036df45ee9d28b6eda42eb27c/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d2lk5u59tns74c.cloudfront.net/out/v1/60ab07b02a2942498cdd81f045a625a1/index.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://d2lk5u59tns74c.cloudfront.net/out/v1/60ab07b02a2942498cdd81f045a625a1/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d2lk5u59tns74c.cloudfront.net/out/v1/6938ef4f35324389bf08c16b7e8cd1f7/index.m3u8",
    "verified_count": 1,
    "score": 33.18,
    "verified_streams": [
      {
        "url": "https://d2lk5u59tns74c.cloudfront.net/out/v1/6938ef4f35324389bf08c16b7e8cd1f7/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d2lk5u59tns74c.cloudfront.net/out/v1/75f3183e143240a29fbddd502a6a3f8d/index.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://d2lk5u59tns74c.cloudfront.net/out/v1/75f3183e143240a29fbddd502a6a3f8d/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d2lk5u59tns74c.cloudfront.net/out/v1/8b75afc6576f450e8f554b6c877681d2/index.m3u8",
    "verified_count": 1,
    "score": 30.59,
    "verified_streams": [
      {
        "url": "https://d2lk5u59tns74c.cloudfront.net/out/v1/8b75afc6576f450e8f554b6c877681d2/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d2lk5u59tns74c.cloudfront.net/out/v1/aed713462c734923aac946a547265288/index.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://d2lk5u59tns74c.cloudfront.net/out/v1/aed713462c734923aac946a547265288/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d2lk5u59tns74c.cloudfront.net/out/v1/f5846689505a485a8d4d4c424009c1b3/index.m3u8",
    "verified_count": 1,
    "score": 33.18,
    "verified_streams": [
      {
        "url": "https://d2lk5u59tns74c.cloudfront.net/out/v1/f5846689505a485a8d4d4c424009c1b3/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d2lk5u59tns74c.cloudfront.net/out/v1/ffc601b3dc8d41c5b09115702538d75a/index.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://d2lk5u59tns74c.cloudfront.net/out/v1/ffc601b3dc8d41c5b09115702538d75a/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d3c7vdfq3tyeyw.cloudfront.net/v1/master/071c0467fcd02420cdf0d8a1ca3524b96c27a151/rusk_media/v1/channel/ruskmedia/germane.m3u8",
    "verified_count": 1,
    "score": 33.11,
    "verified_streams": [
      {
        "url": "https://d3c7vdfq3tyeyw.cloudfront.net/v1/master/071c0467fcd02420cdf0d8a1ca3524b96c27a151/rusk_media/v1/channel/ruskmedia/germane.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d3f088nnrrvkwf.cloudfront.net/v1/amc_anime_x_hidive_1/samsungheadend_us/latest/main/hls/playlist.m3u8",
    "verified_count": 1,
    "score": 33.16,
    "verified_streams": [
      {
        "url": "https://d3f088nnrrvkwf.cloudfront.net/v1/amc_anime_x_hidive_1/samsungheadend_us/latest/main/hls/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/2774c390ad884e06a7b0257c8489e23d/index.m3u8",
    "verified_count": 1,
    "score": 32.39,
    "verified_streams": [
      {
        "url": "https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/2774c390ad884e06a7b0257c8489e23d/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/4f81bc8d13dd49b484da35988abb8729/index.m3u8",
    "verified_count": 1,
    "score": 30.59,
    "verified_streams": [
      {
        "url": "https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/4f81bc8d13dd49b484da35988abb8729/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/4f8d92312b9a4783bbd706cf7ed86085/index.m3u8",
    "verified_count": 1,
    "score": 32.87,
    "verified_streams": [
      {
        "url": "https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/4f8d92312b9a4783bbd706cf7ed86085/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/52b998e9510d41c29ad2ceca8ea3d849/index.m3u8",
    "verified_count": 1,
    "score": 33.26,
    "verified_streams": [
      {
        "url": "https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/52b998e9510d41c29ad2ceca8ea3d849/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/a3e6a5fec4354ec4ae0ca5ed539ff641/index.m3u8",
    "verified_count": 1,
    "score": 33.11,
    "verified_streams": [
      {
        "url": "https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/a3e6a5fec4354ec4ae0ca5ed539ff641/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/b17adfe543354fdd8d189b110617cddd/index.m3u8",
    "verified_count": 1,
    "score": 17.0,
    "verified_streams": [
      {
        "url": "https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/b17adfe543354fdd8d189b110617cddd/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://da86m1sqpm3o0.cloudfront.net/28072023/smil:starasianet.smil/chunklist_b1928000.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://da86m1sqpm3o0.cloudfront.net/28072023/smil:starasianet.smil/chunklist_b1928000.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://da86m1sqpm3o0.cloudfront.net/28072023/smil:starjalsha.smil/chunklist_b1928000.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://da86m1sqpm3o0.cloudfront.net/28072023/smil:starjalsha.smil/chunklist_b1928000.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://dash2.antik.sk/live/1plus1_marathon/playlist.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://dash2.antik.sk/live/1plus1_marathon/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://dbcanada.sonarbanglatv.com/azantv/atv/index.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://dbcanada.sonarbanglatv.com/azantv/atv/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://dcn72a38509t.cloudfront.net/v1/master/071c0467fcd02420cdf0d8a1ca3524b96c27a151/hkpravachan/HKTV/HKPravachan/playlist.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://dcn72a38509t.cloudfront.net/v1/master/071c0467fcd02420cdf0d8a1ca3524b96c27a151/hkpravachan/HKTV/HKPravachan/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://de3osy3rc63bo.cloudfront.net/v1/master/071c0467fcd02420cdf0d8a1ca3524b96c27a151/hktv/HKTV/HKWebApp/playlist.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://de3osy3rc63bo.cloudfront.net/v1/master/071c0467fcd02420cdf0d8a1ca3524b96c27a151/hktv/HKTV/HKWebApp/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://deshitv.deshitv24.net/live/myStream/playlist.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://deshitv.deshitv24.net/live/myStream/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://edge15.vedge.infomaniak.com/livecast/tvm3/playlist.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://edge15.vedge.infomaniak.com/livecast/tvm3/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://fta.ektv.in/live/15/master.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://fta.ektv.in/live/15/master.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://fta.ektv.in/live/469/master.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://fta.ektv.in/live/469/master.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://fta.ektv.in/live/577/master.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://fta.ektv.in/live/577/master.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://fta.ektv.in/live/584/master.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://fta.ektv.in/live/584/master.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://fta.ektv.in/live/592/master.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://fta.ektv.in/live/592/master.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://fta.ektv.in/live/700/master.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://fta.ektv.in/live/700/master.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://iptv-org.github.io/iptv/categories/kids.m3u",
    "verified_count": 5,
    "score": 99.66,
    "verified_streams": [
      {
        "url": "https://3abn.bozztv.com/3abn2/Kids_live/smil:Kids_live.smil/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      },
      {
        "url": "https://stream.4fun.tv:8889/hls/4fk.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      },
      {
        "url": "https://origin.dpsgo.com/ssai/event/LhHrVtyeQkKZ-Ye_xEU75g/master.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      },
      {
        "url": "https://jmp2.uk/plu-6452c814939a590008567a3b.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      },
      {
        "url": "https://jmp2.uk/plu-6452c77ed3fdde00080eb3a8.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://iptv-org.github.io/iptv/categories/movies.m3u",
    "verified_count": 6,
    "score": 99.99,
    "verified_streams": [
      {
        "url": "https://jmp2.uk/plu-62ba60f059624e000781c436.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      },
      {
        "url": "https://d1j2u714xk898n.cloudfront.net/scheduler/scheduleMaster/145.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      },
      {
        "url": "https://30a-tv.com/feeds/pzaz/30atvmovies.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      },
      {
        "url": "https://jmp2.uk/plu-68487fb3f212bedacf5a53e3.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      },
      {
        "url": "https://jmp2.uk/plu-5f4d878d3d19b30007d2e782.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      },
      {
        "url": "https://jmp2.uk/plu-5ca525b650be2571e3943c63.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://iptv-org.github.io/iptv/categories/sports.m3u",
    "verified_count": 6,
    "score": 99.99,
    "verified_streams": [
      {
        "url": "https://r.il.cdn-redge.media/livehls/oil/freetv/live/sport_5_gold/live.livx/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      },
      {
        "url": "https://r.il.cdn-redge.media/livehls/oil/freetv/live/sport_5_live/live.livx/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      },
      {
        "url": "https://r.il.cdn-redge.media/livehls/oil/freetv/live/sport_5_max/live.livx/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      },
      {
        "url": "https://r.il.cdn-redge.media/livehls/oil/freetv/live/sport_5_plus/live.livx/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      },
      {
        "url": "https://r.il.cdn-redge.media/livehls/oil/freetv/live/sport_5_4k_avc/live.livx/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      },
      {
        "url": "https://r.il.cdn-redge.media/livehls/oil/freetv/live/sport_5/live.livx/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://iptv-org.github.io/iptv/countries/bd.m3u",
    "verified_count": 3,
    "score": 95.99,
    "verified_streams": [
      {
        "url": "https://app.ncare.live/c3VydmVyX8RpbEU9Mi8xNy8yMDE0GIDU6RgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcGVMZEJCTEFWeVN3PTOmdFsaWRtaW51aiPhnPTI2/anandatv.stream/live-orgin/anandatv.stream/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      },
      {
        "url": "https://dbcanada.sonarbanglatv.com/azantv/atv/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      },
      {
        "url": "https://boishakhi.sonarbanglatv.com/boishakhi/boishakhitv/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://iptv-org.github.io/iptv/countries/in.m3u",
    "verified_count": 5,
    "score": 99.99,
    "verified_streams": [
      {
        "url": "https://cdn.pishow.tv/ott/live/1007/master.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      },
      {
        "url": "https://mumbai-edge.smartplaytv.in/6TVTelugu/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      },
      {
        "url": "https://cdn.pishow.tv/ott/live/1257/master.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      },
      {
        "url": "https://7xshreeshyam.akamaized.net/7XPunjabi/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      },
      {
        "url": "https://wiselp.wiseplayout.com/9X_Jalwa/master.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://iptv-org.github.io/iptv/index.m3u",
    "verified_count": 5,
    "score": 99.99,
    "verified_streams": [
      {
        "url": "https://jmp2.uk/plu-62ba60f059624e000781c436.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      },
      {
        "url": "https://dash2.antik.sk/live/test_one_plus_one_int_tizen/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      },
      {
        "url": "https://dash2.antik.sk/live/1plus1_marathon/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      },
      {
        "url": "https://d3472rjicrodic.cloudfront.net/nlpo/clr-nlpo/709d5260/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      },
      {
        "url": "https://cdn.freevisiontv.co.za/sttv/smil:1kzn.stream.smil/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://iptv-org.github.io/iptv/languages/ben.m3u",
    "verified_count": 6,
    "score": 99.99,
    "verified_streams": [
      {
        "url": "https://cdn.pishow.tv/ott/live/969/master.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      },
      {
        "url": "https://d2l4ar6y3mrs4k.cloudfront.net/live-streaming/ananda-livetv/master.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      },
      {
        "url": "https://live.legitpro.co.in/cnnnews/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      },
      {
        "url": "https://server.playontv.in/ekhonkolkata/ekhonkolkata/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      },
      {
        "url": "https://account19.livebox.co.in/Anandabarta2hls/live.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      },
      {
        "url": "https://app.ncare.live/c3VydmVyX8RpbEU9Mi8xNy8yMDE0GIDU6RgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcGVMZEJCTEFWeVN3PTOmdFsaWRtaW51aiPhnPTI2/anandatv.stream/live-orgin/anandatv.stream/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://janya-digimix.akamaized.net/vglive-sk-351398/spanish/ngrp:angelspanish_all/playlist.m3u8",
    "verified_count": 1,
    "score": 33.27,
    "verified_streams": [
      {
        "url": "https://janya-digimix.akamaized.net/vglive-sk-351398/spanish/ngrp:angelspanish_all/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://jmp2.uk/plu-5dbfedccc563080009b60f4a.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/5dbfedccc563080009b60f4a/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6ImZhMGM2ZTMxLTUwYTItNGFlZS1iOGJkLThiZjYxNjM3NWU0OSIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiJjODY5ODg5Ni0wMjNiLTExZjItYTZjYi04ZWZkYjY4MTk2MzAiLCJjbGllbnRJUCI6Ijg0LjE3LjUwLjE3MyIsImNpdHkiOiJMb25kb24iLCJwb3N0YWxDb2RlIjoiZWMybiAzYXIiLCJjb3VudHJ5IjoiR0IiLCJkbWEiOjAsImFjdGl2ZVJlZ2lvbiI6IkdCIiwiZGV2aWNlTGF0Ijo1MS41MDk5OTgzMjE1MzMyLCJkZXZpY2VMb24iOi0wLjA3OTk5OTk5ODIxMTg2MDY2LCJwcmVmZXJyZWRMYW5ndWFnZSI6ImVuIiwiZGV2aWNlVHlwZSI6IndlYiIsImRldmljZVZlcnNpb24iOiIxMjIuMC4wIiwiZGV2aWNlTWFrZSI6ImNocm9tZSIsImRldmljZU1vZGVsIjoid2ViIiwiYXBwTmFtZSI6IndlYiIsImFwcFZlcnNpb24iOiI5LjIwLjAtODkyNTgyOTAyNjQ4Mzg1MTVlMjY0ZjViMDUxYjdjMTYwMmE1ODQ4MiIsImNsaWVudElEIjoiNjVkODU3NzItYmNjMy00Y2I2LWJlZGItNjEyNTdiYjVmY2U1IiwiY21BdWRpZW5jZUlEIjoiIiwiaXNDbGllbnRETlQiOmZhbHNlLCJ1c2VySUQiOiIiLCJsb2dMZXZlbCI6IkRFRkFVTFQiLCJ0aW1lWm9uZSI6IkV1cm9wZS9Mb25kb24iLCJzZXJ2ZXJTaWRlQWRzIjpmYWxzZSwiZTJlQmVhY29ucyI6ZmFsc2UsImZlYXR1cmVzIjp7Im11bHRpUG9kQWRzIjp7ImNvaG9ydCI6IiIsImVuYWJsZWQiOnRydWV9LCJzdGl0Y2hlckFkU2Vzc2lvbkV2ZW50Ijp7ImVuYWJsZWQiOnRydWV9LCJzdGl0Y2hlckRhc2hOZyI6eyJqaXRQYWNrIjoicmVwYWNrSml0LGRlY3J5cHQifSwic3RpdGNoZXJIbHNOZyI6eyJkZW11eGVkQXVkaW8iOiJqaXQifSwic3RpdGNoZXJIbHNOZ1ZsbCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJIbHNOZ1ZvZCI6eyJlbmFibGVkIjp0cnVlfX0sImZtc1BhcmFtcyI6eyJmd1ZjSUQyIjoiNjVkODU3NzItYmNjMy00Y2I2LWJlZGItNjEyNTdiYjVmY2U1IiwiZndWY0lEMkNvcHBhIjoiNjVkODU3NzItYmNjMy00Y2I2LWJlZGItNjEyNTdiYjVmY2U1IiwiY3VzdG9tUGFyYW1zIjp7ImZtc19saXZlcmFtcF9pZGwiOiIiLCJmbXNfZW1haWxoYXNoIjoiIiwiZm1zX3N1YnNjcmliZXJpZCI6IiIsImZtc19pZmEiOiIiLCJmbXNfaWRmdiI6IiIsImZtc191c2VyaWQiOiI2NWQ4NTc3Mi1iY2MzLTRjYjYtYmVkYi02MTI1N2JiNWZjZTUiLCJmbXNfdmNpZDJ0eXBlIjoidXNlcmlkIiwiZm1zX3JhbXBfaWQiOiIiLCJmbXNfaGhfcmFtcF9pZCI6IiIsImZtc19iaWRpZHR5cGUiOiIiLCJfZndfM1BfVUlEIjoiIiwiZm1zX3J1bGVpZCI6IjEwMDIzLDEwMDAwLDEwMDA5LDEwMDE0LDEwMDE1LDEwMDIyLDEwMDI1LDEwMDEzLDEwMDE2LDEwMDIwLDEwMDIxIn19LCJzZXNzaW9uU3RhcnRUaW1lIjoxNzk4NDA2NjE5MDU5LCJpc3MiOiJib290LnBsdXRvLnR2Iiwic3ViIjoicHJpOnYxOnBsdXRvOmRldmljZXM6R0I6TmpWa09EVTNOekl0WW1Oak15MDBZMkkyTFdKbFpHSXROakV5TlRkaVlqVm1ZMlUxIiwiYXVkIjoiKi5wbHV0by50diIsImV4cCI6MTc5ODQ5MzAxOSwiaWF0IjoxNzk4NDA2NjE5LCJqdGkiOiI0NGYzZjg0ZS03NTU5LTQxMDAtOWQ3YS1kYjkwOTljYTZlNmEifQ.WIM0HJMVZO2cVh9iYb9mpgjlx6j_4LknV41NkYcDv5w&includeExtendedEvents=true",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://jmp2.uk/plu-60dafb9a0df1ba000758d37b.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/60dafb9a0df1ba000758d37b/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6ImZhMGM2ZTMxLTUwYTItNGFlZS1iOGJkLThiZjYxNjM3NWU0OSIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiI5MWFjYjc5OC0wMjU1LTExZjItOTU1Mi00NjMyMTQzNzcwNjYiLCJjbGllbnRJUCI6Ijg4LjI2LjI0MS4yNDgiLCJjaXR5IjoiRWl2aXNzYSIsInBvc3RhbENvZGUiOiIwNzgwMCIsImNvdW50cnkiOiJFUyIsImRtYSI6MCwiYWN0aXZlUmVnaW9uIjoiRVMiLCJkZXZpY2VMYXQiOjM4LjkwOTk5OTg0NzQxMjExLCJkZXZpY2VMb24iOjEuNDE5OTk5OTU3MDg0NjU1OCwicHJlZmVycmVkTGFuZ3VhZ2UiOiJlbiIsImRldmljZVR5cGUiOiJ3ZWIiLCJkZXZpY2VWZXJzaW9uIjoiMTIyLjAuMCIsImRldmljZU1ha2UiOiJjaHJvbWUiLCJkZXZpY2VNb2RlbCI6IndlYiIsImFwcE5hbWUiOiJ3ZWIiLCJhcHBWZXJzaW9uIjoiOS4yMC4wLTg5MjU4MjkwMjY0ODM4NTE1ZTI2NGY1YjA1MWI3YzE2MDJhNTg0ODIiLCJjbGllbnRJRCI6ImViZjg4YWUzLTFjZTUtNGM0Yy04ZDkyLTk5NDM3OTU2NmExOCIsImNtQXVkaWVuY2VJRCI6IiIsImlzQ2xpZW50RE5UIjpmYWxzZSwidXNlcklEIjoiIiwibG9nTGV2ZWwiOiJERUZBVUxUIiwidGltZVpvbmUiOiJFdXJvcGUvTWFkcmlkIiwic2VydmVyU2lkZUFkcyI6ZmFsc2UsImUyZUJlYWNvbnMiOmZhbHNlLCJmZWF0dXJlcyI6eyJtdWx0aVBvZEFkcyI6eyJjb2hvcnQiOiIiLCJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJBZFNlc3Npb25FdmVudCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJEYXNoTmciOnsiaml0UGFjayI6InJlcGFja0ppdCxkZWNyeXB0In0sInN0aXRjaGVySGxzTmciOnsiZGVtdXhlZEF1ZGlvIjoiaml0In0sInN0aXRjaGVySGxzTmdWbGwiOnsiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVySGxzTmdWb2QiOnsiZW5hYmxlZCI6dHJ1ZX19LCJmbXNQYXJhbXMiOnsiZndWY0lEMiI6ImViZjg4YWUzLTFjZTUtNGM0Yy04ZDkyLTk5NDM3OTU2NmExOCIsImZ3VmNJRDJDb3BwYSI6ImViZjg4YWUzLTFjZTUtNGM0Yy04ZDkyLTk5NDM3OTU2NmExOCIsImN1c3RvbVBhcmFtcyI6eyJmbXNfbGl2ZXJhbXBfaWRsIjoiIiwiZm1zX2VtYWlsaGFzaCI6IiIsImZtc19zdWJzY3JpYmVyaWQiOiIiLCJmbXNfaWZhIjoiIiwiZm1zX2lkZnYiOiIiLCJmbXNfdXNlcmlkIjoiZWJmODhhZTMtMWNlNS00YzRjLThkOTItOTk0Mzc5NTY2YTE4IiwiZm1zX3ZjaWQydHlwZSI6InVzZXJpZCIsImZtc19yYW1wX2lkIjoiIiwiZm1zX2hoX3JhbXBfaWQiOiIiLCJmbXNfYmlkaWR0eXBlIjoiIiwiX2Z3XzNQX1VJRCI6IiIsImZtc19ydWxlaWQiOiIxMDAxNiwxMDAyMSwxMDAyNSwxMDAwMCwxMDAxMywxMDAxNCwxMDAxNSwxMDAyMCwxMDAyMiwxMDAyMywxMDAwOSJ9fSwic2Vzc2lvblN0YXJ0VGltZSI6MTc5ODQxNzY5NDEzOSwiaXNzIjoiYm9vdC5wbHV0by50diIsInN1YiI6InByaTp2MTpwbHV0bzpkZXZpY2VzOkVTOlpXSm1PRGhoWlRNdE1XTmxOUzAwWXpSakxUaGtPVEl0T1RrME16YzVOVFkyWVRFNCIsImF1ZCI6IioucGx1dG8udHYiLCJleHAiOjE3OTg1MDQwOTQsImlhdCI6MTc5ODQxNzY5NCwianRpIjoiOTg0YTRlNjItMmJlYS00MTJjLTk2YmEtMjUyODQzNDkyMTRhIn0.bqNQj8hBgW3c9jYX0l40rSaH_WzywrLpWMdut9B74A4&includeExtendedEvents=true",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://jmp2.uk/plu-642abea1283aa4000805bb5b.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/642abea1283aa4000805bb5b/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6ImZhMGM2ZTMxLTUwYTItNGFlZS1iOGJkLThiZjYxNjM3NWU0OSIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiJiZGJkNTQ2Yi0wMjU1LTExZjItYTFhYi0zMmM2NjI3ZDU1ZTYiLCJjbGllbnRJUCI6IjIxNy45NC4xODQuNjYiLCJjaXR5IjoiRHJhZ2UiLCJwb3N0YWxDb2RlIjoiMjE0MjMiLCJjb3VudHJ5IjoiREUiLCJkbWEiOjAsImFjdGl2ZVJlZ2lvbiI6IkRFIiwiZGV2aWNlTGF0Ijo1My4zNjAwMDA2MTAzNTE1NiwiZGV2aWNlTG9uIjoxMC4yMjAwMDAyNjcwMjg4MDksInByZWZlcnJlZExhbmd1YWdlIjoiZW4iLCJkZXZpY2VUeXBlIjoid2ViIiwiZGV2aWNlVmVyc2lvbiI6IjEyMi4wLjAiLCJkZXZpY2VNYWtlIjoiY2hyb21lIiwiZGV2aWNlTW9kZWwiOiJ3ZWIiLCJhcHBOYW1lIjoid2ViIiwiYXBwVmVyc2lvbiI6IjkuMjAuMC04OTI1ODI5MDI2NDgzODUxNWUyNjRmNWIwNTFiN2MxNjAyYTU4NDgyIiwiY2xpZW50SUQiOiI0ZDNhMjc5MS0wMjUwLTQxYjUtOGU0NS1mZjhlODFjNjRhMzkiLCJjbUF1ZGllbmNlSUQiOiIiLCJpc0NsaWVudEROVCI6ZmFsc2UsInVzZXJJRCI6IiIsImxvZ0xldmVsIjoiREVGQVVMVCIsInRpbWVab25lIjoiRXVyb3BlL0JlcmxpbiIsInNlcnZlclNpZGVBZHMiOmZhbHNlLCJlMmVCZWFjb25zIjpmYWxzZSwiZmVhdHVyZXMiOnsibXVsdGlQb2RBZHMiOnsiY29ob3J0IjoiIiwiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVyQWRTZXNzaW9uRXZlbnQiOnsiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVyRGFzaE5nIjp7ImppdFBhY2siOiJyZXBhY2tKaXQsZGVjcnlwdCJ9LCJzdGl0Y2hlckhsc05nIjp7ImRlbXV4ZWRBdWRpbyI6ImppdCJ9LCJzdGl0Y2hlckhsc05nVmxsIjp7ImVuYWJsZWQiOnRydWV9LCJzdGl0Y2hlckhsc05nVm9kIjp7ImVuYWJsZWQiOnRydWV9fSwiZm1zUGFyYW1zIjp7ImZ3VmNJRDIiOiI0ZDNhMjc5MS0wMjUwLTQxYjUtOGU0NS1mZjhlODFjNjRhMzkiLCJmd1ZjSUQyQ29wcGEiOiI0ZDNhMjc5MS0wMjUwLTQxYjUtOGU0NS1mZjhlODFjNjRhMzkiLCJjdXN0b21QYXJhbXMiOnsiZm1zX2xpdmVyYW1wX2lkbCI6IiIsImZtc19lbWFpbGhhc2giOiIiLCJmbXNfc3Vic2NyaWJlcmlkIjoiIiwiZm1zX2lmYSI6IiIsImZtc19pZGZ2IjoiIiwiZm1zX3VzZXJpZCI6IjRkM2EyNzkxLTAyNTAtNDFiNS04ZTQ1LWZmOGU4MWM2NGEzOSIsImZtc192Y2lkMnR5cGUiOiJ1c2VyaWQiLCJmbXNfcmFtcF9pZCI6IiIsImZtc19oaF9yYW1wX2lkIjoiIiwiZm1zX2JpZGlkdHlwZSI6IiIsIl9md18zUF9VSUQiOiIiLCJmbXNfcnVsZWlkIjoiMTAwMDAsMTAwMDksMTAwMTYsMTAwMjIsMTAwMjMsMTAwMTMsMTAwMTQsMTAwMTUsMTAwMjAsMTAwMjEsMTAwMjUifX0sInNlc3Npb25TdGFydFRpbWUiOjE3OTg0MTc3NjgwNjgsImlzcyI6ImJvb3QucGx1dG8udHYiLCJzdWIiOiJwcmk6djE6cGx1dG86ZGV2aWNlczpERTpOR1F6WVRJM09URXRNREkxTUMwME1XSTFMVGhsTkRVdFptWTRaVGd4WXpZMFlUTTUiLCJhdWQiOiIqLnBsdXRvLnR2IiwiZXhwIjoxNzk4NTA0MTY4LCJpYXQiOjE3OTg0MTc3NjgsImp0aSI6IjZlNDBlMmEyLTUxZTctNGJhOS1iNWYzLWM4MTI5ZjNlYzMwNyJ9.AYxeuE9Hj2Z9VGacfYreO3P38vV4CoC41KpiJ1ciDo0&includeExtendedEvents=true",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://jmp2.uk/plu-6514346fa76507000887d441.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/6514346fa76507000887d441/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6ImZhMGM2ZTMxLTUwYTItNGFlZS1iOGJkLThiZjYxNjM3NWU0OSIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiI2YjA4NjE1YS0wMjg3LTExZjItYjEzYi1iNjQ2YjMzNDEyMGIiLCJjbGllbnRJUCI6Ijg0LjE3LjUwLjE3MyIsImNpdHkiOiJMb25kb24iLCJwb3N0YWxDb2RlIjoiZWMybiAzYXIiLCJjb3VudHJ5IjoiR0IiLCJkbWEiOjAsImFjdGl2ZVJlZ2lvbiI6IkdCIiwiZGV2aWNlTGF0Ijo1MS41MDk5OTgzMjE1MzMyLCJkZXZpY2VMb24iOi0wLjA3OTk5OTk5ODIxMTg2MDY2LCJwcmVmZXJyZWRMYW5ndWFnZSI6ImVuIiwiZGV2aWNlVHlwZSI6IndlYiIsImRldmljZVZlcnNpb24iOiIxMjIuMC4wIiwiZGV2aWNlTWFrZSI6ImNocm9tZSIsImRldmljZU1vZGVsIjoid2ViIiwiYXBwTmFtZSI6IndlYiIsImFwcFZlcnNpb24iOiI5LjIwLjAtODkyNTgyOTAyNjQ4Mzg1MTVlMjY0ZjViMDUxYjdjMTYwMmE1ODQ4MiIsImNsaWVudElEIjoiNjk1Y2Q5ZTUtN2YwNy00ZDUzLTk3N2YtN2U2YTg0OGYwYWIwIiwiY21BdWRpZW5jZUlEIjoiIiwiaXNDbGllbnRETlQiOmZhbHNlLCJ1c2VySUQiOiIiLCJsb2dMZXZlbCI6IkRFRkFVTFQiLCJ0aW1lWm9uZSI6IkV1cm9wZS9Mb25kb24iLCJzZXJ2ZXJTaWRlQWRzIjpmYWxzZSwiZTJlQmVhY29ucyI6ZmFsc2UsImZlYXR1cmVzIjp7Im11bHRpUG9kQWRzIjp7ImNvaG9ydCI6IiIsImVuYWJsZWQiOnRydWV9LCJzdGl0Y2hlckRhc2hOZyI6eyJqaXRQYWNrIjoicmVwYWNrSml0LGRlY3J5cHQifSwic3RpdGNoZXJIbHNOZyI6eyJkZW11eGVkQXVkaW8iOiJqaXQifSwic3RpdGNoZXJIbHNOZ1ZsbCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJIbHNOZ1ZvZCI6eyJlbmFibGVkIjp0cnVlfX0sImZtc1BhcmFtcyI6eyJmd1ZjSUQyIjoiNjk1Y2Q5ZTUtN2YwNy00ZDUzLTk3N2YtN2U2YTg0OGYwYWIwIiwiZndWY0lEMkNvcHBhIjoiNjk1Y2Q5ZTUtN2YwNy00ZDUzLTk3N2YtN2U2YTg0OGYwYWIwIiwiY3VzdG9tUGFyYW1zIjp7ImZtc19saXZlcmFtcF9pZGwiOiIiLCJmbXNfZW1haWxoYXNoIjoiIiwiZm1zX3N1YnNjcmliZXJpZCI6IiIsImZtc19pZmEiOiIiLCJmbXNfaWRmdiI6IiIsImZtc191c2VyaWQiOiI2OTVjZDllNS03ZjA3LTRkNTMtOTc3Zi03ZTZhODQ4ZjBhYjAiLCJmbXNfdmNpZDJ0eXBlIjoidXNlcmlkIiwiZm1zX3JhbXBfaWQiOiIiLCJmbXNfaGhfcmFtcF9pZCI6IiIsImZtc19iaWRpZHR5cGUiOiIiLCJfZndfM1BfVUlEIjoiIiwiZm1zX3J1bGVpZCI6IjEwMDAwLDEwMDA5LDEwMDEzLDEwMDE2LDEwMDE1LDEwMDIxLDEwMDE0LDEwMDIwLDEwMDIyLDEwMDIzLDEwMDI1In19LCJzZXNzaW9uU3RhcnRUaW1lIjoxNzk4NDM5MTA0MTQ1LCJpc3MiOiJib290LnBsdXRvLnR2Iiwic3ViIjoicHJpOnYxOnBsdXRvOmRldmljZXM6R0I6TmprMVkyUTVaVFV0TjJZd055MDBaRFV6TFRrM04yWXROMlUyWVRnME9HWXdZV0l3IiwiYXVkIjoiKi5wbHV0by50diIsImV4cCI6MTc5ODUyNTUwNCwiaWF0IjoxNzk4NDM5MTA0LCJqdGkiOiI5N2M4ZTc3Ny1iYWQ0LTQ0YTUtODRhMi1hNDlmY2I0NmE2MmEifQ.VkvN4CiLqVjRIdkm9oGpDfCjUIeRqP9V7phBcc0Qd4w&includeExtendedEvents=true",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://jmp2.uk/plu-654a4ab92c1d330008657ae5.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/654a4ab92c1d330008657ae5/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6ImZhMGM2ZTMxLTUwYTItNGFlZS1iOGJkLThiZjYxNjM3NWU0OSIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiJmNmI1NTg2Yi0wMjZlLTExZjItYjEzYi1iNjQ2YjMzNDEyMGIiLCJjbGllbnRJUCI6IjE5Mi4zNi4yNy43IiwiY2l0eSI6IkNvcGVuaGFnZW4iLCJwb3N0YWxDb2RlIjoiMTA1MCIsImNvdW50cnkiOiJESyIsImRtYSI6MCwiYWN0aXZlUmVnaW9uIjoiREsiLCJkZXZpY2VMYXQiOjU1LjY4MDAwMDMwNTE3NTc4LCJkZXZpY2VMb24iOjEyLjU5MDAwMDE1MjU4Nzg5LCJwcmVmZXJyZWRMYW5ndWFnZSI6ImVuIiwiZGV2aWNlVHlwZSI6IndlYiIsImRldmljZVZlcnNpb24iOiIxMjIuMC4wIiwiZGV2aWNlTWFrZSI6ImNocm9tZSIsImRldmljZU1vZGVsIjoid2ViIiwiYXBwTmFtZSI6IndlYiIsImFwcFZlcnNpb24iOiI5LjIwLjAtODkyNTgyOTAyNjQ4Mzg1MTVlMjY0ZjViMDUxYjdjMTYwMmE1ODQ4MiIsImNsaWVudElEIjoiNGVkNjEzNWEtZGU3NS00YmU3LTk5ZTctMTNiOWVmMTlkMTQ5IiwiY21BdWRpZW5jZUlEIjoiIiwiaXNDbGllbnRETlQiOmZhbHNlLCJ1c2VySUQiOiIiLCJsb2dMZXZlbCI6IkRFRkFVTFQiLCJ0aW1lWm9uZSI6IkV1cm9wZS9Db3BlbmhhZ2VuIiwic2VydmVyU2lkZUFkcyI6ZmFsc2UsImUyZUJlYWNvbnMiOmZhbHNlLCJmZWF0dXJlcyI6eyJtdWx0aVBvZEFkcyI6eyJjb2hvcnQiOiIiLCJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJBZFNlc3Npb25FdmVudCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJEYXNoTmciOnsiaml0UGFjayI6InJlcGFja0ppdCxkZWNyeXB0In0sInN0aXRjaGVySGxzTmciOnsiZGVtdXhlZEF1ZGlvIjoiaml0In0sInN0aXRjaGVySGxzTmdWbGwiOnsiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVySGxzTmdWb2QiOnsiZW5hYmxlZCI6dHJ1ZX19LCJmbXNQYXJhbXMiOnsiZndWY0lEMiI6IjRlZDYxMzVhLWRlNzUtNGJlNy05OWU3LTEzYjllZjE5ZDE0OSIsImZ3VmNJRDJDb3BwYSI6IjRlZDYxMzVhLWRlNzUtNGJlNy05OWU3LTEzYjllZjE5ZDE0OSIsImN1c3RvbVBhcmFtcyI6eyJmbXNfbGl2ZXJhbXBfaWRsIjoiIiwiZm1zX2VtYWlsaGFzaCI6IiIsImZtc19zdWJzY3JpYmVyaWQiOiIiLCJmbXNfaWZhIjoiIiwiZm1zX2lkZnYiOiIiLCJmbXNfdXNlcmlkIjoiNGVkNjEzNWEtZGU3NS00YmU3LTk5ZTctMTNiOWVmMTlkMTQ5IiwiZm1zX3ZjaWQydHlwZSI6InVzZXJpZCIsImZtc19yYW1wX2lkIjoiIiwiZm1zX2hoX3JhbXBfaWQiOiIiLCJmbXNfYmlkaWR0eXBlIjoiIiwiX2Z3XzNQX1VJRCI6IiIsImZtc19ydWxlaWQiOiIxMDAwOSwxMDAxMywxMDAxNCwxMDAxNiwxMDAyMCwxMDAyMiwxMDAyMywxMDAwMCwxMDAxNSwxMDAyMSwxMDAyNSJ9fSwic2Vzc2lvblN0YXJ0VGltZSI6MTc5ODQyODYwMTA2NCwiaXNzIjoiYm9vdC5wbHV0by50diIsInN1YiI6InByaTp2MTpwbHV0bzpkZXZpY2VzOkRLOk5HVmtOakV6TldFdFpHVTNOUzAwWW1VM0xUazVaVGN0TVROaU9XVm1NVGxrTVRRNSIsImF1ZCI6IioucGx1dG8udHYiLCJleHAiOjE3OTg1MTUwMDEsImlhdCI6MTc5ODQyODYwMSwianRpIjoiN2NjMTU2MTktYWE1ZC00ZDgxLTlkNmEtN2EzYjRjMjA1MmViIn0.hwxZPIXpLzlSHfJeF1eNp6rp09c0VV8olO9eVf7nkIA&includeExtendedEvents=true",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://jmp2.uk/plu-655ca7405812e80008883d4e.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/655ca7405812e80008883d4e/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6ImZhMGM2ZTMxLTUwYTItNGFlZS1iOGJkLThiZjYxNjM3NWU0OSIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiI5NGJmMzVlYi0wMjNjLTExZjItYTRkOS1kMjcyYWY3OGFkODEiLCJjbGllbnRJUCI6IjE5Mi4zNi4yNy43IiwiY2l0eSI6IkNvcGVuaGFnZW4iLCJwb3N0YWxDb2RlIjoiMTA1MCIsImNvdW50cnkiOiJESyIsImRtYSI6MCwiYWN0aXZlUmVnaW9uIjoiREsiLCJkZXZpY2VMYXQiOjU1LjY4MDAwMDMwNTE3NTc4LCJkZXZpY2VMb24iOjEyLjU5MDAwMDE1MjU4Nzg5LCJwcmVmZXJyZWRMYW5ndWFnZSI6ImVuIiwiZGV2aWNlVHlwZSI6IndlYiIsImRldmljZVZlcnNpb24iOiIxMjIuMC4wIiwiZGV2aWNlTWFrZSI6ImNocm9tZSIsImRldmljZU1vZGVsIjoid2ViIiwiYXBwTmFtZSI6IndlYiIsImFwcFZlcnNpb24iOiI5LjIwLjAtODkyNTgyOTAyNjQ4Mzg1MTVlMjY0ZjViMDUxYjdjMTYwMmE1ODQ4MiIsImNsaWVudElEIjoiZjg0ZjIxNjMtNzFkMS00YTM3LThjYTktYzUxMzc0ZTZjMGM0IiwiY21BdWRpZW5jZUlEIjoiIiwiaXNDbGllbnRETlQiOmZhbHNlLCJ1c2VySUQiOiIiLCJsb2dMZXZlbCI6IkRFRkFVTFQiLCJ0aW1lWm9uZSI6IkV1cm9wZS9Db3BlbmhhZ2VuIiwic2VydmVyU2lkZUFkcyI6ZmFsc2UsImUyZUJlYWNvbnMiOmZhbHNlLCJmZWF0dXJlcyI6eyJtdWx0aVBvZEFkcyI6eyJjb2hvcnQiOiIiLCJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJBZFNlc3Npb25FdmVudCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJEYXNoTmciOnsiaml0UGFjayI6InJlcGFja0ppdCxkZWNyeXB0In0sInN0aXRjaGVySGxzTmciOnsiZGVtdXhlZEF1ZGlvIjoiaml0In0sInN0aXRjaGVySGxzTmdWbGwiOnsiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVySGxzTmdWb2QiOnsiZW5hYmxlZCI6dHJ1ZX19LCJmbXNQYXJhbXMiOnsiZndWY0lEMiI6ImY4NGYyMTYzLTcxZDEtNGEzNy04Y2E5LWM1MTM3NGU2YzBjNCIsImZ3VmNJRDJDb3BwYSI6ImY4NGYyMTYzLTcxZDEtNGEzNy04Y2E5LWM1MTM3NGU2YzBjNCIsImN1c3RvbVBhcmFtcyI6eyJmbXNfbGl2ZXJhbXBfaWRsIjoiIiwiZm1zX2VtYWlsaGFzaCI6IiIsImZtc19zdWJzY3JpYmVyaWQiOiIiLCJmbXNfaWZhIjoiIiwiZm1zX2lkZnYiOiIiLCJmbXNfdXNlcmlkIjoiZjg0ZjIxNjMtNzFkMS00YTM3LThjYTktYzUxMzc0ZTZjMGM0IiwiZm1zX3ZjaWQydHlwZSI6InVzZXJpZCIsImZtc19yYW1wX2lkIjoiIiwiZm1zX2hoX3JhbXBfaWQiOiIiLCJmbXNfYmlkaWR0eXBlIjoiIiwiX2Z3XzNQX1VJRCI6IiIsImZtc19ydWxlaWQiOiIxMDAxMywxMDAyMCwxMDAyMSwxMDAyMiwxMDAyMywxMDAyNSwxMDAwMCwxMDAwOSwxMDAxNCwxMDAxNiwxMDAxNSJ9fSwic2Vzc2lvblN0YXJ0VGltZSI6MTc5ODQwNjk2MTg3NSwiaXNzIjoiYm9vdC5wbHV0by50diIsInN1YiI6InByaTp2MTpwbHV0bzpkZXZpY2VzOkRLOlpqZzBaakl4TmpNdE56RmtNUzAwWVRNM0xUaGpZVGt0WXpVeE16YzBaVFpqTUdNMCIsImF1ZCI6IioucGx1dG8udHYiLCJleHAiOjE3OTg0OTMzNjIsImlhdCI6MTc5ODQwNjk2MiwianRpIjoiNmJjYjM1MWItM2I1MS00ZWExLTllOWItMGRjZTIyZWIyNDAzIn0.IbYi1x3W0S27r13haFznntIxpO43hu6qsRoe3vOikvU&includeExtendedEvents=true",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://jmp2.uk/plu-6578843432c1b300089a9a98.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/6578843432c1b300089a9a98/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6ImZhMGM2ZTMxLTUwYTItNGFlZS1iOGJkLThiZjYxNjM3NWU0OSIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiI2MzgyOGU4OC0wMjNjLTExZjItYTE5ZC0xNjg2YTg3NjcxNTAiLCJjbGllbnRJUCI6Ijc4LjI2LjM4LjEwMyIsImNpdHkiOiJWYWFnIiwicG9zdGFsQ29kZSI6IjgyODkiLCJjb3VudHJ5IjoiTk8iLCJkbWEiOjAsImFjdGl2ZVJlZ2lvbiI6Ik5PIiwiZGV2aWNlTGF0Ijo2Ny4xMjk5OTcyNTM0MTc5NywiZGV2aWNlTG9uIjoxNC4wNjAwMDA0MTk2MTY3LCJwcmVmZXJyZWRMYW5ndWFnZSI6ImVuIiwiZGV2aWNlVHlwZSI6IndlYiIsImRldmljZVZlcnNpb24iOiIxMjIuMC4wIiwiZGV2aWNlTWFrZSI6ImNocm9tZSIsImRldmljZU1vZGVsIjoid2ViIiwiYXBwTmFtZSI6IndlYiIsImFwcFZlcnNpb24iOiI5LjIwLjAtODkyNTgyOTAyNjQ4Mzg1MTVlMjY0ZjViMDUxYjdjMTYwMmE1ODQ4MiIsImNsaWVudElEIjoiMmVmZWJlY2QtYzViYS00YjdjLTk0OTEtYjI2MDk1OGY5ZGY5IiwiY21BdWRpZW5jZUlEIjoiIiwiaXNDbGllbnRETlQiOmZhbHNlLCJ1c2VySUQiOiIiLCJsb2dMZXZlbCI6IkRFRkFVTFQiLCJ0aW1lWm9uZSI6IkV1cm9wZS9Pc2xvIiwic2VydmVyU2lkZUFkcyI6ZmFsc2UsImUyZUJlYWNvbnMiOmZhbHNlLCJmZWF0dXJlcyI6eyJtdWx0aVBvZEFkcyI6eyJjb2hvcnQiOiIiLCJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJBZFNlc3Npb25FdmVudCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJEYXNoTmciOnsiaml0UGFjayI6InJlcGFja0ppdCxkZWNyeXB0In0sInN0aXRjaGVySGxzTmciOnsiZGVtdXhlZEF1ZGlvIjoiaml0In0sInN0aXRjaGVySGxzTmdWbGwiOnsiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVySGxzTmdWb2QiOnsiZW5hYmxlZCI6dHJ1ZX19LCJmbXNQYXJhbXMiOnsiZndWY0lEMiI6IjJlZmViZWNkLWM1YmEtNGI3Yy05NDkxLWIyNjA5NThmOWRmOSIsImZ3VmNJRDJDb3BwYSI6IjJlZmViZWNkLWM1YmEtNGI3Yy05NDkxLWIyNjA5NThmOWRmOSIsImN1c3RvbVBhcmFtcyI6eyJmbXNfbGl2ZXJhbXBfaWRsIjoiIiwiZm1zX2VtYWlsaGFzaCI6IiIsImZtc19zdWJzY3JpYmVyaWQiOiIiLCJmbXNfaWZhIjoiIiwiZm1zX2lkZnYiOiIiLCJmbXNfdXNlcmlkIjoiMmVmZWJlY2QtYzViYS00YjdjLTk0OTEtYjI2MDk1OGY5ZGY5IiwiZm1zX3ZjaWQydHlwZSI6InVzZXJpZCIsImZtc19yYW1wX2lkIjoiIiwiZm1zX2hoX3JhbXBfaWQiOiIiLCJmbXNfYmlkaWR0eXBlIjoiIiwiX2Z3XzNQX1VJRCI6IiIsImZtc19ydWxlaWQiOiIxMDAwMCwxMDAwOSwxMDAxMywxMDAxNiwxMDAyMCwxMDAyMSwxMDAyMiwxMDAyMywxMDAxNCwxMDAxNSwxMDAyNSJ9fSwic2Vzc2lvblN0YXJ0VGltZSI6MTc5ODQwNjg3OTI3MCwiaXNzIjoiYm9vdC5wbHV0by50diIsInN1YiI6InByaTp2MTpwbHV0bzpkZXZpY2VzOk5POk1tVm1aV0psWTJRdFl6VmlZUzAwWWpkakxUazBPVEV0WWpJMk1EazFPR1k1WkdZNSIsImF1ZCI6IioucGx1dG8udHYiLCJleHAiOjE3OTg0OTMyNzksImlhdCI6MTc5ODQwNjg3OSwianRpIjoiYzMwMzA3NTQtMjkxMi00MWFiLWE2ZDYtYzEwNTYyMWQxOTMxIn0.yE2fTamIWBvfTHm3bqfFeeZ-ICFoH5JCB9zx-UtjnHM&includeExtendedEvents=true",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://jmp2.uk/plu-65790cda6e4f6a0008768764.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/65790cda6e4f6a0008768764/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6ImZhMGM2ZTMxLTUwYTItNGFlZS1iOGJkLThiZjYxNjM3NWU0OSIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiI5OTg0YTMwZS0wMjU1LTExZjItYTkyNC0wYTZlOGFiM2E1ZjYiLCJjbGllbnRJUCI6IjE4NS4yMzYuMjAwLjE3MiIsImNpdHkiOiJMb3MgQW5nZWxlcyIsInBvc3RhbENvZGUiOiI5MDAxMSIsImNvdW50cnkiOiJVUyIsImRtYSI6ODAzLCJhY3RpdmVSZWdpb24iOiJVUyIsImRldmljZUxhdCI6MzQuMDA5OTk4MzIxNTMzMiwiZGV2aWNlTG9uIjotMTE4LjI2MDAwMjEzNjIzMDQ3LCJwcmVmZXJyZWRMYW5ndWFnZSI6ImVuIiwiZGV2aWNlVHlwZSI6IndlYiIsImRldmljZVZlcnNpb24iOiIxMjIuMC4wIiwiZGV2aWNlTWFrZSI6ImNocm9tZSIsImRldmljZU1vZGVsIjoid2ViIiwiYXBwTmFtZSI6IndlYiIsImFwcFZlcnNpb24iOiI5LjIwLjAtODkyNTgyOTAyNjQ4Mzg1MTVlMjY0ZjViMDUxYjdjMTYwMmE1ODQ4MiIsImNsaWVudElEIjoiZWI3NDViY2ItNTAzZi00MDQzLTg5ZDUtMzMwYmUxYjJkYTE4IiwiY21BdWRpZW5jZUlEIjoiIiwiaXNDbGllbnRETlQiOmZhbHNlLCJ1c2VySUQiOiIiLCJsb2dMZXZlbCI6IkRFRkFVTFQiLCJ0aW1lWm9uZSI6IkFtZXJpY2EvTG9zX0FuZ2VsZXMiLCJzZXJ2ZXJTaWRlQWRzIjpmYWxzZSwiZTJlQmVhY29ucyI6ZmFsc2UsImZlYXR1cmVzIjp7ImFkTG9hZCI6eyJjb2hvcnQiOiIifSwibXVsdGlBdWRpbyI6eyJlbmFibGVkIjp0cnVlfSwibXVsdGlQb2RBZHMiOnsiY29ob3J0IjoiIiwiZW5hYmxlZCI6dHJ1ZX0sInNlYXJjaEFQSSI6eyJxdWVyeVZlcnNpb24iOiJoeWJyaWQifSwic3RpdGNoZXJBZFNlc3Npb25FdmVudCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJEYXNoTmciOnsiaml0UGFjayI6InJlcGFja0ppdCxkZWNyeXB0In0sInN0aXRjaGVySGxzTmciOnsiZGVtdXhlZEF1ZGlvIjoiaml0In0sInN0aXRjaGVySGxzTmdWbGwiOnsiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVySGxzTmdWb2QiOnsiZW5hYmxlZCI6dHJ1ZX19LCJmbXNQYXJhbXMiOnsiZndWY0lEMiI6ImViNzQ1YmNiLTUwM2YtNDA0My04OWQ1LTMzMGJlMWIyZGExOCIsImZ3VmNJRDJDb3BwYSI6ImViNzQ1YmNiLTUwM2YtNDA0My04OWQ1LTMzMGJlMWIyZGExOCIsImN1c3RvbVBhcmFtcyI6eyJmbXNfbGl2ZXJhbXBfaWRsIjoiIiwiZm1zX2VtYWlsaGFzaCI6IiIsImZtc19zdWJzY3JpYmVyaWQiOiIiLCJmbXNfaWZhIjoiIiwiZm1zX2lkZnYiOiIiLCJmbXNfdXNlcmlkIjoiZWI3NDViY2ItNTAzZi00MDQzLTg5ZDUtMzMwYmUxYjJkYTE4IiwiZm1zX3ZjaWQydHlwZSI6InVzZXJpZCIsImZtc19yYW1wX2lkIjoiIiwiZm1zX2hoX3JhbXBfaWQiOiIiLCJmbXNfYmlkaWR0eXBlIjoiIiwiX2Z3XzNQX1VJRCI6IiIsImZtc19ydWxlaWQiOiIxMDAwMCwxMDAwOSJ9fSwic2Vzc2lvblN0YXJ0VGltZSI6MTc5ODQxNzcwNzI5OCwiaXNzIjoiYm9vdC5wbHV0by50diIsInN1YiI6InByaTp2MTpwbHV0bzpkZXZpY2VzOlVTOlpXSTNORFZpWTJJdE5UQXpaaTAwTURRekxUZzVaRFV0TXpNd1ltVXhZakprWVRFNCIsImF1ZCI6IioucGx1dG8udHYiLCJleHAiOjE3OTg1MDQxMDcsImlhdCI6MTc5ODQxNzcwNywianRpIjoiODRkNDQ5NWMtNDE0OS00ZDg3LWJkYmQtOWUzZGM5NjRlZGZlIn0.xYANUXKysPhH0SiduPJUUn0xsNUMCbA6ytW2pgWbNlA&includeExtendedEvents=true",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://jmp2.uk/plu-65d87a908145cb0008265c6d.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/65d87a908145cb0008265c6d/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6ImZhMGM2ZTMxLTUwYTItNGFlZS1iOGJkLThiZjYxNjM3NWU0OSIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiIxODUwYzYwYS0wMjg4LTExZjItYWQxOC1hZWY2OWVlMDQxODgiLCJjbGllbnRJUCI6IjE5Mi4zNi4yNy43IiwiY2l0eSI6IkNvcGVuaGFnZW4iLCJwb3N0YWxDb2RlIjoiMTA1MCIsImNvdW50cnkiOiJESyIsImRtYSI6MCwiYWN0aXZlUmVnaW9uIjoiREsiLCJkZXZpY2VMYXQiOjU1LjY4MDAwMDMwNTE3NTc4LCJkZXZpY2VMb24iOjEyLjU5MDAwMDE1MjU4Nzg5LCJwcmVmZXJyZWRMYW5ndWFnZSI6ImVuIiwiZGV2aWNlVHlwZSI6IndlYiIsImRldmljZVZlcnNpb24iOiIxMjIuMC4wIiwiZGV2aWNlTWFrZSI6ImNocm9tZSIsImRldmljZU1vZGVsIjoid2ViIiwiYXBwTmFtZSI6IndlYiIsImFwcFZlcnNpb24iOiI5LjIwLjAtODkyNTgyOTAyNjQ4Mzg1MTVlMjY0ZjViMDUxYjdjMTYwMmE1ODQ4MiIsImNsaWVudElEIjoiODU3ZDUyNDktODk4Yi00YTNhLTlkNGQtZjRhMzBmZDRiYzI2IiwiY21BdWRpZW5jZUlEIjoiIiwiaXNDbGllbnRETlQiOmZhbHNlLCJ1c2VySUQiOiIiLCJsb2dMZXZlbCI6IkRFRkFVTFQiLCJ0aW1lWm9uZSI6IkV1cm9wZS9Db3BlbmhhZ2VuIiwic2VydmVyU2lkZUFkcyI6ZmFsc2UsImUyZUJlYWNvbnMiOmZhbHNlLCJmZWF0dXJlcyI6eyJtdWx0aVBvZEFkcyI6eyJjb2hvcnQiOiIiLCJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJBZFNlc3Npb25FdmVudCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJEYXNoTmciOnsiaml0UGFjayI6InJlcGFja0ppdCxkZWNyeXB0In0sInN0aXRjaGVySGxzTmciOnsiZGVtdXhlZEF1ZGlvIjoiaml0In0sInN0aXRjaGVySGxzTmdWbGwiOnsiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVySGxzTmdWb2QiOnsiZW5hYmxlZCI6dHJ1ZX19LCJmbXNQYXJhbXMiOnsiZndWY0lEMiI6Ijg1N2Q1MjQ5LTg5OGItNGEzYS05ZDRkLWY0YTMwZmQ0YmMyNiIsImZ3VmNJRDJDb3BwYSI6Ijg1N2Q1MjQ5LTg5OGItNGEzYS05ZDRkLWY0YTMwZmQ0YmMyNiIsImN1c3RvbVBhcmFtcyI6eyJmbXNfbGl2ZXJhbXBfaWRsIjoiIiwiZm1zX2VtYWlsaGFzaCI6IiIsImZtc19zdWJzY3JpYmVyaWQiOiIiLCJmbXNfaWZhIjoiIiwiZm1zX2lkZnYiOiIiLCJmbXNfdXNlcmlkIjoiODU3ZDUyNDktODk4Yi00YTNhLTlkNGQtZjRhMzBmZDRiYzI2IiwiZm1zX3ZjaWQydHlwZSI6InVzZXJpZCIsImZtc19yYW1wX2lkIjoiIiwiZm1zX2hoX3JhbXBfaWQiOiIiLCJmbXNfYmlkaWR0eXBlIjoiIiwiX2Z3XzNQX1VJRCI6IiIsImZtc19ydWxlaWQiOiIxMDAwMCwxMDAxNiwxMDAyMCwxMDAyMiwxMDAyMywxMDAyNSwxMDAwOSwxMDAxMywxMDAxNCwxMDAxNSwxMDAyMSJ9fSwic2Vzc2lvblN0YXJ0VGltZSI6MTc5ODQzOTM5NDg2NiwiaXNzIjoiYm9vdC5wbHV0by50diIsInN1YiI6InByaTp2MTpwbHV0bzpkZXZpY2VzOkRLOk9EVTNaRFV5TkRrdE9EazRZaTAwWVROaExUbGtOR1F0WmpSaE16Qm1aRFJpWXpJMiIsImF1ZCI6IioucGx1dG8udHYiLCJleHAiOjE3OTg1MjU3OTUsImlhdCI6MTc5ODQzOTM5NSwianRpIjoiOTdlN2Q0YTQtZWU5Ni00MmU3LTlhN2QtMzYwZGI2MWUzODVhIn0.QK_umflgu_UvSQqHq9DLPzK4C-Bm8fL6ID1OmZmXGSw&includeExtendedEvents=true",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://jmp2.uk/plu-65d87fa0f7f0af0008b2358b.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/65d87fa0f7f0af0008b2358b/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6ImZhMGM2ZTMxLTUwYTItNGFlZS1iOGJkLThiZjYxNjM3NWU0OSIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiJmYzY0ODA2ZC0wMjg3LTExZjItODhiMS00YTNjNzNiMTQ3OTQiLCJjbGllbnRJUCI6Ijc4LjI2LjM4LjEwMyIsImNpdHkiOiJWYWFnIiwicG9zdGFsQ29kZSI6IjgyODkiLCJjb3VudHJ5IjoiTk8iLCJkbWEiOjAsImFjdGl2ZVJlZ2lvbiI6Ik5PIiwiZGV2aWNlTGF0Ijo2Ny4xMjk5OTcyNTM0MTc5NywiZGV2aWNlTG9uIjoxNC4wNjAwMDA0MTk2MTY3LCJwcmVmZXJyZWRMYW5ndWFnZSI6ImVuIiwiZGV2aWNlVHlwZSI6IndlYiIsImRldmljZVZlcnNpb24iOiIxMjIuMC4wIiwiZGV2aWNlTWFrZSI6ImNocm9tZSIsImRldmljZU1vZGVsIjoid2ViIiwiYXBwTmFtZSI6IndlYiIsImFwcFZlcnNpb24iOiI5LjIwLjAtODkyNTgyOTAyNjQ4Mzg1MTVlMjY0ZjViMDUxYjdjMTYwMmE1ODQ4MiIsImNsaWVudElEIjoiYjk1YjAyMTgtNzU1OS00NDM2LWI2NjAtMjgyYTA2YjJmYzMwIiwiY21BdWRpZW5jZUlEIjoiIiwiaXNDbGllbnRETlQiOmZhbHNlLCJ1c2VySUQiOiIiLCJsb2dMZXZlbCI6IkRFRkFVTFQiLCJ0aW1lWm9uZSI6IkV1cm9wZS9Pc2xvIiwic2VydmVyU2lkZUFkcyI6ZmFsc2UsImUyZUJlYWNvbnMiOmZhbHNlLCJmZWF0dXJlcyI6eyJtdWx0aVBvZEFkcyI6eyJjb2hvcnQiOiIiLCJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJBZFNlc3Npb25FdmVudCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJEYXNoTmciOnsiaml0UGFjayI6InJlcGFja0ppdCxkZWNyeXB0In0sInN0aXRjaGVySGxzTmciOnsiZGVtdXhlZEF1ZGlvIjoiaml0In0sInN0aXRjaGVySGxzTmdWbGwiOnsiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVySGxzTmdWb2QiOnsiZW5hYmxlZCI6dHJ1ZX19LCJmbXNQYXJhbXMiOnsiZndWY0lEMiI6ImI5NWIwMjE4LTc1NTktNDQzNi1iNjYwLTI4MmEwNmIyZmMzMCIsImZ3VmNJRDJDb3BwYSI6ImI5NWIwMjE4LTc1NTktNDQzNi1iNjYwLTI4MmEwNmIyZmMzMCIsImN1c3RvbVBhcmFtcyI6eyJmbXNfbGl2ZXJhbXBfaWRsIjoiIiwiZm1zX2VtYWlsaGFzaCI6IiIsImZtc19zdWJzY3JpYmVyaWQiOiIiLCJmbXNfaWZhIjoiIiwiZm1zX2lkZnYiOiIiLCJmbXNfdXNlcmlkIjoiYjk1YjAyMTgtNzU1OS00NDM2LWI2NjAtMjgyYTA2YjJmYzMwIiwiZm1zX3ZjaWQydHlwZSI6InVzZXJpZCIsImZtc19yYW1wX2lkIjoiIiwiZm1zX2hoX3JhbXBfaWQiOiIiLCJmbXNfYmlkaWR0eXBlIjoiIiwiX2Z3XzNQX1VJRCI6IiIsImZtc19ydWxlaWQiOiIxMDAwOSwxMDAyMSwxMDAyMiwxMDAyNSwxMDAwMCwxMDAxMywxMDAxNCwxMDAxNiwxMDAxNSwxMDAyMCwxMDAyMyJ9fSwic2Vzc2lvblN0YXJ0VGltZSI6MTc5ODQzOTM0ODAxOSwiaXNzIjoiYm9vdC5wbHV0by50diIsInN1YiI6InByaTp2MTpwbHV0bzpkZXZpY2VzOk5POllqazFZakF5TVRndE56VTFPUzAwTkRNMkxXSTJOakF0TWpneVlUQTJZakptWXpNdyIsImF1ZCI6IioucGx1dG8udHYiLCJleHAiOjE3OTg1MjU3NDgsImlhdCI6MTc5ODQzOTM0OCwianRpIjoiNTI2ZTAyZDEtZTZjYy00MmJhLThhNmItYTkyNWE4Zjk3MDViIn0.tJq9jyk-6OQZNsir5HUTxh2r9_OmWNqmT6ja9fl_zyU&includeExtendedEvents=true",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://jmp2.uk/plu-6759eeb1bd523200083b4f29.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/6759eeb1bd523200083b4f29/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6ImZhMGM2ZTMxLTUwYTItNGFlZS1iOGJkLThiZjYxNjM3NWU0OSIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiI2ZTUxMjUzYi0wMjZlLTExZjItYTE5ZC0xNjg2YTg3NjcxNTAiLCJjbGllbnRJUCI6IjE3Ny4xOTIuMjU1LjM4IiwiY2l0eSI6IlJpbyBEZSBKYW5laXJvIiwicG9zdGFsQ29kZSI6IjIxNTQ1LTI3MCIsImNvdW50cnkiOiJCUiIsImRtYSI6MCwiYWN0aXZlUmVnaW9uIjoiQlIiLCJkZXZpY2VMYXQiOi0yMi44NDAwMDAxNTI1ODc4OSwiZGV2aWNlTG9uIjotNDMuMzQwMDAwMTUyNTg3ODksInByZWZlcnJlZExhbmd1YWdlIjoiZW4iLCJkZXZpY2VUeXBlIjoid2ViIiwiZGV2aWNlVmVyc2lvbiI6IjEyMi4wLjAiLCJkZXZpY2VNYWtlIjoiY2hyb21lIiwiZGV2aWNlTW9kZWwiOiJ3ZWIiLCJhcHBOYW1lIjoid2ViIiwiYXBwVmVyc2lvbiI6IjkuMjAuMC04OTI1ODI5MDI2NDgzODUxNWUyNjRmNWIwNTFiN2MxNjAyYTU4NDgyIiwiY2xpZW50SUQiOiI5NzI4ZDhjNC1hMTU1LTRiNDQtODI0Zi05Zjc1YmNiYzA2YWYiLCJjbUF1ZGllbmNlSUQiOiIiLCJpc0NsaWVudEROVCI6ZmFsc2UsInVzZXJJRCI6IiIsImxvZ0xldmVsIjoiREVGQVVMVCIsInRpbWVab25lIjoiQW1lcmljYS9TYW9fUGF1bG8iLCJzZXJ2ZXJTaWRlQWRzIjpmYWxzZSwiZTJlQmVhY29ucyI6ZmFsc2UsImZlYXR1cmVzIjp7Im11bHRpUG9kQWRzIjp7ImNvaG9ydCI6IiIsImVuYWJsZWQiOnRydWV9LCJzdGl0Y2hlckFkU2Vzc2lvbkV2ZW50Ijp7ImVuYWJsZWQiOnRydWV9LCJzdGl0Y2hlckRhc2hOZyI6eyJqaXRQYWNrIjoicmVwYWNrSml0LGRlY3J5cHQifSwic3RpdGNoZXJIbHNOZyI6eyJkZW11eGVkQXVkaW8iOiJqaXQifSwic3RpdGNoZXJIbHNOZ1ZsbCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJIbHNOZ1ZvZCI6eyJlbmFibGVkIjp0cnVlfX0sImZtc1BhcmFtcyI6eyJmd1ZjSUQyIjoiOTcyOGQ4YzQtYTE1NS00YjQ0LTgyNGYtOWY3NWJjYmMwNmFmIiwiZndWY0lEMkNvcHBhIjoiOTcyOGQ4YzQtYTE1NS00YjQ0LTgyNGYtOWY3NWJjYmMwNmFmIiwiY3VzdG9tUGFyYW1zIjp7ImZtc19saXZlcmFtcF9pZGwiOiIiLCJmbXNfZW1haWxoYXNoIjoiIiwiZm1zX3N1YnNjcmliZXJpZCI6IiIsImZtc19pZmEiOiIiLCJmbXNfaWRmdiI6IiIsImZtc191c2VyaWQiOiI5NzI4ZDhjNC1hMTU1LTRiNDQtODI0Zi05Zjc1YmNiYzA2YWYiLCJmbXNfdmNpZDJ0eXBlIjoidXNlcmlkIiwiZm1zX3JhbXBfaWQiOiIiLCJmbXNfaGhfcmFtcF9pZCI6IiIsImZtc19iaWRpZHR5cGUiOiIiLCJfZndfM1BfVUlEIjoiIiwiZm1zX3J1bGVpZCI6IjEwMDA5LDEwMDEzLDEwMDE0LDEwMDE2LDEwMDE1LDEwMDIwLDEwMDIxLDEwMDIyLDEwMDAwLDEwMDIzIn19LCJzZXNzaW9uU3RhcnRUaW1lIjoxNzk4NDI4MzcyMjM3LCJpc3MiOiJib290LnBsdXRvLnR2Iiwic3ViIjoicHJpOnYxOnBsdXRvOmRldmljZXM6QlI6T1RjeU9HUTRZelF0WVRFMU5TMDBZalEwTFRneU5HWXRPV1kzTldKalltTXdObUZtIiwiYXVkIjoiKi5wbHV0by50diIsImV4cCI6MTc5ODUxNDc3MiwiaWF0IjoxNzk4NDI4MzcyLCJqdGkiOiIyMTg4ZjYyNS01MTk0LTQzYWMtODI5Zi1lZDkzZGEzYzljOTgifQ.lpMeEzFbP4PARXUax8sNMvRlcQWyZpYzwwtfe2tI6jw&includeExtendedEvents=true",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://jmp2.uk/plu-6850408053d981d1fdb01696.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/6850408053d981d1fdb01696/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6ImZhMGM2ZTMxLTUwYTItNGFlZS1iOGJkLThiZjYxNjM3NWU0OSIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiIzOGM4Y2Y2Mi0wMjZlLTExZjItOTU1Mi00NjMyMTQzNzcwNjYiLCJjbGllbnRJUCI6Ijg0LjE3LjUwLjE3MyIsImNpdHkiOiJMb25kb24iLCJwb3N0YWxDb2RlIjoiZWMybiAzYXIiLCJjb3VudHJ5IjoiR0IiLCJkbWEiOjAsImFjdGl2ZVJlZ2lvbiI6IkdCIiwiZGV2aWNlTGF0Ijo1MS41MDk5OTgzMjE1MzMyLCJkZXZpY2VMb24iOi0wLjA3OTk5OTk5ODIxMTg2MDY2LCJwcmVmZXJyZWRMYW5ndWFnZSI6ImVuIiwiZGV2aWNlVHlwZSI6IndlYiIsImRldmljZVZlcnNpb24iOiIxMjIuMC4wIiwiZGV2aWNlTWFrZSI6ImNocm9tZSIsImRldmljZU1vZGVsIjoid2ViIiwiYXBwTmFtZSI6IndlYiIsImFwcFZlcnNpb24iOiI5LjIwLjAtODkyNTgyOTAyNjQ4Mzg1MTVlMjY0ZjViMDUxYjdjMTYwMmE1ODQ4MiIsImNsaWVudElEIjoiNzI5Y2ZiZTktYzE0Ny00NWUxLTk4YTctNGI5YmNlMzJlM2RiIiwiY21BdWRpZW5jZUlEIjoiIiwiaXNDbGllbnRETlQiOmZhbHNlLCJ1c2VySUQiOiIiLCJsb2dMZXZlbCI6IkRFRkFVTFQiLCJ0aW1lWm9uZSI6IkV1cm9wZS9Mb25kb24iLCJzZXJ2ZXJTaWRlQWRzIjpmYWxzZSwiZTJlQmVhY29ucyI6ZmFsc2UsImZlYXR1cmVzIjp7Im11bHRpUG9kQWRzIjp7ImNvaG9ydCI6IiIsImVuYWJsZWQiOnRydWV9LCJzdGl0Y2hlckFkU2Vzc2lvbkV2ZW50Ijp7ImVuYWJsZWQiOnRydWV9LCJzdGl0Y2hlckRhc2hOZyI6eyJqaXRQYWNrIjoicmVwYWNrSml0LGRlY3J5cHQifSwic3RpdGNoZXJIbHNOZyI6eyJkZW11eGVkQXVkaW8iOiJqaXQifSwic3RpdGNoZXJIbHNOZ1ZsbCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJIbHNOZ1ZvZCI6eyJlbmFibGVkIjp0cnVlfX0sImZtc1BhcmFtcyI6eyJmd1ZjSUQyIjoiNzI5Y2ZiZTktYzE0Ny00NWUxLTk4YTctNGI5YmNlMzJlM2RiIiwiZndWY0lEMkNvcHBhIjoiNzI5Y2ZiZTktYzE0Ny00NWUxLTk4YTctNGI5YmNlMzJlM2RiIiwiY3VzdG9tUGFyYW1zIjp7ImZtc19saXZlcmFtcF9pZGwiOiIiLCJmbXNfZW1haWxoYXNoIjoiIiwiZm1zX3N1YnNjcmliZXJpZCI6IiIsImZtc19pZmEiOiIiLCJmbXNfaWRmdiI6IiIsImZtc191c2VyaWQiOiI3MjljZmJlOS1jMTQ3LTQ1ZTEtOThhNy00YjliY2UzMmUzZGIiLCJmbXNfdmNpZDJ0eXBlIjoidXNlcmlkIiwiZm1zX3JhbXBfaWQiOiIiLCJmbXNfaGhfcmFtcF9pZCI6IiIsImZtc19iaWRpZHR5cGUiOiIiLCJfZndfM1BfVUlEIjoiIiwiZm1zX3J1bGVpZCI6IjEwMDAwLDEwMDEzLDEwMDE0LDEwMDE2LDEwMDE1LDEwMDIwLDEwMDI1LDEwMDA5LDEwMDIxLDEwMDIyLDEwMDIzIn19LCJzZXNzaW9uU3RhcnRUaW1lIjoxNzk4NDI4MjgyNDI0LCJpc3MiOiJib290LnBsdXRvLnR2Iiwic3ViIjoicHJpOnYxOnBsdXRvOmRldmljZXM6R0I6TnpJNVkyWmlaVGt0WXpFME55MDBOV1V4TFRrNFlUY3ROR0k1WW1ObE16SmxNMlJpIiwiYXVkIjoiKi5wbHV0by50diIsImV4cCI6MTc5ODUxNDY4MiwiaWF0IjoxNzk4NDI4MjgyLCJqdGkiOiJiZjlhZWQ3ZC0zMjI3LTQwN2UtYTQ1NS1iZDFkMzA4ZjZjNWEifQ.0gmrXDCtnl1YJxLWOcmITOpDDnfyfCtKbK2PfChpdfM&includeExtendedEvents=true",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://jmp2.uk/plu-686e7499e0ecf0e0cc25dbe3.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/686e7499e0ecf0e0cc25dbe3/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6ImZhMGM2ZTMxLTUwYTItNGFlZS1iOGJkLThiZjYxNjM3NWU0OSIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiIxNjc4MmE0My0wMjU2LTExZjItYWQxOC1hZWY2OWVlMDQxODgiLCJjbGllbnRJUCI6IjE3Ni4zMS44NC4yNDkiLCJjaXR5IjoiUm91YmFpeCIsInBvc3RhbENvZGUiOiI1OTEwMCIsImNvdW50cnkiOiJGUiIsImRtYSI6MCwiYWN0aXZlUmVnaW9uIjoiRlIiLCJkZXZpY2VMYXQiOjUwLjY4OTk5ODYyNjcwODk4NCwiZGV2aWNlTG9uIjozLjE4MDAwMDA2Njc1NzIwMiwicHJlZmVycmVkTGFuZ3VhZ2UiOiJlbiIsImRldmljZVR5cGUiOiJ3ZWIiLCJkZXZpY2VWZXJzaW9uIjoiMTIyLjAuMCIsImRldmljZU1ha2UiOiJjaHJvbWUiLCJkZXZpY2VNb2RlbCI6IndlYiIsImFwcE5hbWUiOiJ3ZWIiLCJhcHBWZXJzaW9uIjoiOS4yMC4wLTg5MjU4MjkwMjY0ODM4NTE1ZTI2NGY1YjA1MWI3YzE2MDJhNTg0ODIiLCJjbGllbnRJRCI6IjBhMjFmNWEzLTU0ZDEtNDM0My04NTJkLTIyN2M3ZWFhZmY2NyIsImNtQXVkaWVuY2VJRCI6IiIsImlzQ2xpZW50RE5UIjpmYWxzZSwidXNlcklEIjoiIiwibG9nTGV2ZWwiOiJERUZBVUxUIiwidGltZVpvbmUiOiJFdXJvcGUvUGFyaXMiLCJzZXJ2ZXJTaWRlQWRzIjpmYWxzZSwiZTJlQmVhY29ucyI6ZmFsc2UsImZlYXR1cmVzIjp7Im11bHRpUG9kQWRzIjp7ImNvaG9ydCI6IiIsImVuYWJsZWQiOnRydWV9LCJzdGl0Y2hlckRhc2hOZyI6eyJqaXRQYWNrIjoicmVwYWNrSml0LGRlY3J5cHQifSwic3RpdGNoZXJIbHNOZyI6eyJkZW11eGVkQXVkaW8iOiJqaXQifSwic3RpdGNoZXJIbHNOZ1ZsbCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJIbHNOZ1ZvZCI6eyJlbmFibGVkIjp0cnVlfX0sImZtc1BhcmFtcyI6eyJmd1ZjSUQyIjoiMGEyMWY1YTMtNTRkMS00MzQzLTg1MmQtMjI3YzdlYWFmZjY3IiwiZndWY0lEMkNvcHBhIjoiMGEyMWY1YTMtNTRkMS00MzQzLTg1MmQtMjI3YzdlYWFmZjY3IiwiY3VzdG9tUGFyYW1zIjp7ImZtc19saXZlcmFtcF9pZGwiOiIiLCJmbXNfZW1haWxoYXNoIjoiIiwiZm1zX3N1YnNjcmliZXJpZCI6IiIsImZtc19pZmEiOiIiLCJmbXNfaWRmdiI6IiIsImZtc191c2VyaWQiOiIwYTIxZjVhMy01NGQxLTQzNDMtODUyZC0yMjdjN2VhYWZmNjciLCJmbXNfdmNpZDJ0eXBlIjoidXNlcmlkIiwiZm1zX3JhbXBfaWQiOiIiLCJmbXNfaGhfcmFtcF9pZCI6IiIsImZtc19iaWRpZHR5cGUiOiIiLCJfZndfM1BfVUlEIjoiIiwiZm1zX3J1bGVpZCI6IjEwMDAwLDEwMDE0LDEwMDE2LDEwMDE1LDEwMDIwLDEwMDIyLDEwMDA5LDEwMDEzLDEwMDIxLDEwMDIzLDEwMDI1In19LCJzZXNzaW9uU3RhcnRUaW1lIjoxNzk4NDE3OTE2OTMyLCJpc3MiOiJib290LnBsdXRvLnR2Iiwic3ViIjoicHJpOnYxOnBsdXRvOmRldmljZXM6RlI6TUdFeU1XWTFZVE10TlRSa01TMDBNelF6TFRnMU1tUXRNakkzWXpkbFlXRm1aalkzIiwiYXVkIjoiKi5wbHV0by50diIsImV4cCI6MTc5ODUwNDMxNywiaWF0IjoxNzk4NDE3OTE3LCJqdGkiOiJjZjE4NDZmNC0xZjhkLTRhMzUtOTE5Zi1mY2Y4ZTY1MjM0NGMifQ.4d03HyKtvobxDHPh0WmCbBV1gMg-eIRX7EMfb1XO7Fk&includeExtendedEvents=true",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://jmp2.uk/plu-68bb162bb3900870ec364cbe.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/68bb162bb3900870ec364cbe/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6ImZhMGM2ZTMxLTUwYTItNGFlZS1iOGJkLThiZjYxNjM3NWU0OSIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiI2ZWZmNzA5My0wMjg3LTExZjItYjEzYi1iNjQ2YjMzNDEyMGIiLCJjbGllbnRJUCI6IjE4NS4yMzYuMjAwLjE3MiIsImNpdHkiOiJMb3MgQW5nZWxlcyIsInBvc3RhbENvZGUiOiI5MDAxMSIsImNvdW50cnkiOiJVUyIsImRtYSI6ODAzLCJhY3RpdmVSZWdpb24iOiJVUyIsImRldmljZUxhdCI6MzQuMDA5OTk4MzIxNTMzMiwiZGV2aWNlTG9uIjotMTE4LjI2MDAwMjEzNjIzMDQ3LCJwcmVmZXJyZWRMYW5ndWFnZSI6ImVuIiwiZGV2aWNlVHlwZSI6IndlYiIsImRldmljZVZlcnNpb24iOiIxMjIuMC4wIiwiZGV2aWNlTWFrZSI6ImNocm9tZSIsImRldmljZU1vZGVsIjoid2ViIiwiYXBwTmFtZSI6IndlYiIsImFwcFZlcnNpb24iOiI5LjIwLjAtODkyNTgyOTAyNjQ4Mzg1MTVlMjY0ZjViMDUxYjdjMTYwMmE1ODQ4MiIsImNsaWVudElEIjoiNzAwOWRkMDUtMDQ0NS00OWFhLWJkN2QtNTUyZGYwN2NmYTRiIiwiY21BdWRpZW5jZUlEIjoiIiwiaXNDbGllbnRETlQiOmZhbHNlLCJ1c2VySUQiOiIiLCJsb2dMZXZlbCI6IkRFRkFVTFQiLCJ0aW1lWm9uZSI6IkFtZXJpY2EvTG9zX0FuZ2VsZXMiLCJzZXJ2ZXJTaWRlQWRzIjpmYWxzZSwiZTJlQmVhY29ucyI6ZmFsc2UsImZlYXR1cmVzIjp7ImFkTG9hZCI6eyJjb2hvcnQiOiIifSwibXVsdGlBdWRpbyI6eyJlbmFibGVkIjp0cnVlfSwibXVsdGlQb2RBZHMiOnsiY29ob3J0IjoiIiwiZW5hYmxlZCI6dHJ1ZX0sInNlYXJjaEFQSSI6eyJxdWVyeVZlcnNpb24iOiJoeWJyaWQifSwic3RpdGNoZXJEYXNoTmciOnsiaml0UGFjayI6InJlcGFja0ppdCxkZWNyeXB0In0sInN0aXRjaGVySGxzTmciOnsiZGVtdXhlZEF1ZGlvIjoiaml0In0sInN0aXRjaGVySGxzTmdWbGwiOnsiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVySGxzTmdWb2QiOnsiZW5hYmxlZCI6dHJ1ZX19LCJmbXNQYXJhbXMiOnsiZndWY0lEMiI6IjcwMDlkZDA1LTA0NDUtNDlhYS1iZDdkLTU1MmRmMDdjZmE0YiIsImZ3VmNJRDJDb3BwYSI6IjcwMDlkZDA1LTA0NDUtNDlhYS1iZDdkLTU1MmRmMDdjZmE0YiIsImN1c3RvbVBhcmFtcyI6eyJmbXNfbGl2ZXJhbXBfaWRsIjoiIiwiZm1zX2VtYWlsaGFzaCI6IiIsImZtc19zdWJzY3JpYmVyaWQiOiIiLCJmbXNfaWZhIjoiIiwiZm1zX2lkZnYiOiIiLCJmbXNfdXNlcmlkIjoiNzAwOWRkMDUtMDQ0NS00OWFhLWJkN2QtNTUyZGYwN2NmYTRiIiwiZm1zX3ZjaWQydHlwZSI6InVzZXJpZCIsImZtc19yYW1wX2lkIjoiIiwiZm1zX2hoX3JhbXBfaWQiOiIiLCJmbXNfYmlkaWR0eXBlIjoiIiwiX2Z3XzNQX1VJRCI6IiIsImZtc19ydWxlaWQiOiIxMDAwMCwxMDAwOSJ9fSwic2Vzc2lvblN0YXJ0VGltZSI6MTc5ODQzOTExMDc5OCwiaXNzIjoiYm9vdC5wbHV0by50diIsInN1YiI6InByaTp2MTpwbHV0bzpkZXZpY2VzOlVTOk56QXdPV1JrTURVdE1EUTBOUzAwT1dGaExXSmtOMlF0TlRVeVpHWXdOMk5tWVRSaSIsImF1ZCI6IioucGx1dG8udHYiLCJleHAiOjE3OTg1MjU1MTAsImlhdCI6MTc5ODQzOTExMCwianRpIjoiNDk1MDllNjItNTI0ZC00OWIxLWI5NDItNmY3ZGQ0MjgwNDAyIn0.u8CU-j-LsDLNsDZtRYWNVKCvQPrymdYQAXE7snGgmAI&includeExtendedEvents=true",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://jmp2.uk/plu-691b023a7613e09a8b209539.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/691b023a7613e09a8b209539/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6ImZhMGM2ZTMxLTUwYTItNGFlZS1iOGJkLThiZjYxNjM3NWU0OSIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiI2YjY0NjgyNC0wMjg3LTExZjItODhiMS00YTNjNzNiMTQ3OTQiLCJjbGllbnRJUCI6IjE5Mi4yMDYuMTUxLjEzMSIsImNpdHkiOiJUb3JvbnRvIiwicG9zdGFsQ29kZSI6Im01diAwczgiLCJjb3VudHJ5IjoiQ0EiLCJkbWEiOjAsImFjdGl2ZVJlZ2lvbiI6IkNBIiwiZGV2aWNlTGF0Ijo0My42NTAwMDE1MjU4Nzg5MDYsImRldmljZUxvbiI6LTc5LjM3OTk5NzI1MzQxNzk3LCJwcmVmZXJyZWRMYW5ndWFnZSI6ImVuIiwiZGV2aWNlVHlwZSI6IndlYiIsImRldmljZVZlcnNpb24iOiIxMjIuMC4wIiwiZGV2aWNlTWFrZSI6ImNocm9tZSIsImRldmljZU1vZGVsIjoid2ViIiwiYXBwTmFtZSI6IndlYiIsImFwcFZlcnNpb24iOiI5LjIwLjAtODkyNTgyOTAyNjQ4Mzg1MTVlMjY0ZjViMDUxYjdjMTYwMmE1ODQ4MiIsImNsaWVudElEIjoiNzNkOTYwMDEtZDdkMC00YzVlLWFmZmMtNDY3ZGExOThkYWNiIiwiY21BdWRpZW5jZUlEIjoiIiwiaXNDbGllbnRETlQiOmZhbHNlLCJ1c2VySUQiOiIiLCJsb2dMZXZlbCI6IkRFRkFVTFQiLCJ0aW1lWm9uZSI6IkFtZXJpY2EvVG9yb250byIsInNlcnZlclNpZGVBZHMiOmZhbHNlLCJlMmVCZWFjb25zIjpmYWxzZSwiZmVhdHVyZXMiOnsibXVsdGlQb2RBZHMiOnsiY29ob3J0IjoiIiwiZW5hYmxlZCI6dHJ1ZX0sInNlYXJjaEFQSSI6eyJxdWVyeVZlcnNpb24iOiJoeWJyaWQifSwic3RpdGNoZXJBZFNlc3Npb25FdmVudCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJEYXNoTmciOnsiaml0UGFjayI6InJlcGFja0ppdCxkZWNyeXB0In0sInN0aXRjaGVySGxzTmciOnsiZGVtdXhlZEF1ZGlvIjoiaml0In0sInN0aXRjaGVySGxzTmdWbGwiOnsiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVySGxzTmdWb2QiOnsiZW5hYmxlZCI6dHJ1ZX19LCJmbXNQYXJhbXMiOnsiZndWY0lEMiI6IjczZDk2MDAxLWQ3ZDAtNGM1ZS1hZmZjLTQ2N2RhMTk4ZGFjYiIsImZ3VmNJRDJDb3BwYSI6IjczZDk2MDAxLWQ3ZDAtNGM1ZS1hZmZjLTQ2N2RhMTk4ZGFjYiIsImN1c3RvbVBhcmFtcyI6eyJmbXNfbGl2ZXJhbXBfaWRsIjoiIiwiZm1zX2VtYWlsaGFzaCI6IiIsImZtc19zdWJzY3JpYmVyaWQiOiIiLCJmbXNfaWZhIjoiIiwiZm1zX2lkZnYiOiIiLCJmbXNfdXNlcmlkIjoiNzNkOTYwMDEtZDdkMC00YzVlLWFmZmMtNDY3ZGExOThkYWNiIiwiZm1zX3ZjaWQydHlwZSI6InVzZXJpZCIsImZtc19yYW1wX2lkIjoiIiwiZm1zX2hoX3JhbXBfaWQiOiIiLCJmbXNfYmlkaWR0eXBlIjoiMTA0NSwxMDM1LDEwMTUiLCJfZndfM1BfVUlEIjoiSURMOkFub08ycjluenNieFpOWDh3QjBJZjRYVVBMVktfbzZXakR4N0N6QW1JZ1hPWjVUMjVFZERWRFEyMXJ5Xzdpck5WSDFYcnBQM1hFd2dtVm91MV9YVnJZa3pwWWZfN2xBMExLcTBIbzJ1QWxjY01Ha3hOU2I1cWF1dXNvLUhIbUdhenVoSS1GTjdfaTdaU25zbFVMMHZ0OElQeGJZMUpkSUlLRWVYTWM2V1ZMb1kyYWZzZmQzYWVaQmFNTHg1OTdYZzQ5ZWVBMUZKTmF3NzhGbVY0NnM0Q0t0QXJnSE5UUVotWnlDamhpM0RDY0xpTERKSTQxWlcwRUV4NS1NRGI4OXN6UFNCSTJadDJvYm5mMnlndEJuSThZUzRudkFwTHBLdEpNMXBmbHNqdENKQlpWaVVPTXFEalNMUG01UEl1RUgxNl9LR0VTQ0xYQUF0RlRrV2ZiUERhTkpIVFRwSVNGblRqbFVyMnJBU3pBLGNvbm5lY3RpZDpWYkRhSEJMUDRtZDJhVWlZUU1sdG9LdDFrVmZDci1CMU0yaEZDTzAyaXZlZUpyNklaazNjcGNsa3dsbU5ObVo3MWF4QkZGNGh2U19kQXZwcEhKZmFVdyxVSUQyOkE0QUFBRk5BaUw3TnBYTnI2bndvX3NCbl9xLWxxRWM1WmY5ajZFdGhMeUxCTGY1dHIzNHBLMEExc2FZaVcyNWkzYjdPaS1fQS1mTTNEM01SNURsNXJfYldidGtVNnJLbWRBcms1ZGZ4ck1vQTMzZnRSUlNUcWw0cmp3T3pzSmtGTGM0eVoxcDdCZGhaSjUxODNQZ19GRVBqOGduTmhhV2t1Y1pEdGtIaFhORFVlbWdVWm05V3BaVjFOZUNyTk5pVURvLVQyZks0VGdNYzRxNzRsMjNiN0Z0dnpnIiwiZm1zX3J1bGVpZCI6IjEwMDAwLDEwMDA5In19LCJzZXNzaW9uU3RhcnRUaW1lIjoxNzk4NDM5MTA0NzQ4LCJpc3MiOiJib290LnBsdXRvLnR2Iiwic3ViIjoicHJpOnYxOnBsdXRvOmRldmljZXM6Q0E6TnpOa09UWXdNREV0WkRka01DMDBZelZsTFdGbVptTXRORFkzWkdFeE9UaGtZV05pIiwiYXVkIjoiKi5wbHV0by50diIsImV4cCI6MTc5ODUyNTUwNCwiaWF0IjoxNzk4NDM5MTA0LCJqdGkiOiIzZGQ5MzRiNy00YTg5LTQxODktOGEzZS1mODkxNDA5OTIzMWMifQ.jlqktZczjXktMVB2N2yJEskXCLIaZ9KXYqD0E9aMYWg&includeExtendedEvents=true",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://jmp2.uk/plu-69a164f76c0414a7ec68de54.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/69a164f76c0414a7ec68de54/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6ImZhMGM2ZTMxLTUwYTItNGFlZS1iOGJkLThiZjYxNjM3NWU0OSIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiI4NzMzZmMxOS0wMjNjLTExZjItYTE5ZC0xNjg2YTg3NjcxNTAiLCJjbGllbnRJUCI6IjE4NS42LjguMiIsImNpdHkiOiJTdG9ja2hvbG0iLCJwb3N0YWxDb2RlIjoiMTExIDQ0IiwiY291bnRyeSI6IlNFIiwiZG1hIjowLCJhY3RpdmVSZWdpb24iOiJTRSIsImRldmljZUxhdCI6NTkuMzMwMDAxODMxMDU0NjksImRldmljZUxvbiI6MTguMDY5OTk5Njk0ODI0MjIsInByZWZlcnJlZExhbmd1YWdlIjoiZW4iLCJkZXZpY2VUeXBlIjoid2ViIiwiZGV2aWNlVmVyc2lvbiI6IjEyMi4wLjAiLCJkZXZpY2VNYWtlIjoiY2hyb21lIiwiZGV2aWNlTW9kZWwiOiJ3ZWIiLCJhcHBOYW1lIjoid2ViIiwiYXBwVmVyc2lvbiI6IjkuMjAuMC04OTI1ODI5MDI2NDgzODUxNWUyNjRmNWIwNTFiN2MxNjAyYTU4NDgyIiwiY2xpZW50SUQiOiI0MzMyOWZkZi1hYTEyLTQ4YmUtOTMyMC05M2I5MjJkOGQ5MGYiLCJjbUF1ZGllbmNlSUQiOiIiLCJpc0NsaWVudEROVCI6ZmFsc2UsInVzZXJJRCI6IiIsImxvZ0xldmVsIjoiREVGQVVMVCIsInRpbWVab25lIjoiRXVyb3BlL1N0b2NraG9sbSIsInNlcnZlclNpZGVBZHMiOmZhbHNlLCJlMmVCZWFjb25zIjpmYWxzZSwiZmVhdHVyZXMiOnsibXVsdGlQb2RBZHMiOnsiY29ob3J0IjoiIiwiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVyQWRTZXNzaW9uRXZlbnQiOnsiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVyRGFzaE5nIjp7ImppdFBhY2siOiJyZXBhY2tKaXQsZGVjcnlwdCJ9LCJzdGl0Y2hlckhsc05nIjp7ImRlbXV4ZWRBdWRpbyI6ImppdCJ9LCJzdGl0Y2hlckhsc05nVmxsIjp7ImVuYWJsZWQiOnRydWV9LCJzdGl0Y2hlckhsc05nVm9kIjp7ImVuYWJsZWQiOnRydWV9fSwiZm1zUGFyYW1zIjp7ImZ3VmNJRDIiOiI0MzMyOWZkZi1hYTEyLTQ4YmUtOTMyMC05M2I5MjJkOGQ5MGYiLCJmd1ZjSUQyQ29wcGEiOiI0MzMyOWZkZi1hYTEyLTQ4YmUtOTMyMC05M2I5MjJkOGQ5MGYiLCJjdXN0b21QYXJhbXMiOnsiZm1zX2xpdmVyYW1wX2lkbCI6IiIsImZtc19lbWFpbGhhc2giOiIiLCJmbXNfc3Vic2NyaWJlcmlkIjoiIiwiZm1zX2lmYSI6IiIsImZtc19pZGZ2IjoiIiwiZm1zX3VzZXJpZCI6IjQzMzI5ZmRmLWFhMTItNDhiZS05MzIwLTkzYjkyMmQ4ZDkwZiIsImZtc192Y2lkMnR5cGUiOiJ1c2VyaWQiLCJmbXNfcmFtcF9pZCI6IiIsImZtc19oaF9yYW1wX2lkIjoiIiwiZm1zX2JpZGlkdHlwZSI6IiIsIl9md18zUF9VSUQiOiIiLCJmbXNfcnVsZWlkIjoiMTAwMTQsMTAwMjEsMTAwMjMsMTAwMjUsMTAwMDksMTAwMTYsMTAwMTUsMTAwMjAsMTAwMjIsMTAwMDAsMTAwMTMifX0sInNlc3Npb25TdGFydFRpbWUiOjE3OTg0MDY5MzkxNTMsImlzcyI6ImJvb3QucGx1dG8udHYiLCJzdWIiOiJwcmk6djE6cGx1dG86ZGV2aWNlczpTRTpORE16TWpsbVpHWXRZV0V4TWkwME9HSmxMVGt6TWpBdE9UTmlPVEl5WkRoa09UQm0iLCJhdWQiOiIqLnBsdXRvLnR2IiwiZXhwIjoxNzk4NDkzMzM5LCJpYXQiOjE3OTg0MDY5MzksImp0aSI6IjY4NDg1YTIxLTE0ODMtNDg3MS05MDNjLWQ5OWMzYTViNGUzNyJ9.1gKs2WjubBkQxbzr-effmcYHr4DXRSnr2p0sVuSgSZM&includeExtendedEvents=true",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://jmp2.uk/plu-69dd5d7bfcb9bf5e3063cb16.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/69dd5d7bfcb9bf5e3063cb16/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6ImZhMGM2ZTMxLTUwYTItNGFlZS1iOGJkLThiZjYxNjM3NWU0OSIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiI2ZDFiNjNmMy0wMjg3LTExZjItOTcwNi1jZTY5YzViYzMxZDIiLCJjbGllbnRJUCI6IjE5Mi4yMDYuMTUxLjEzMSIsImNpdHkiOiJUb3JvbnRvIiwicG9zdGFsQ29kZSI6Im01diAwczgiLCJjb3VudHJ5IjoiQ0EiLCJkbWEiOjAsImFjdGl2ZVJlZ2lvbiI6IkNBIiwiZGV2aWNlTGF0Ijo0My42NTAwMDE1MjU4Nzg5MDYsImRldmljZUxvbiI6LTc5LjM3OTk5NzI1MzQxNzk3LCJwcmVmZXJyZWRMYW5ndWFnZSI6ImVuIiwiZGV2aWNlVHlwZSI6IndlYiIsImRldmljZVZlcnNpb24iOiIxMjIuMC4wIiwiZGV2aWNlTWFrZSI6ImNocm9tZSIsImRldmljZU1vZGVsIjoid2ViIiwiYXBwTmFtZSI6IndlYiIsImFwcFZlcnNpb24iOiI5LjIwLjAtODkyNTgyOTAyNjQ4Mzg1MTVlMjY0ZjViMDUxYjdjMTYwMmE1ODQ4MiIsImNsaWVudElEIjoiODU0ZTg4Y2EtMmM2MC00NTY4LWE0NGMtZmFkZjI3YjYwYTNhIiwiY21BdWRpZW5jZUlEIjoiIiwiaXNDbGllbnRETlQiOmZhbHNlLCJ1c2VySUQiOiIiLCJsb2dMZXZlbCI6IkRFRkFVTFQiLCJ0aW1lWm9uZSI6IkFtZXJpY2EvVG9yb250byIsInNlcnZlclNpZGVBZHMiOmZhbHNlLCJlMmVCZWFjb25zIjpmYWxzZSwiZmVhdHVyZXMiOnsibXVsdGlQb2RBZHMiOnsiY29ob3J0IjoiIiwiZW5hYmxlZCI6dHJ1ZX0sInNlYXJjaEFQSSI6eyJxdWVyeVZlcnNpb24iOiJoeWJyaWQifSwic3RpdGNoZXJBZFNlc3Npb25FdmVudCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJEYXNoTmciOnsiaml0UGFjayI6InJlcGFja0ppdCxkZWNyeXB0In0sInN0aXRjaGVySGxzTmciOnsiZGVtdXhlZEF1ZGlvIjoiaml0In0sInN0aXRjaGVySGxzTmdWbGwiOnsiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVySGxzTmdWb2QiOnsiZW5hYmxlZCI6dHJ1ZX19LCJmbXNQYXJhbXMiOnsiZndWY0lEMiI6Ijg1NGU4OGNhLTJjNjAtNDU2OC1hNDRjLWZhZGYyN2I2MGEzYSIsImZ3VmNJRDJDb3BwYSI6Ijg1NGU4OGNhLTJjNjAtNDU2OC1hNDRjLWZhZGYyN2I2MGEzYSIsImN1c3RvbVBhcmFtcyI6eyJmbXNfbGl2ZXJhbXBfaWRsIjoiIiwiZm1zX2VtYWlsaGFzaCI6IiIsImZtc19zdWJzY3JpYmVyaWQiOiIiLCJmbXNfaWZhIjoiIiwiZm1zX2lkZnYiOiIiLCJmbXNfdXNlcmlkIjoiODU0ZTg4Y2EtMmM2MC00NTY4LWE0NGMtZmFkZjI3YjYwYTNhIiwiZm1zX3ZjaWQydHlwZSI6InVzZXJpZCIsImZtc19yYW1wX2lkIjoiIiwiZm1zX2hoX3JhbXBfaWQiOiIiLCJmbXNfYmlkaWR0eXBlIjoiMTA0NSwxMDM1LDEwMTUiLCJfZndfM1BfVUlEIjoiSURMOkFub08ycjluenNieFpOWDh3QjBJZjRYVVBMVktfbzZXakR4N0N6QW1JZ1hPWjVUMjVFZERWRFEyMXJ5Xzdpck5WSDFYcnBQM1hFd2dtVm91MV9YVnJZa3pwWWZfN2xBMExLcTBIbzJ1QWxjY01Ha3hOU2I1cWF1dXNvLUhIbUdhenVoSS1GTjdfaTdaU25zbFVMMHZ0OElQeGJZMUpkSUlLRWVYTWM2V1ZMb1kyYWZzZmQzYWVaQmFNTHg1OTdYZzQ5ZWVBMUZKTmF3NzhGbVY0NnM0Q0t0QXJnSE5UUVotWnlDamhpM0RDY0xpTERKSTQxWlcwRUV4NS1NRGI4OXN6UFNCSTJadDJvYm5mMnlndEJuSThZUzRudkFwTHBLdEpNMXBmbHNqdENKQlpWaVVPTXFEalNMUG01UEl1RUgxNl9LR0VTQ0xYQUF0RlRrV2ZiUERhTkpIVFRwSVNGblRqbFVyMnJBU3pBLGNvbm5lY3RpZDpWYkRhSEJMUDRtZDJhVWlZUU1sdG9LdDFrVmZDci1CMU0yaEZDTzAyaXZlZUpyNklaazNjcGNsa3dsbU5ObVo3MWF4QkZGNGh2U19kQXZwcEhKZmFVdyxVSUQyOkE0QUFBRk5BaUw3TnBYTnI2bndvX3NCbl9xLWxxRWM1WmY5ajZFdGhMeUxCTGY1dHIzNHBLMEExc2FZaVcyNWkzYjdPaS1fQS1mTTNEM01SNURsNXJfYldidGtVNnJLbWRBcms1ZGZ4ck1vQTMzZnRSUlNUcWw0cmp3T3pzSmtGTGM0eVoxcDdCZGhaSjUxODNQZ19GRVBqOGduTmhhV2t1Y1pEdGtIaFhORFVlbWdVWm05V3BaVjFOZUNyTk5pVURvLVQyZks0VGdNYzRxNzRsMjNiN0Z0dnpnIiwiZm1zX3J1bGVpZCI6IjEwMDAwLDEwMDA5In19LCJzZXNzaW9uU3RhcnRUaW1lIjoxNzk4NDM5MTA3NjI1LCJpc3MiOiJib290LnBsdXRvLnR2Iiwic3ViIjoicHJpOnYxOnBsdXRvOmRldmljZXM6Q0E6T0RVMFpUZzRZMkV0TW1NMk1DMDBOVFk0TFdFME5HTXRabUZrWmpJM1lqWXdZVE5oIiwiYXVkIjoiKi5wbHV0by50diIsImV4cCI6MTc5ODUyNTUwNywiaWF0IjoxNzk4NDM5MTA3LCJqdGkiOiIxZWI3YmNiYi00ZDZmLTQwMzAtYmVmMy1mYmRiNzc4NWJjYjkifQ.4m7xs1pSWmpYrEggDAzQH6x6DbHxRtUXmQ88ii2h3Sk&includeExtendedEvents=true",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://linear-888.frequency.stream/dist/xumo/888/hls/master/playlist.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://linear-888.frequency.stream/dist/xumo/888/hls/master/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://live.skystream.in/live/vbcthdpza/index.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://live.skystream.in/live/vbcthdpza/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://live.we2live.in/dheerantv/dheerantv/playlist.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://live.we2live.in/dheerantv/dheerantv/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://livelegitpro.in/hls2/newstime/index.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://livelegitpro.in/hls2/newstime/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://livetv.tarangplus.in/alankar-origin/live/playlist.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://livetv.tarangplus.in/alankar-origin/live/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://livingindiaottlive.akamaized.net/livingindia/index.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://livingindiaottlive.akamaized.net/livingindia/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://mcncdndigital.com/WorldPunjabiTV/livestream/playlist.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://mcncdndigital.com/WorldPunjabiTV/livestream/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://mediaserver.abnvideos.com/streams/abnsat.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://mediaserver.abnvideos.com/streams/abnsat.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://mumbai-edge.smartplaytv.in/AdhyatmTV/index.m3u8",
    "verified_count": 1,
    "score": 32.28,
    "verified_streams": [
      {
        "url": "https://mumbai-edge.smartplaytv.in/AdhyatmTV/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://mumbai-edge.smartplaytv.in/AnjaliTV/index.m3u8",
    "verified_count": 1,
    "score": 32.28,
    "verified_streams": [
      {
        "url": "https://mumbai-edge.smartplaytv.in/AnjaliTV/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://mumt04.tangotv.in/m18aqlK4GOLDMINEMOVIES/index.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://mumt04.tangotv.in/m18aqlK4GOLDMINEMOVIES/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://mumt04.tangotv.in/m18aqlK4SVBCTELUGU/index.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://mumt04.tangotv.in/m18aqlK4SVBCTELUGU/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://mumt05.tangotv.in/87NeALx2GYANDARSHAN/index.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://mumt05.tangotv.in/87NeALx2GYANDARSHAN/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://mumt06.tangotv.in/qYyB8fXVREPUBLICBHARAT/index.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://mumt06.tangotv.in/qYyB8fXVREPUBLICBHARAT/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://origin.dpsgo.com/ssai/event/f4TrySe8SoiGF8Lu3EIq1g/master.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://dai.google.com/linear/hls/pa/event/f4TrySe8SoiGF8Lu3EIq1g/stream/6cfc9987-63d1-4151-bf5a-f31fa745e370:MRN2/master.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://raw.githubusercontent.com/Free-TV/IPTV/master/playlist.m3u8",
    "verified_count": 2,
    "score": 66.04,
    "verified_streams": [
      {
        "url": "https://albportal.net/albkanalemusic.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      },
      {
        "url": "https://live1.mediadesk.al/cnatvlive.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://raw.githubusercontent.com/iptv-org/iptv/master/streams/bd.m3u",
    "verified_count": 2,
    "score": 63.23,
    "verified_streams": [
      {
        "url": "https://app.ncare.live/c3VydmVyX8RpbEU9Mi8xNy8yMDE0GIDU6RgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcGVMZEJCTEFWeVN3PTOmdFsaWRtaW51aiPhnPTI2/anandatv.stream/live-orgin/anandatv.stream/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      },
      {
        "url": "https://boishakhi.sonarbanglatv.com/boishakhi/boishakhitv/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://raw.githubusercontent.com/iptv-org/iptv/master/streams/in.m3u",
    "verified_count": 5,
    "score": 99.99,
    "verified_streams": [
      {
        "url": "https://mumbai-edge.smartplaytv.in/6TVTelugu/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      },
      {
        "url": "https://yuppparoriglin.akamaized.net/181224/smil:6tv.smil/playlist.m3u8?hdnts=st=1735898689~exp=1835898688~acl=*~hmac=f5fe24724fe05481e3841f9eb5ab8efdee0a3dd83645ae9dcf45703f525bab7b",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      },
      {
        "url": "https://cdn.pishow.tv/ott/live/1257/master.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      },
      {
        "url": "https://fta.ektv.in/live/771/master.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      },
      {
        "url": "https://mumbai-edge.smartplaytv.in/7SMusic/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://rtvelivestream.rtve.es/rtvesec/24h/24h_main_dvr.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://rtvelivestream.rtve.es/rtvesec/24h/24h_main_dvr.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://samitaorigin.tangotv.in/APNAPUNJAB/SAMITAORIGIN/index.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://samitaorigin.tangotv.in/APNAPUNJAB/SAMITAORIGIN/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://samsungau-rialtosamsungaustralia-al2rg.amagi.tv/playlist/samsungau-rialtosamsungaustralia/playlist.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://samsungau-rialtosamsungaustralia-al2rg.amagi.tv/playlist/samsungau-rialtosamsungaustralia/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://server.thelegitpro.in/kalingatv/kalingatv/index.m3u8",
    "verified_count": 1,
    "score": 32.5,
    "verified_streams": [
      {
        "url": "https://server.thelegitpro.in/kalingatv/kalingatv/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://server.zillarbarta.com/zbbhakti/index.m3u8",
    "verified_count": 1,
    "score": 12.79,
    "verified_streams": [
      {
        "url": "https://server.zillarbarta.com/zbbhakti/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://server.zillarbarta.com/zbcatun/video.m3u8",
    "verified_count": 1,
    "score": 12.79,
    "verified_streams": [
      {
        "url": "https://server.zillarbarta.com/zbcatun/video.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://ssai.aniview.com/api/v1/hls/stream.m3u8?AVS_SSAIID=67c0c39764ad6f7dab07aa0b&AV_APPNAME=[ADS.APP_NAME",
    "verified_count": 1,
    "score": 33.26,
    "verified_streams": [
      {
        "url": "https://ssai.aniview.com/api/v1/hls/stream.m3u8?AVS_SSAIID=67c0c39764ad6f7dab07aa0b&AV_APPNAME=[ADS.APP_NAME",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://stream.diyatvinc.com/diya.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://stream.diyatvinc.com/diya.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://stream.ottlive.co.in/aajkikhabar/index.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://stream.ottlive.co.in/aajkikhabar/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://stream.ottlive.co.in/aryatvtamil/index.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://stream.ottlive.co.in/aryatvtamil/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://stream.ottlive.co.in/rplusgold/index.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://stream.ottlive.co.in/rplusgold/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://streams.tangotv.in/REPUBLICBHARAT/ORIGIN/index.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://streams.tangotv.in/REPUBLICBHARAT/ORIGIN/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://streams.tangotv.in/SHEMAROOTV/ORIGIN/index.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://streams.tangotv.in/SHEMAROOTV/ORIGIN/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://toffeelive.com/en",
    "verified_count": 1,
    "score": 27.03,
    "verified_streams": [
      {
        "url": "https://assets-prod.services.toffeelive.com/toffee/images/230f45cf-22a3-4f5b-b923-a7b28e41a5da.jpeg",
        "kind": "media",
        "reason": "verified_media_bytes"
      }
    ]
  },
  {
    "url": "https://vglivessai.akamaized.net/sg/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/7c8ab820-a4ad-4c48-b326-2d7bc6639cef/index.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://vglivessai.akamaized.net/sg/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/7c8ab820-a4ad-4c48-b326-2d7bc6639cef/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://vglivessai.akamaized.net/sg/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/e5dcc9dc-3a33-4b19-a361-5a5b3aa022f7/index.m3u8",
    "verified_count": 1,
    "score": 33.26,
    "verified_streams": [
      {
        "url": "https://vglivessai.akamaized.net/sg/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/e5dcc9dc-3a33-4b19-a361-5a5b3aa022f7/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://www.cloudflare-terms-of-service-abuse.com/stream.ts",
    "verified_count": 1,
    "score": 33.3,
    "verified_streams": [
      {
        "url": "https://www.cloudflare-terms-of-service-abuse.com/stream.ts",
        "kind": "ts",
        "reason": "verified_mpeg_ts"
      }
    ]
  },
  {
    "url": "https://yuppnimrestreammum.akamaized.net/181224/smil:aradanatv.smil/playlist.m3u8?hdnts=st=1735898689~exp=1835898688~acl=*~hmac=f5fe24724fe05481e3841f9eb5ab8efdee0a3dd83645ae9dcf45703f525bab7b",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://yuppnimrestreammum.akamaized.net/181224/smil:aradanatv.smil/playlist.m3u8?hdnts=st=1735898689~exp=1835898688~acl=*~hmac=f5fe24724fe05481e3841f9eb5ab8efdee0a3dd83645ae9dcf45703f525bab7b",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  }
]

SYNTHESIZED_DOMAIN_HEADERS: Dict[str, Dict[str, str]] = {
  "aynaott.com": {
    "Referer": "https://aynaott.com/",
    "Origin": "https://aynaott.com"
  },
  "jagobd.com": {
    "Referer": "https://www.jagobd.com/",
    "Origin": "https://www.jagobd.com"
  },
  "toffeelive.com": {
    "Referer": "https://toffeelive.com/",
    "Origin": "https://toffeelive.com"
  },
  "bioscopelive.com": {
    "Referer": "https://www.bioscopelive.com/",
    "Origin": "https://www.bioscopelive.com"
  },
  "bongobd.com": {
    "Referer": "https://bongobd.com/",
    "Origin": "https://bongobd.com"
  },
  "tsports.com": {
    "Referer": "https://www.tsports.com/",
    "Origin": "https://www.tsports.com"
  },
  "rabbitholebd.com": {
    "Referer": "https://www.rabbitholebd.com/",
    "Origin": "https://www.rabbitholebd.com"
  }
}

def get_synthesized_endpoints() -> List[str]:
    return list(SYNTHESIZED_VERIFIED_ENDPOINTS)

def get_synthesized_endpoint_details() -> List[Dict[str, Any]]:
    return [dict(item) for item in SYNTHESIZED_ENDPOINT_DETAILS]
