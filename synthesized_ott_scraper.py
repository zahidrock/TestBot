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
    "https://183.giatvcdn.com/giatvplayout7/giatv-212241/playlist.m3u8",
    "https://37ed58e7.wurl.com/master/f36d25e7e52f1ba8d7e56eb859c636563214f541/Vml6aW9fTVNHU3BvcnRzWm9uZV9ITFM/playlist.m3u8",
    "https://5c7b683162943.streamlock.net/live/ngrp:bahrainsportstwo_all/playlist.m3u8",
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
    "score": 31.64,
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
    "score": 33.32,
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
    "score": 33.28,
    "verified_streams": [
      {
        "url": "http://23.237.104.27:8080/USA_DISCOVERY/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "http://85.237.89.160:9590/usa-s/ESPN-HD/index.m3u8",
    "verified_count": 1,
    "score": 33.3,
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
    "score": 30.68,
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
    "score": 31.12,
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
    "score": 33.01,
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
    "url": "https://183.giatvcdn.com/giatvplayout7/giatv-212241/playlist.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://183.giatvcdn.com/giatvplayout7/giatv-212241/playlist.m3u8",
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
    "url": "https://5c7b683162943.streamlock.net/live/ngrp:bahrainsportstwo_all/playlist.m3u8",
    "verified_count": 1,
    "score": 33.31,
    "verified_streams": [
      {
        "url": "https://5c7b683162943.streamlock.net/live/ngrp:bahrainsportstwo_all/playlist.m3u8",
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
    "score": 33.14,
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
    "score": 31.82,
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
    "score": 31.82,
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
    "score": 33.01,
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
    "score": 31.41,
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
    "score": 33.04,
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
    "score": 33.04,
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
    "score": 33.04,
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
    "score": 33.04,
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
    "score": 33.04,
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
    "score": 33.04,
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
    "score": 29.41,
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
    "score": 32.67,
    "verified_streams": [
      {
        "url": "https://d2lk5u59tns74c.cloudfront.net/out/v1/218f9e64bdce42369500e93cff50572f/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d2lk5u59tns74c.cloudfront.net/out/v1/40f46fa036df45ee9d28b6eda42eb27c/index.m3u8",
    "verified_count": 1,
    "score": 10.0,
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
    "score": 31.99,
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
    "score": 10.0,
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
    "score": 31.99,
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
    "score": 31.41,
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
    "score": 31.82,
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
    "score": 25.33,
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
    "score": 10.0,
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
    "score": 29.41,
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
    "score": 32.67,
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
    "score": 31.41,
    "verified_streams": [
      {
        "url": "https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/a3e6a5fec4354ec4ae0ca5ed539ff641/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://da86m1sqpm3o0.cloudfront.net/28072023/smil:starasianet.smil/chunklist_b1928000.m3u8",
    "verified_count": 1,
    "score": 33.31,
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
    "score": 33.31,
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
    "score": 33.31,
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
    "score": 97.17,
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
        "url": "http://edge02.cdn.omxx.net/live/ar/dz/xx/algerian_4kids/index.m3u8",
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
    "score": 99.97,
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
    "score": 95.04,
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
    "verified_count": 3,
    "score": 99.97,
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
        "url": "https://7xshreeshyam.akamaized.net/7XPunjabi/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://iptv-org.github.io/iptv/index.m3u",
    "verified_count": 5,
    "score": 99.92,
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
    "score": 99.97,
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
    "score": 32.81,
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
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/5dbfedccc563080009b60f4a/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6IjJkYTQyZmUwLTQ4ZmEtNGMyMy04YmI2LTZjMzczMWFlNzljOSIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiJhY2M3NzRlNi0wMTcyLTExZjItOTVkNC1kMmE0YTZiNGU2MzciLCJjbGllbnRJUCI6Ijg0LjE3LjUwLjE3MyIsImNpdHkiOiJMb25kb24iLCJwb3N0YWxDb2RlIjoiZWMybiAzYXIiLCJjb3VudHJ5IjoiR0IiLCJkbWEiOjAsImFjdGl2ZVJlZ2lvbiI6IkdCIiwiZGV2aWNlTGF0Ijo1MS41MDk5OTgzMjE1MzMyLCJkZXZpY2VMb24iOi0wLjA3OTk5OTk5ODIxMTg2MDY2LCJwcmVmZXJyZWRMYW5ndWFnZSI6ImVuIiwiZGV2aWNlVHlwZSI6IndlYiIsImRldmljZVZlcnNpb24iOiIxMjIuMC4wIiwiZGV2aWNlTWFrZSI6ImNocm9tZSIsImRldmljZU1vZGVsIjoid2ViIiwiYXBwTmFtZSI6IndlYiIsImFwcFZlcnNpb24iOiI5LjIwLjAtODkyNTgyOTAyNjQ4Mzg1MTVlMjY0ZjViMDUxYjdjMTYwMmE1ODQ4MiIsImNsaWVudElEIjoiMDNjNjFkMTMtOGVkYi00NzhmLWEwZDQtOTQ3ODM4Zjg0MTcxIiwiY21BdWRpZW5jZUlEIjoiIiwiaXNDbGllbnRETlQiOmZhbHNlLCJ1c2VySUQiOiIiLCJsb2dMZXZlbCI6IkRFRkFVTFQiLCJ0aW1lWm9uZSI6IkV1cm9wZS9Mb25kb24iLCJzZXJ2ZXJTaWRlQWRzIjpmYWxzZSwiZTJlQmVhY29ucyI6ZmFsc2UsImZlYXR1cmVzIjp7Im11bHRpUG9kQWRzIjp7ImNvaG9ydCI6IiIsImVuYWJsZWQiOnRydWV9LCJzdGl0Y2hlckFkU2Vzc2lvbkV2ZW50Ijp7ImVuYWJsZWQiOnRydWV9LCJzdGl0Y2hlckRhc2hOZyI6eyJqaXRQYWNrIjoicmVwYWNrSml0LGRlY3J5cHQifSwic3RpdGNoZXJIbHNOZyI6eyJkZW11eGVkQXVkaW8iOiJqaXQifSwic3RpdGNoZXJIbHNOZ1ZsbCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJIbHNOZ1ZvZCI6eyJlbmFibGVkIjp0cnVlfX0sImZtc1BhcmFtcyI6eyJmd1ZjSUQyIjoiMDNjNjFkMTMtOGVkYi00NzhmLWEwZDQtOTQ3ODM4Zjg0MTcxIiwiZndWY0lEMkNvcHBhIjoiMDNjNjFkMTMtOGVkYi00NzhmLWEwZDQtOTQ3ODM4Zjg0MTcxIiwiY3VzdG9tUGFyYW1zIjp7ImZtc19saXZlcmFtcF9pZGwiOiIiLCJmbXNfZW1haWxoYXNoIjoiIiwiZm1zX3N1YnNjcmliZXJpZCI6IiIsImZtc19pZmEiOiIiLCJmbXNfaWRmdiI6IiIsImZtc191c2VyaWQiOiIwM2M2MWQxMy04ZWRiLTQ3OGYtYTBkNC05NDc4MzhmODQxNzEiLCJmbXNfdmNpZDJ0eXBlIjoidXNlcmlkIiwiZm1zX3JhbXBfaWQiOiIiLCJmbXNfaGhfcmFtcF9pZCI6IiIsImZtc19iaWRpZHR5cGUiOiIiLCJfZndfM1BfVUlEIjoiIiwiZm1zX3J1bGVpZCI6IjEwMDAwLDEwMDA5LDEwMDEzLDEwMDE2LDEwMDIwLDEwMDE0LDEwMDE1LDEwMDIxLDEwMDIyLDEwMDIzLDEwMDI1In19LCJzZXNzaW9uU3RhcnRUaW1lIjoxNzk4MzIwMjQzODU1LCJpc3MiOiJib290LnBsdXRvLnR2Iiwic3ViIjoicHJpOnYxOnBsdXRvOmRldmljZXM6R0I6TUROak5qRmtNVE10T0dWa1lpMDBOemhtTFdFd1pEUXRPVFEzT0RNNFpqZzBNVGN4IiwiYXVkIjoiKi5wbHV0by50diIsImV4cCI6MTc5ODQwNjY0MywiaWF0IjoxNzk4MzIwMjQzLCJqdGkiOiIyYjJjYzljMC1lMmJiLTQyNDItYmM2ZC02MmVjZDVkMGU0Y2MifQ.yP-ebJoc7bbtWp935BmTc3PkQVomitkJy-R8iq1qtrc&includeExtendedEvents=true",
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
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/60dafb9a0df1ba000758d37b/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6IjJkYTQyZmUwLTQ4ZmEtNGMyMy04YmI2LTZjMzczMWFlNzljOSIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiJkNWJiNmQwMy0wMWE0LTExZjItOWI4NS1mZTdmN2NmMWM5OWMiLCJjbGllbnRJUCI6Ijg4LjI2LjI0MS4yNDgiLCJjaXR5IjoiRWl2aXNzYSIsInBvc3RhbENvZGUiOiIwNzgwMCIsImNvdW50cnkiOiJFUyIsImRtYSI6MCwiYWN0aXZlUmVnaW9uIjoiRVMiLCJkZXZpY2VMYXQiOjM4LjkwOTk5OTg0NzQxMjExLCJkZXZpY2VMb24iOjEuNDE5OTk5OTU3MDg0NjU1OCwicHJlZmVycmVkTGFuZ3VhZ2UiOiJlbiIsImRldmljZVR5cGUiOiJ3ZWIiLCJkZXZpY2VWZXJzaW9uIjoiMTIyLjAuMCIsImRldmljZU1ha2UiOiJjaHJvbWUiLCJkZXZpY2VNb2RlbCI6IndlYiIsImFwcE5hbWUiOiJ3ZWIiLCJhcHBWZXJzaW9uIjoiOS4yMC4wLTg5MjU4MjkwMjY0ODM4NTE1ZTI2NGY1YjA1MWI3YzE2MDJhNTg0ODIiLCJjbGllbnRJRCI6IjdlOWU4NGJkLTQ4ODAtNGMxMS05Yjg1LTczMmJiZDg3NzU3NCIsImNtQXVkaWVuY2VJRCI6IiIsImlzQ2xpZW50RE5UIjpmYWxzZSwidXNlcklEIjoiIiwibG9nTGV2ZWwiOiJERUZBVUxUIiwidGltZVpvbmUiOiJFdXJvcGUvTWFkcmlkIiwic2VydmVyU2lkZUFkcyI6ZmFsc2UsImUyZUJlYWNvbnMiOmZhbHNlLCJmZWF0dXJlcyI6eyJtdWx0aVBvZEFkcyI6eyJjb2hvcnQiOiIiLCJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJBZFNlc3Npb25FdmVudCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJEYXNoTmciOnsiaml0UGFjayI6InJlcGFja0ppdCxkZWNyeXB0In0sInN0aXRjaGVySGxzTmciOnsiZGVtdXhlZEF1ZGlvIjoiaml0In0sInN0aXRjaGVySGxzTmdWbGwiOnsiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVySGxzTmdWb2QiOnsiZW5hYmxlZCI6dHJ1ZX19LCJmbXNQYXJhbXMiOnsiZndWY0lEMiI6IjdlOWU4NGJkLTQ4ODAtNGMxMS05Yjg1LTczMmJiZDg3NzU3NCIsImZ3VmNJRDJDb3BwYSI6IjdlOWU4NGJkLTQ4ODAtNGMxMS05Yjg1LTczMmJiZDg3NzU3NCIsImN1c3RvbVBhcmFtcyI6eyJmbXNfbGl2ZXJhbXBfaWRsIjoiIiwiZm1zX2VtYWlsaGFzaCI6IiIsImZtc19zdWJzY3JpYmVyaWQiOiIiLCJmbXNfaWZhIjoiIiwiZm1zX2lkZnYiOiIiLCJmbXNfdXNlcmlkIjoiN2U5ZTg0YmQtNDg4MC00YzExLTliODUtNzMyYmJkODc3NTc0IiwiZm1zX3ZjaWQydHlwZSI6InVzZXJpZCIsImZtc19yYW1wX2lkIjoiIiwiZm1zX2hoX3JhbXBfaWQiOiIiLCJmbXNfYmlkaWR0eXBlIjoiIiwiX2Z3XzNQX1VJRCI6IiIsImZtc19ydWxlaWQiOiIxMDAyNSwxMDAwOSwxMDAxMywxMDAxNCwxMDAyMSwxMDAwMCwxMDAxNiwxMDAxNSwxMDAyMCwxMDAyMiwxMDAyMyJ9fSwic2Vzc2lvblN0YXJ0VGltZSI6MTc5ODM0MTc4NzQwMCwiaXNzIjoiYm9vdC5wbHV0by50diIsInN1YiI6InByaTp2MTpwbHV0bzpkZXZpY2VzOkVTOk4yVTVaVGcwWW1RdE5EZzRNQzAwWXpFeExUbGlPRFV0TnpNeVltSmtPRGMzTlRjMCIsImF1ZCI6IioucGx1dG8udHYiLCJleHAiOjE3OTg0MjgxODcsImlhdCI6MTc5ODM0MTc4NywianRpIjoiMmIzMzkzMjUtZTg2Yy00NGVmLTk5ZWMtNDZiNGQyMGYxMmVjIn0.2EM3ju11M2xVy1_Icd9PyPsC3Z3lLxvSVpL2vm6cIRk&includeExtendedEvents=true",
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
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/642abea1283aa4000805bb5b/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6IjJkYTQyZmUwLTQ4ZmEtNGMyMy04YmI2LTZjMzczMWFlNzljOSIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiI1YTEyZWVjYi0wMWJlLTExZjItYmE0Yi02ZTBmOTZjNzRkZTYiLCJjbGllbnRJUCI6IjIxNy45NC4xODQuNjYiLCJjaXR5IjoiRHJhZ2UiLCJwb3N0YWxDb2RlIjoiMjE0MjMiLCJjb3VudHJ5IjoiREUiLCJkbWEiOjAsImFjdGl2ZVJlZ2lvbiI6IkRFIiwiZGV2aWNlTGF0Ijo1My4zNjAwMDA2MTAzNTE1NiwiZGV2aWNlTG9uIjoxMC4yMjAwMDAyNjcwMjg4MDksInByZWZlcnJlZExhbmd1YWdlIjoiZW4iLCJkZXZpY2VUeXBlIjoid2ViIiwiZGV2aWNlVmVyc2lvbiI6IjEyMi4wLjAiLCJkZXZpY2VNYWtlIjoiY2hyb21lIiwiZGV2aWNlTW9kZWwiOiJ3ZWIiLCJhcHBOYW1lIjoid2ViIiwiYXBwVmVyc2lvbiI6IjkuMjAuMC04OTI1ODI5MDI2NDgzODUxNWUyNjRmNWIwNTFiN2MxNjAyYTU4NDgyIiwiY2xpZW50SUQiOiI1NTBkNWM4NS04MGE0LTQ0NzQtOTQzMS04Yjc4N2FmZGNiODciLCJjbUF1ZGllbmNlSUQiOiIiLCJpc0NsaWVudEROVCI6ZmFsc2UsInVzZXJJRCI6IiIsImxvZ0xldmVsIjoiREVGQVVMVCIsInRpbWVab25lIjoiRXVyb3BlL0JlcmxpbiIsInNlcnZlclNpZGVBZHMiOmZhbHNlLCJlMmVCZWFjb25zIjpmYWxzZSwiZmVhdHVyZXMiOnsibXVsdGlQb2RBZHMiOnsiY29ob3J0IjoiIiwiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVyRGFzaE5nIjp7ImppdFBhY2siOiJyZXBhY2tKaXQsZGVjcnlwdCJ9LCJzdGl0Y2hlckhsc05nIjp7ImRlbXV4ZWRBdWRpbyI6ImppdCJ9LCJzdGl0Y2hlckhsc05nVmxsIjp7ImVuYWJsZWQiOnRydWV9LCJzdGl0Y2hlckhsc05nVm9kIjp7ImVuYWJsZWQiOnRydWV9fSwiZm1zUGFyYW1zIjp7ImZ3VmNJRDIiOiI1NTBkNWM4NS04MGE0LTQ0NzQtOTQzMS04Yjc4N2FmZGNiODciLCJmd1ZjSUQyQ29wcGEiOiI1NTBkNWM4NS04MGE0LTQ0NzQtOTQzMS04Yjc4N2FmZGNiODciLCJjdXN0b21QYXJhbXMiOnsiZm1zX2xpdmVyYW1wX2lkbCI6IiIsImZtc19lbWFpbGhhc2giOiIiLCJmbXNfc3Vic2NyaWJlcmlkIjoiIiwiZm1zX2lmYSI6IiIsImZtc19pZGZ2IjoiIiwiZm1zX3VzZXJpZCI6IjU1MGQ1Yzg1LTgwYTQtNDQ3NC05NDMxLThiNzg3YWZkY2I4NyIsImZtc192Y2lkMnR5cGUiOiJ1c2VyaWQiLCJmbXNfcmFtcF9pZCI6IiIsImZtc19oaF9yYW1wX2lkIjoiIiwiZm1zX2JpZGlkdHlwZSI6IiIsIl9md18zUF9VSUQiOiIiLCJmbXNfcnVsZWlkIjoiMTAwMjEsMTAwMjIsMTAwMjUsMTAwMDksMTAwMTMsMTAwMjMsMTAwMDAsMTAwMTQsMTAwMTYsMTAwMTUsMTAwMjAifX0sInNlc3Npb25TdGFydFRpbWUiOjE3OTgzNTI3NDY4NTEsImlzcyI6ImJvb3QucGx1dG8udHYiLCJzdWIiOiJwcmk6djE6cGx1dG86ZGV2aWNlczpERTpOVFV3WkRWak9EVXRPREJoTkMwME5EYzBMVGswTXpFdE9HSTNPRGRoWm1SallqZzMiLCJhdWQiOiIqLnBsdXRvLnR2IiwiZXhwIjoxNzk4NDM5MTQ2LCJpYXQiOjE3OTgzNTI3NDYsImp0aSI6IjU3N2VhNjM0LTQ0NDAtNGI3NS1hMzY0LTcwZWZlMmQ5NjAwMCJ9.X8VBDBLxS0OlKuHjJcH7JsoBWNEe33D62kB69jpi8a8&includeExtendedEvents=true",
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
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/6514346fa76507000887d441/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6IjJkYTQyZmUwLTQ4ZmEtNGMyMy04YmI2LTZjMzczMWFlNzljOSIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiJhZGZhNDVkZC0wMTcyLTExZjItOGI3Zi1mZTUyMWI5OTFmZDgiLCJjbGllbnRJUCI6Ijg0LjE3LjUwLjE3MyIsImNpdHkiOiJMb25kb24iLCJwb3N0YWxDb2RlIjoiZWMybiAzYXIiLCJjb3VudHJ5IjoiR0IiLCJkbWEiOjAsImFjdGl2ZVJlZ2lvbiI6IkdCIiwiZGV2aWNlTGF0Ijo1MS41MDk5OTgzMjE1MzMyLCJkZXZpY2VMb24iOi0wLjA3OTk5OTk5ODIxMTg2MDY2LCJwcmVmZXJyZWRMYW5ndWFnZSI6ImVuIiwiZGV2aWNlVHlwZSI6IndlYiIsImRldmljZVZlcnNpb24iOiIxMjIuMC4wIiwiZGV2aWNlTWFrZSI6ImNocm9tZSIsImRldmljZU1vZGVsIjoid2ViIiwiYXBwTmFtZSI6IndlYiIsImFwcFZlcnNpb24iOiI5LjIwLjAtODkyNTgyOTAyNjQ4Mzg1MTVlMjY0ZjViMDUxYjdjMTYwMmE1ODQ4MiIsImNsaWVudElEIjoiMTUyMjA0NjgtOTJhOC00OGE1LTlhNjUtZmVkYzE5ZDcwZTRkIiwiY21BdWRpZW5jZUlEIjoiIiwiaXNDbGllbnRETlQiOmZhbHNlLCJ1c2VySUQiOiIiLCJsb2dMZXZlbCI6IkRFRkFVTFQiLCJ0aW1lWm9uZSI6IkV1cm9wZS9Mb25kb24iLCJzZXJ2ZXJTaWRlQWRzIjpmYWxzZSwiZTJlQmVhY29ucyI6ZmFsc2UsImZlYXR1cmVzIjp7Im11bHRpUG9kQWRzIjp7ImNvaG9ydCI6IiIsImVuYWJsZWQiOnRydWV9LCJzdGl0Y2hlckFkU2Vzc2lvbkV2ZW50Ijp7ImVuYWJsZWQiOnRydWV9LCJzdGl0Y2hlckRhc2hOZyI6eyJqaXRQYWNrIjoicmVwYWNrSml0LGRlY3J5cHQifSwic3RpdGNoZXJIbHNOZyI6eyJkZW11eGVkQXVkaW8iOiJqaXQifSwic3RpdGNoZXJIbHNOZ1ZsbCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJIbHNOZ1ZvZCI6eyJlbmFibGVkIjp0cnVlfX0sImZtc1BhcmFtcyI6eyJmd1ZjSUQyIjoiMTUyMjA0NjgtOTJhOC00OGE1LTlhNjUtZmVkYzE5ZDcwZTRkIiwiZndWY0lEMkNvcHBhIjoiMTUyMjA0NjgtOTJhOC00OGE1LTlhNjUtZmVkYzE5ZDcwZTRkIiwiY3VzdG9tUGFyYW1zIjp7ImZtc19saXZlcmFtcF9pZGwiOiIiLCJmbXNfZW1haWxoYXNoIjoiIiwiZm1zX3N1YnNjcmliZXJpZCI6IiIsImZtc19pZmEiOiIiLCJmbXNfaWRmdiI6IiIsImZtc191c2VyaWQiOiIxNTIyMDQ2OC05MmE4LTQ4YTUtOWE2NS1mZWRjMTlkNzBlNGQiLCJmbXNfdmNpZDJ0eXBlIjoidXNlcmlkIiwiZm1zX3JhbXBfaWQiOiIiLCJmbXNfaGhfcmFtcF9pZCI6IiIsImZtc19iaWRpZHR5cGUiOiIiLCJfZndfM1BfVUlEIjoiIiwiZm1zX3J1bGVpZCI6IjEwMDAwLDEwMDA5LDEwMDE0LDEwMDE2LDEwMDIyLDEwMDIzLDEwMDI1LDEwMDEzLDEwMDE1LDEwMDIwLDEwMDIxIn19LCJzZXNzaW9uU3RhcnRUaW1lIjoxNzk4MzIwMjQ1ODY2LCJpc3MiOiJib290LnBsdXRvLnR2Iiwic3ViIjoicHJpOnYxOnBsdXRvOmRldmljZXM6R0I6TVRVeU1qQTBOamd0T1RKaE9DMDBPR0UxTFRsaE5qVXRabVZrWXpFNVpEY3daVFJrIiwiYXVkIjoiKi5wbHV0by50diIsImV4cCI6MTc5ODQwNjY0NSwiaWF0IjoxNzk4MzIwMjQ1LCJqdGkiOiI1ZGUwYWRiNS0yZmViLTRmNDQtOGUyZi02YmEzYjZhODU5M2IifQ.D7jmPs80UlzM3EIib4wucU2HmAsDsxq8b9b1vYqQVE8&includeExtendedEvents=true",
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
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/654a4ab92c1d330008657ae5/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6IjJkYTQyZmUwLTQ4ZmEtNGMyMy04YmI2LTZjMzczMWFlNzljOSIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiI5MDYyZjA3Yy0wMWE1LTExZjItYTA1OC1lMjFlYzlhNTFmNmIiLCJjbGllbnRJUCI6IjE5Mi4zNi4yNy43IiwiY2l0eSI6IkNvcGVuaGFnZW4iLCJwb3N0YWxDb2RlIjoiMTA1MCIsImNvdW50cnkiOiJESyIsImRtYSI6MCwiYWN0aXZlUmVnaW9uIjoiREsiLCJkZXZpY2VMYXQiOjU1LjY4MDAwMDMwNTE3NTc4LCJkZXZpY2VMb24iOjEyLjU5MDAwMDE1MjU4Nzg5LCJwcmVmZXJyZWRMYW5ndWFnZSI6ImVuIiwiZGV2aWNlVHlwZSI6IndlYiIsImRldmljZVZlcnNpb24iOiIxMjIuMC4wIiwiZGV2aWNlTWFrZSI6ImNocm9tZSIsImRldmljZU1vZGVsIjoid2ViIiwiYXBwTmFtZSI6IndlYiIsImFwcFZlcnNpb24iOiI5LjIwLjAtODkyNTgyOTAyNjQ4Mzg1MTVlMjY0ZjViMDUxYjdjMTYwMmE1ODQ4MiIsImNsaWVudElEIjoiYTUzOTFhNDUtMDA0ZS00ZjQzLTg4MWEtZjhjMWRlMTQ3ZDUxIiwiY21BdWRpZW5jZUlEIjoiIiwiaXNDbGllbnRETlQiOmZhbHNlLCJ1c2VySUQiOiIiLCJsb2dMZXZlbCI6IkRFRkFVTFQiLCJ0aW1lWm9uZSI6IkV1cm9wZS9Db3BlbmhhZ2VuIiwic2VydmVyU2lkZUFkcyI6ZmFsc2UsImUyZUJlYWNvbnMiOmZhbHNlLCJmZWF0dXJlcyI6eyJtdWx0aVBvZEFkcyI6eyJjb2hvcnQiOiIiLCJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJBZFNlc3Npb25FdmVudCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJEYXNoTmciOnsiaml0UGFjayI6InJlcGFja0ppdCxkZWNyeXB0In0sInN0aXRjaGVySGxzTmciOnsiZGVtdXhlZEF1ZGlvIjoiaml0In0sInN0aXRjaGVySGxzTmdWbGwiOnsiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVySGxzTmdWb2QiOnsiZW5hYmxlZCI6dHJ1ZX19LCJmbXNQYXJhbXMiOnsiZndWY0lEMiI6ImE1MzkxYTQ1LTAwNGUtNGY0My04ODFhLWY4YzFkZTE0N2Q1MSIsImZ3VmNJRDJDb3BwYSI6ImE1MzkxYTQ1LTAwNGUtNGY0My04ODFhLWY4YzFkZTE0N2Q1MSIsImN1c3RvbVBhcmFtcyI6eyJmbXNfbGl2ZXJhbXBfaWRsIjoiIiwiZm1zX2VtYWlsaGFzaCI6IiIsImZtc19zdWJzY3JpYmVyaWQiOiIiLCJmbXNfaWZhIjoiIiwiZm1zX2lkZnYiOiIiLCJmbXNfdXNlcmlkIjoiYTUzOTFhNDUtMDA0ZS00ZjQzLTg4MWEtZjhjMWRlMTQ3ZDUxIiwiZm1zX3ZjaWQydHlwZSI6InVzZXJpZCIsImZtc19yYW1wX2lkIjoiIiwiZm1zX2hoX3JhbXBfaWQiOiIiLCJmbXNfYmlkaWR0eXBlIjoiIiwiX2Z3XzNQX1VJRCI6IiIsImZtc19ydWxlaWQiOiIxMDAyMSwxMDAyMiwxMDAyMywxMDAwMCwxMDAwOSwxMDAxNSwxMDAyNSwxMDAxMywxMDAxNCwxMDAxNiwxMDAyMCJ9fSwic2Vzc2lvblN0YXJ0VGltZSI6MTc5ODM0MjEwMDU1NCwiaXNzIjoiYm9vdC5wbHV0by50diIsInN1YiI6InByaTp2MTpwbHV0bzpkZXZpY2VzOkRLOllUVXpPVEZoTkRVdE1EQTBaUzAwWmpRekxUZzRNV0V0Wmpoak1XUmxNVFEzWkRVeCIsImF1ZCI6IioucGx1dG8udHYiLCJleHAiOjE3OTg0Mjg1MDAsImlhdCI6MTc5ODM0MjEwMCwianRpIjoiMDVhODE2MDYtNmI4MS00MDBkLWEzNjQtYjMwOGJiZjZjMmZhIn0.5u4OcFfVMnat0B8Q7s5OkKEgtozZyADRFVGZf8rDr1k&includeExtendedEvents=true",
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
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/655ca7405812e80008883d4e/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6IjJkYTQyZmUwLTQ4ZmEtNGMyMy04YmI2LTZjMzczMWFlNzljOSIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiI1M2MyNTg5MS0wMTczLTExZjItYjEzYi1iNjQ2YjMzNDEyMGIiLCJjbGllbnRJUCI6IjE5Mi4zNi4yNy43IiwiY2l0eSI6IkNvcGVuaGFnZW4iLCJwb3N0YWxDb2RlIjoiMTA1MCIsImNvdW50cnkiOiJESyIsImRtYSI6MCwiYWN0aXZlUmVnaW9uIjoiREsiLCJkZXZpY2VMYXQiOjU1LjY4MDAwMDMwNTE3NTc4LCJkZXZpY2VMb24iOjEyLjU5MDAwMDE1MjU4Nzg5LCJwcmVmZXJyZWRMYW5ndWFnZSI6ImVuIiwiZGV2aWNlVHlwZSI6IndlYiIsImRldmljZVZlcnNpb24iOiIxMjIuMC4wIiwiZGV2aWNlTWFrZSI6ImNocm9tZSIsImRldmljZU1vZGVsIjoid2ViIiwiYXBwTmFtZSI6IndlYiIsImFwcFZlcnNpb24iOiI5LjIwLjAtODkyNTgyOTAyNjQ4Mzg1MTVlMjY0ZjViMDUxYjdjMTYwMmE1ODQ4MiIsImNsaWVudElEIjoiMzQ1ZTMzMmQtNzk2My00MGU4LWFiNzEtNGZlZjk4NjNhOTUxIiwiY21BdWRpZW5jZUlEIjoiIiwiaXNDbGllbnRETlQiOmZhbHNlLCJ1c2VySUQiOiIiLCJsb2dMZXZlbCI6IkRFRkFVTFQiLCJ0aW1lWm9uZSI6IkV1cm9wZS9Db3BlbmhhZ2VuIiwic2VydmVyU2lkZUFkcyI6ZmFsc2UsImUyZUJlYWNvbnMiOmZhbHNlLCJmZWF0dXJlcyI6eyJtdWx0aVBvZEFkcyI6eyJjb2hvcnQiOiIiLCJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJBZFNlc3Npb25FdmVudCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJEYXNoTmciOnsiaml0UGFjayI6InJlcGFja0ppdCxkZWNyeXB0In0sInN0aXRjaGVySGxzTmciOnsiZGVtdXhlZEF1ZGlvIjoiaml0In0sInN0aXRjaGVySGxzTmdWbGwiOnsiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVySGxzTmdWb2QiOnsiZW5hYmxlZCI6dHJ1ZX19LCJmbXNQYXJhbXMiOnsiZndWY0lEMiI6IjM0NWUzMzJkLTc5NjMtNDBlOC1hYjcxLTRmZWY5ODYzYTk1MSIsImZ3VmNJRDJDb3BwYSI6IjM0NWUzMzJkLTc5NjMtNDBlOC1hYjcxLTRmZWY5ODYzYTk1MSIsImN1c3RvbVBhcmFtcyI6eyJmbXNfbGl2ZXJhbXBfaWRsIjoiIiwiZm1zX2VtYWlsaGFzaCI6IiIsImZtc19zdWJzY3JpYmVyaWQiOiIiLCJmbXNfaWZhIjoiIiwiZm1zX2lkZnYiOiIiLCJmbXNfdXNlcmlkIjoiMzQ1ZTMzMmQtNzk2My00MGU4LWFiNzEtNGZlZjk4NjNhOTUxIiwiZm1zX3ZjaWQydHlwZSI6InVzZXJpZCIsImZtc19yYW1wX2lkIjoiIiwiZm1zX2hoX3JhbXBfaWQiOiIiLCJmbXNfYmlkaWR0eXBlIjoiIiwiX2Z3XzNQX1VJRCI6IiIsImZtc19ydWxlaWQiOiIxMDAwMCwxMDAwOSwxMDAxMywxMDAxNCwxMDAxNiwxMDAyMCwxMDAyMSwxMDAyMywxMDAxNSwxMDAyMiwxMDAyNSJ9fSwic2Vzc2lvblN0YXJ0VGltZSI6MTc5ODMyMDUyNDAwMSwiaXNzIjoiYm9vdC5wbHV0by50diIsInN1YiI6InByaTp2MTpwbHV0bzpkZXZpY2VzOkRLOk16UTFaVE16TW1RdE56azJNeTAwTUdVNExXRmlOekV0TkdabFpqazROak5oT1RVeCIsImF1ZCI6IioucGx1dG8udHYiLCJleHAiOjE3OTg0MDY5MjQsImlhdCI6MTc5ODMyMDUyNCwianRpIjoiN2EyYWQ4OGItNTc1MC00ODNmLTk1NzgtYjQ0MGNmYWRiYjU4In0.8bMK4CPjdqJGwU5ac9eGESoNGWO3KuhtOVgLRnTNKyY&includeExtendedEvents=true",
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
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/6578843432c1b300089a9a98/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6IjJkYTQyZmUwLTQ4ZmEtNGMyMy04YmI2LTZjMzczMWFlNzljOSIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiI0OTk3YjViMy0wMThkLTExZjItOTQzOS02YTE2MDBhN2U3NGIiLCJjbGllbnRJUCI6Ijc4LjI2LjM4LjEwMyIsImNpdHkiOiJWYWFnIiwicG9zdGFsQ29kZSI6IjgyODkiLCJjb3VudHJ5IjoiTk8iLCJkbWEiOjAsImFjdGl2ZVJlZ2lvbiI6Ik5PIiwiZGV2aWNlTGF0Ijo2Ny4xMjk5OTcyNTM0MTc5NywiZGV2aWNlTG9uIjoxNC4wNjAwMDA0MTk2MTY3LCJwcmVmZXJyZWRMYW5ndWFnZSI6ImVuIiwiZGV2aWNlVHlwZSI6IndlYiIsImRldmljZVZlcnNpb24iOiIxMjIuMC4wIiwiZGV2aWNlTWFrZSI6ImNocm9tZSIsImRldmljZU1vZGVsIjoid2ViIiwiYXBwTmFtZSI6IndlYiIsImFwcFZlcnNpb24iOiI5LjIwLjAtODkyNTgyOTAyNjQ4Mzg1MTVlMjY0ZjViMDUxYjdjMTYwMmE1ODQ4MiIsImNsaWVudElEIjoiMDM1NTI3MDItYWY5Mi00ODBlLWI5ZDMtNGQwNzg0YjYwMWYwIiwiY21BdWRpZW5jZUlEIjoiIiwiaXNDbGllbnRETlQiOmZhbHNlLCJ1c2VySUQiOiIiLCJsb2dMZXZlbCI6IkRFRkFVTFQiLCJ0aW1lWm9uZSI6IkV1cm9wZS9Pc2xvIiwic2VydmVyU2lkZUFkcyI6ZmFsc2UsImUyZUJlYWNvbnMiOmZhbHNlLCJmZWF0dXJlcyI6eyJtdWx0aVBvZEFkcyI6eyJjb2hvcnQiOiIiLCJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJBZFNlc3Npb25FdmVudCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJEYXNoTmciOnsiaml0UGFjayI6InJlcGFja0ppdCxkZWNyeXB0In0sInN0aXRjaGVySGxzTmciOnsiZGVtdXhlZEF1ZGlvIjoiaml0In0sInN0aXRjaGVySGxzTmdWbGwiOnsiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVySGxzTmdWb2QiOnsiZW5hYmxlZCI6dHJ1ZX19LCJmbXNQYXJhbXMiOnsiZndWY0lEMiI6IjAzNTUyNzAyLWFmOTItNDgwZS1iOWQzLTRkMDc4NGI2MDFmMCIsImZ3VmNJRDJDb3BwYSI6IjAzNTUyNzAyLWFmOTItNDgwZS1iOWQzLTRkMDc4NGI2MDFmMCIsImN1c3RvbVBhcmFtcyI6eyJmbXNfbGl2ZXJhbXBfaWRsIjoiIiwiZm1zX2VtYWlsaGFzaCI6IiIsImZtc19zdWJzY3JpYmVyaWQiOiIiLCJmbXNfaWZhIjoiIiwiZm1zX2lkZnYiOiIiLCJmbXNfdXNlcmlkIjoiMDM1NTI3MDItYWY5Mi00ODBlLWI5ZDMtNGQwNzg0YjYwMWYwIiwiZm1zX3ZjaWQydHlwZSI6InVzZXJpZCIsImZtc19yYW1wX2lkIjoiIiwiZm1zX2hoX3JhbXBfaWQiOiIiLCJmbXNfYmlkaWR0eXBlIjoiIiwiX2Z3XzNQX1VJRCI6IiIsImZtc19ydWxlaWQiOiIxMDAyMSwxMDAwMCwxMDAwOSwxMDAxMywxMDAxNCwxMDAxNiwxMDAyMiwxMDAyMywxMDAyNSwxMDAxNSwxMDAyMCJ9fSwic2Vzc2lvblN0YXJ0VGltZSI6MTc5ODMzMTY3Mzg2MCwiaXNzIjoiYm9vdC5wbHV0by50diIsInN1YiI6InByaTp2MTpwbHV0bzpkZXZpY2VzOk5POk1ETTFOVEkzTURJdFlXWTVNaTAwT0RCbExXSTVaRE10TkdRd056ZzBZall3TVdZdyIsImF1ZCI6IioucGx1dG8udHYiLCJleHAiOjE3OTg0MTgwNzMsImlhdCI6MTc5ODMzMTY3MywianRpIjoiMTZhNTY4MjktY2MwMS00ZDBhLWJlN2EtOTBhMjVkNTcxOGVkIn0.03JYDK7hu9Mj0fy6Osbyf0Ha_Ms4UgFJXHpkeScYU2E&includeExtendedEvents=true",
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
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/65790cda6e4f6a0008768764/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6IjJkYTQyZmUwLTQ4ZmEtNGMyMy04YmI2LTZjMzczMWFlNzljOSIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiIzMTQ0NDk1MS0wMWJlLTExZjItOGFjOS1lNmVjZjgzMzZlNGYiLCJjbGllbnRJUCI6IjE4NS4yMzYuMjAwLjE3MiIsImNpdHkiOiJMb3MgQW5nZWxlcyIsInBvc3RhbENvZGUiOiI5MDAxMSIsImNvdW50cnkiOiJVUyIsImRtYSI6ODAzLCJhY3RpdmVSZWdpb24iOiJVUyIsImRldmljZUxhdCI6MzQuMDA5OTk4MzIxNTMzMiwiZGV2aWNlTG9uIjotMTE4LjI2MDAwMjEzNjIzMDQ3LCJwcmVmZXJyZWRMYW5ndWFnZSI6ImVuIiwiZGV2aWNlVHlwZSI6IndlYiIsImRldmljZVZlcnNpb24iOiIxMjIuMC4wIiwiZGV2aWNlTWFrZSI6ImNocm9tZSIsImRldmljZU1vZGVsIjoid2ViIiwiYXBwTmFtZSI6IndlYiIsImFwcFZlcnNpb24iOiI5LjIwLjAtODkyNTgyOTAyNjQ4Mzg1MTVlMjY0ZjViMDUxYjdjMTYwMmE1ODQ4MiIsImNsaWVudElEIjoiNWE2MzNkZmQtZTU1My00ZWY4LTlmNjQtOTU3MWU2MDIxMDQwIiwiY21BdWRpZW5jZUlEIjoiIiwiaXNDbGllbnRETlQiOmZhbHNlLCJ1c2VySUQiOiIiLCJsb2dMZXZlbCI6IkRFRkFVTFQiLCJ0aW1lWm9uZSI6IkFtZXJpY2EvTG9zX0FuZ2VsZXMiLCJzZXJ2ZXJTaWRlQWRzIjpmYWxzZSwiZTJlQmVhY29ucyI6ZmFsc2UsImZlYXR1cmVzIjp7ImFkTG9hZCI6eyJjb2hvcnQiOiIifSwibXVsdGlBdWRpbyI6eyJlbmFibGVkIjp0cnVlfSwibXVsdGlQb2RBZHMiOnsiY29ob3J0IjoiIiwiZW5hYmxlZCI6dHJ1ZX0sInNlYXJjaEFQSSI6eyJxdWVyeVZlcnNpb24iOiJoeWJyaWQifSwic3RpdGNoZXJBZFNlc3Npb25FdmVudCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJEYXNoTmciOnsiaml0UGFjayI6InJlcGFja0ppdCxkZWNyeXB0In0sInN0aXRjaGVySGxzTmciOnsiZGVtdXhlZEF1ZGlvIjoiaml0In0sInN0aXRjaGVySGxzTmdWbGwiOnsiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVySGxzTmdWb2QiOnsiZW5hYmxlZCI6dHJ1ZX19LCJmbXNQYXJhbXMiOnsiZndWY0lEMiI6IjVhNjMzZGZkLWU1NTMtNGVmOC05ZjY0LTk1NzFlNjAyMTA0MCIsImZ3VmNJRDJDb3BwYSI6IjVhNjMzZGZkLWU1NTMtNGVmOC05ZjY0LTk1NzFlNjAyMTA0MCIsImN1c3RvbVBhcmFtcyI6eyJmbXNfbGl2ZXJhbXBfaWRsIjoiIiwiZm1zX2VtYWlsaGFzaCI6IiIsImZtc19zdWJzY3JpYmVyaWQiOiIiLCJmbXNfaWZhIjoiIiwiZm1zX2lkZnYiOiIiLCJmbXNfdXNlcmlkIjoiNWE2MzNkZmQtZTU1My00ZWY4LTlmNjQtOTU3MWU2MDIxMDQwIiwiZm1zX3ZjaWQydHlwZSI6InVzZXJpZCIsImZtc19yYW1wX2lkIjoiIiwiZm1zX2hoX3JhbXBfaWQiOiIiLCJmbXNfYmlkaWR0eXBlIjoiIiwiX2Z3XzNQX1VJRCI6IiIsImZtc19ydWxlaWQiOiIxMDAwMCwxMDAwOSJ9fSwic2Vzc2lvblN0YXJ0VGltZSI6MTc5ODM1MjY3ODM4NywiaXNzIjoiYm9vdC5wbHV0by50diIsInN1YiI6InByaTp2MTpwbHV0bzpkZXZpY2VzOlVTOk5XRTJNek5rWm1RdFpUVTFNeTAwWldZNExUbG1OalF0T1RVM01XVTJNREl4TURRdyIsImF1ZCI6IioucGx1dG8udHYiLCJleHAiOjE3OTg0MzkwNzgsImlhdCI6MTc5ODM1MjY3OCwianRpIjoiOWJkYzBlYTUtODYyZS00YjdjLTlmNDctMWJmNTk4NjUxMTMyIn0.B6THMoT2WbYHZBgwvEWhoUG4PCPGZcnnv1e3k4Z6MLE&includeExtendedEvents=true",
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
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/65d87a908145cb0008265c6d/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6IjJkYTQyZmUwLTQ4ZmEtNGMyMy04YmI2LTZjMzczMWFlNzljOSIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiJlYzg5YzM2ZS0wMWJlLTExZjItOTcxMy0yYTMwOGNlMDBmZDciLCJjbGllbnRJUCI6IjE5Mi4zNi4yNy43IiwiY2l0eSI6IkNvcGVuaGFnZW4iLCJwb3N0YWxDb2RlIjoiMTA1MCIsImNvdW50cnkiOiJESyIsImRtYSI6MCwiYWN0aXZlUmVnaW9uIjoiREsiLCJkZXZpY2VMYXQiOjU1LjY4MDAwMDMwNTE3NTc4LCJkZXZpY2VMb24iOjEyLjU5MDAwMDE1MjU4Nzg5LCJwcmVmZXJyZWRMYW5ndWFnZSI6ImVuIiwiZGV2aWNlVHlwZSI6IndlYiIsImRldmljZVZlcnNpb24iOiIxMjIuMC4wIiwiZGV2aWNlTWFrZSI6ImNocm9tZSIsImRldmljZU1vZGVsIjoid2ViIiwiYXBwTmFtZSI6IndlYiIsImFwcFZlcnNpb24iOiI5LjIwLjAtODkyNTgyOTAyNjQ4Mzg1MTVlMjY0ZjViMDUxYjdjMTYwMmE1ODQ4MiIsImNsaWVudElEIjoiNDcxZGRhOGQtMDE4OC00OGNkLWE2NGUtZTAyMGQ3N2YyY2U0IiwiY21BdWRpZW5jZUlEIjoiIiwiaXNDbGllbnRETlQiOmZhbHNlLCJ1c2VySUQiOiIiLCJsb2dMZXZlbCI6IkRFRkFVTFQiLCJ0aW1lWm9uZSI6IkV1cm9wZS9Db3BlbmhhZ2VuIiwic2VydmVyU2lkZUFkcyI6ZmFsc2UsImUyZUJlYWNvbnMiOmZhbHNlLCJmZWF0dXJlcyI6eyJtdWx0aVBvZEFkcyI6eyJjb2hvcnQiOiIiLCJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJBZFNlc3Npb25FdmVudCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJEYXNoTmciOnsiaml0UGFjayI6InJlcGFja0ppdCxkZWNyeXB0In0sInN0aXRjaGVySGxzTmciOnsiZGVtdXhlZEF1ZGlvIjoiaml0In0sInN0aXRjaGVySGxzTmdWbGwiOnsiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVySGxzTmdWb2QiOnsiZW5hYmxlZCI6dHJ1ZX19LCJmbXNQYXJhbXMiOnsiZndWY0lEMiI6IjQ3MWRkYThkLTAxODgtNDhjZC1hNjRlLWUwMjBkNzdmMmNlNCIsImZ3VmNJRDJDb3BwYSI6IjQ3MWRkYThkLTAxODgtNDhjZC1hNjRlLWUwMjBkNzdmMmNlNCIsImN1c3RvbVBhcmFtcyI6eyJmbXNfbGl2ZXJhbXBfaWRsIjoiIiwiZm1zX2VtYWlsaGFzaCI6IiIsImZtc19zdWJzY3JpYmVyaWQiOiIiLCJmbXNfaWZhIjoiIiwiZm1zX2lkZnYiOiIiLCJmbXNfdXNlcmlkIjoiNDcxZGRhOGQtMDE4OC00OGNkLWE2NGUtZTAyMGQ3N2YyY2U0IiwiZm1zX3ZjaWQydHlwZSI6InVzZXJpZCIsImZtc19yYW1wX2lkIjoiIiwiZm1zX2hoX3JhbXBfaWQiOiIiLCJmbXNfYmlkaWR0eXBlIjoiIiwiX2Z3XzNQX1VJRCI6IiIsImZtc19ydWxlaWQiOiIxMDAyMSwxMDAyMiwxMDAyMywxMDAyNSwxMDAwOSwxMDAxNiwxMDAxNSwxMDAwMCwxMDAxMywxMDAxNCwxMDAyMCJ9fSwic2Vzc2lvblN0YXJ0VGltZSI6MTc5ODM1Mjk5MjU3NywiaXNzIjoiYm9vdC5wbHV0by50diIsInN1YiI6InByaTp2MTpwbHV0bzpkZXZpY2VzOkRLOk5EY3haR1JoT0dRdE1ERTRPQzAwT0dOa0xXRTJOR1V0WlRBeU1HUTNOMll5WTJVMCIsImF1ZCI6IioucGx1dG8udHYiLCJleHAiOjE3OTg0MzkzOTIsImlhdCI6MTc5ODM1Mjk5MiwianRpIjoiYzU4NzhkNDUtNmJhMS00ZWJhLTljNGEtYWFkMWE4ZjcxM2ZlIn0.HTz4bTvJooB84wBq9rGe5yjCnGUhx7flZTC5Hd1Xf50&includeExtendedEvents=true",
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
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/65d87fa0f7f0af0008b2358b/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6IjJkYTQyZmUwLTQ4ZmEtNGMyMy04YmI2LTZjMzczMWFlNzljOSIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiI0NzhiYjJkZi0wMThkLTExZjItOGZjNy1hZTNmYjU0ZGM0ODkiLCJjbGllbnRJUCI6Ijc4LjI2LjM4LjEwMyIsImNpdHkiOiJWYWFnIiwicG9zdGFsQ29kZSI6IjgyODkiLCJjb3VudHJ5IjoiTk8iLCJkbWEiOjAsImFjdGl2ZVJlZ2lvbiI6Ik5PIiwiZGV2aWNlTGF0Ijo2Ny4xMjk5OTcyNTM0MTc5NywiZGV2aWNlTG9uIjoxNC4wNjAwMDA0MTk2MTY3LCJwcmVmZXJyZWRMYW5ndWFnZSI6ImVuIiwiZGV2aWNlVHlwZSI6IndlYiIsImRldmljZVZlcnNpb24iOiIxMjIuMC4wIiwiZGV2aWNlTWFrZSI6ImNocm9tZSIsImRldmljZU1vZGVsIjoid2ViIiwiYXBwTmFtZSI6IndlYiIsImFwcFZlcnNpb24iOiI5LjIwLjAtODkyNTgyOTAyNjQ4Mzg1MTVlMjY0ZjViMDUxYjdjMTYwMmE1ODQ4MiIsImNsaWVudElEIjoiNDE1YTRhYzItNjIzZC00NDliLWEyYTYtMzE2NmNhYWZhZDdjIiwiY21BdWRpZW5jZUlEIjoiIiwiaXNDbGllbnRETlQiOmZhbHNlLCJ1c2VySUQiOiIiLCJsb2dMZXZlbCI6IkRFRkFVTFQiLCJ0aW1lWm9uZSI6IkV1cm9wZS9Pc2xvIiwic2VydmVyU2lkZUFkcyI6ZmFsc2UsImUyZUJlYWNvbnMiOmZhbHNlLCJmZWF0dXJlcyI6eyJtdWx0aVBvZEFkcyI6eyJjb2hvcnQiOiIiLCJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJBZFNlc3Npb25FdmVudCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJEYXNoTmciOnsiaml0UGFjayI6InJlcGFja0ppdCxkZWNyeXB0In0sInN0aXRjaGVySGxzTmciOnsiZGVtdXhlZEF1ZGlvIjoiaml0In0sInN0aXRjaGVySGxzTmdWbGwiOnsiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVySGxzTmdWb2QiOnsiZW5hYmxlZCI6dHJ1ZX19LCJmbXNQYXJhbXMiOnsiZndWY0lEMiI6IjQxNWE0YWMyLTYyM2QtNDQ5Yi1hMmE2LTMxNjZjYWFmYWQ3YyIsImZ3VmNJRDJDb3BwYSI6IjQxNWE0YWMyLTYyM2QtNDQ5Yi1hMmE2LTMxNjZjYWFmYWQ3YyIsImN1c3RvbVBhcmFtcyI6eyJmbXNfbGl2ZXJhbXBfaWRsIjoiIiwiZm1zX2VtYWlsaGFzaCI6IiIsImZtc19zdWJzY3JpYmVyaWQiOiIiLCJmbXNfaWZhIjoiIiwiZm1zX2lkZnYiOiIiLCJmbXNfdXNlcmlkIjoiNDE1YTRhYzItNjIzZC00NDliLWEyYTYtMzE2NmNhYWZhZDdjIiwiZm1zX3ZjaWQydHlwZSI6InVzZXJpZCIsImZtc19yYW1wX2lkIjoiIiwiZm1zX2hoX3JhbXBfaWQiOiIiLCJmbXNfYmlkaWR0eXBlIjoiIiwiX2Z3XzNQX1VJRCI6IiIsImZtc19ydWxlaWQiOiIxMDAwMCwxMDAxMywxMDAxNiwxMDAxNSwxMDAyMiwxMDAyMywxMDAyNSwxMDAwOSwxMDAxNCwxMDAyMCwxMDAyMSJ9fSwic2Vzc2lvblN0YXJ0VGltZSI6MTc5ODMzMTY3MDQyNiwiaXNzIjoiYm9vdC5wbHV0by50diIsInN1YiI6InByaTp2MTpwbHV0bzpkZXZpY2VzOk5POk5ERTFZVFJoWXpJdE5qSXpaQzAwTkRsaUxXRXlZVFl0TXpFMk5tTmhZV1poWkRkaiIsImF1ZCI6IioucGx1dG8udHYiLCJleHAiOjE3OTg0MTgwNzAsImlhdCI6MTc5ODMzMTY3MCwianRpIjoiMzZjMDA3ZjAtYzhjYi00MDUzLWJmNzktMGY1YTBmYThjYTEzIn0.1ikb2N-y6CiAM1nrTWZZtwa2OoUO3bXoGzRj04ugu6U&includeExtendedEvents=true",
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
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/6759eeb1bd523200083b4f29/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6IjJkYTQyZmUwLTQ4ZmEtNGMyMy04YmI2LTZjMzczMWFlNzljOSIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiI1ZDNiOGFmYS0wMWJlLTExZjItOTQzOS02YTE2MDBhN2U3NGIiLCJjbGllbnRJUCI6IjE3Ny4xOTIuMjU1LjM4IiwiY2l0eSI6IlJpbyBEZSBKYW5laXJvIiwicG9zdGFsQ29kZSI6IjIxNTQ1LTI3MCIsImNvdW50cnkiOiJCUiIsImRtYSI6MCwiYWN0aXZlUmVnaW9uIjoiQlIiLCJkZXZpY2VMYXQiOi0yMi44NDAwMDAxNTI1ODc4OSwiZGV2aWNlTG9uIjotNDMuMzQwMDAwMTUyNTg3ODksInByZWZlcnJlZExhbmd1YWdlIjoiZW4iLCJkZXZpY2VUeXBlIjoid2ViIiwiZGV2aWNlVmVyc2lvbiI6IjEyMi4wLjAiLCJkZXZpY2VNYWtlIjoiY2hyb21lIiwiZGV2aWNlTW9kZWwiOiJ3ZWIiLCJhcHBOYW1lIjoid2ViIiwiYXBwVmVyc2lvbiI6IjkuMjAuMC04OTI1ODI5MDI2NDgzODUxNWUyNjRmNWIwNTFiN2MxNjAyYTU4NDgyIiwiY2xpZW50SUQiOiI0NjFmOWI0OC0xNWU0LTRkYWQtYTIxNi1lNTIzZmRkYTYwYWQiLCJjbUF1ZGllbmNlSUQiOiIiLCJpc0NsaWVudEROVCI6ZmFsc2UsInVzZXJJRCI6IiIsImxvZ0xldmVsIjoiREVGQVVMVCIsInRpbWVab25lIjoiQW1lcmljYS9TYW9fUGF1bG8iLCJzZXJ2ZXJTaWRlQWRzIjpmYWxzZSwiZTJlQmVhY29ucyI6ZmFsc2UsImZlYXR1cmVzIjp7Im11bHRpUG9kQWRzIjp7ImNvaG9ydCI6IiIsImVuYWJsZWQiOnRydWV9LCJzdGl0Y2hlckFkU2Vzc2lvbkV2ZW50Ijp7ImVuYWJsZWQiOnRydWV9LCJzdGl0Y2hlckRhc2hOZyI6eyJqaXRQYWNrIjoicmVwYWNrSml0LGRlY3J5cHQifSwic3RpdGNoZXJIbHNOZyI6eyJkZW11eGVkQXVkaW8iOiJqaXQifSwic3RpdGNoZXJIbHNOZ1ZsbCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJIbHNOZ1ZvZCI6eyJlbmFibGVkIjp0cnVlfX0sImZtc1BhcmFtcyI6eyJmd1ZjSUQyIjoiNDYxZjliNDgtMTVlNC00ZGFkLWEyMTYtZTUyM2ZkZGE2MGFkIiwiZndWY0lEMkNvcHBhIjoiNDYxZjliNDgtMTVlNC00ZGFkLWEyMTYtZTUyM2ZkZGE2MGFkIiwiY3VzdG9tUGFyYW1zIjp7ImZtc19saXZlcmFtcF9pZGwiOiIiLCJmbXNfZW1haWxoYXNoIjoiIiwiZm1zX3N1YnNjcmliZXJpZCI6IiIsImZtc19pZmEiOiIiLCJmbXNfaWRmdiI6IiIsImZtc191c2VyaWQiOiI0NjFmOWI0OC0xNWU0LTRkYWQtYTIxNi1lNTIzZmRkYTYwYWQiLCJmbXNfdmNpZDJ0eXBlIjoidXNlcmlkIiwiZm1zX3JhbXBfaWQiOiIiLCJmbXNfaGhfcmFtcF9pZCI6IiIsImZtc19iaWRpZHR5cGUiOiIiLCJfZndfM1BfVUlEIjoiIiwiZm1zX3J1bGVpZCI6IjEwMDIzLDEwMDA5LDEwMDEzLDEwMDE0LDEwMDE2LDEwMDE1LDEwMDIwLDEwMDIxLDEwMDIyLDEwMDAwIn19LCJzZXNzaW9uU3RhcnRUaW1lIjoxNzk4MzUyNzUyMTUwLCJpc3MiOiJib290LnBsdXRvLnR2Iiwic3ViIjoicHJpOnYxOnBsdXRvOmRldmljZXM6QlI6TkRZeFpqbGlORGd0TVRWbE5DMDBaR0ZrTFdFeU1UWXRaVFV5TTJaa1pHRTJNR0ZrIiwiYXVkIjoiKi5wbHV0by50diIsImV4cCI6MTc5ODQzOTE1MiwiaWF0IjoxNzk4MzUyNzUyLCJqdGkiOiIyMjczNzE4Yy1iN2ZmLTQ1MzAtYjdhYi0yNjMyNmE2NGI0ZjAifQ.gkPaaNfalvTyNF1R8zaSNiS_eM5wGYJEgHvZKJ5hLZA&includeExtendedEvents=true",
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
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/6850408053d981d1fdb01696/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6IjJkYTQyZmUwLTQ4ZmEtNGMyMy04YmI2LTZjMzczMWFlNzljOSIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiJkNmI2ZGRlYy0wMWE0LTExZjItYmFjNS0wNjI0NTkxNTgzOGEiLCJjbGllbnRJUCI6Ijg0LjE3LjUwLjE3MyIsImNpdHkiOiJMb25kb24iLCJwb3N0YWxDb2RlIjoiZWMybiAzYXIiLCJjb3VudHJ5IjoiR0IiLCJkbWEiOjAsImFjdGl2ZVJlZ2lvbiI6IkdCIiwiZGV2aWNlTGF0Ijo1MS41MDk5OTgzMjE1MzMyLCJkZXZpY2VMb24iOi0wLjA3OTk5OTk5ODIxMTg2MDY2LCJwcmVmZXJyZWRMYW5ndWFnZSI6ImVuIiwiZGV2aWNlVHlwZSI6IndlYiIsImRldmljZVZlcnNpb24iOiIxMjIuMC4wIiwiZGV2aWNlTWFrZSI6ImNocm9tZSIsImRldmljZU1vZGVsIjoid2ViIiwiYXBwTmFtZSI6IndlYiIsImFwcFZlcnNpb24iOiI5LjIwLjAtODkyNTgyOTAyNjQ4Mzg1MTVlMjY0ZjViMDUxYjdjMTYwMmE1ODQ4MiIsImNsaWVudElEIjoiYWMzNWFhOGMtNmM3Yi00NWU0LTkwNGEtOTU0MTYyOTVhZjM3IiwiY21BdWRpZW5jZUlEIjoiIiwiaXNDbGllbnRETlQiOmZhbHNlLCJ1c2VySUQiOiIiLCJsb2dMZXZlbCI6IkRFRkFVTFQiLCJ0aW1lWm9uZSI6IkV1cm9wZS9Mb25kb24iLCJzZXJ2ZXJTaWRlQWRzIjpmYWxzZSwiZTJlQmVhY29ucyI6ZmFsc2UsImZlYXR1cmVzIjp7Im11bHRpUG9kQWRzIjp7ImNvaG9ydCI6IiIsImVuYWJsZWQiOnRydWV9LCJzdGl0Y2hlckFkU2Vzc2lvbkV2ZW50Ijp7ImVuYWJsZWQiOnRydWV9LCJzdGl0Y2hlckRhc2hOZyI6eyJqaXRQYWNrIjoicmVwYWNrSml0LGRlY3J5cHQifSwic3RpdGNoZXJIbHNOZyI6eyJkZW11eGVkQXVkaW8iOiJqaXQifSwic3RpdGNoZXJIbHNOZ1ZsbCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJIbHNOZ1ZvZCI6eyJlbmFibGVkIjp0cnVlfX0sImZtc1BhcmFtcyI6eyJmd1ZjSUQyIjoiYWMzNWFhOGMtNmM3Yi00NWU0LTkwNGEtOTU0MTYyOTVhZjM3IiwiZndWY0lEMkNvcHBhIjoiYWMzNWFhOGMtNmM3Yi00NWU0LTkwNGEtOTU0MTYyOTVhZjM3IiwiY3VzdG9tUGFyYW1zIjp7ImZtc19saXZlcmFtcF9pZGwiOiIiLCJmbXNfZW1haWxoYXNoIjoiIiwiZm1zX3N1YnNjcmliZXJpZCI6IiIsImZtc19pZmEiOiIiLCJmbXNfaWRmdiI6IiIsImZtc191c2VyaWQiOiJhYzM1YWE4Yy02YzdiLTQ1ZTQtOTA0YS05NTQxNjI5NWFmMzciLCJmbXNfdmNpZDJ0eXBlIjoidXNlcmlkIiwiZm1zX3JhbXBfaWQiOiIiLCJmbXNfaGhfcmFtcF9pZCI6IiIsImZtc19iaWRpZHR5cGUiOiIiLCJfZndfM1BfVUlEIjoiIiwiZm1zX3J1bGVpZCI6IjEwMDI1LDEwMDAwLDEwMDEzLDEwMDIwLDEwMDIzLDEwMDA5LDEwMDE0LDEwMDE2LDEwMDE1LDEwMDIxLDEwMDIyIn19LCJzZXNzaW9uU3RhcnRUaW1lIjoxNzk4MzQxNzg5MDQ3LCJpc3MiOiJib290LnBsdXRvLnR2Iiwic3ViIjoicHJpOnYxOnBsdXRvOmRldmljZXM6R0I6WVdNek5XRmhPR010Tm1NM1lpMDBOV1UwTFRrd05HRXRPVFUwTVRZeU9UVmhaak0zIiwiYXVkIjoiKi5wbHV0by50diIsImV4cCI6MTc5ODQyODE4OSwiaWF0IjoxNzk4MzQxNzg5LCJqdGkiOiI5ODc4MmZmMy01ODQyLTQyNDItOWUzOS1mMmIyNjE1NGUzODgifQ.TJrh8gmyC4CfxWwUUUkDHmW1o1OU1xon6wDFAxFzOvM&includeExtendedEvents=true",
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
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/686e7499e0ecf0e0cc25dbe3/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6IjJkYTQyZmUwLTQ4ZmEtNGMyMy04YmI2LTZjMzczMWFlNzljOSIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiI0YTMwYTA5Ni0wMWE1LTExZjItYTA1OC1lMjFlYzlhNTFmNmIiLCJjbGllbnRJUCI6IjE3Ni4zMS44NC4yNDkiLCJjaXR5IjoiUm91YmFpeCIsInBvc3RhbENvZGUiOiI1OTEwMCIsImNvdW50cnkiOiJGUiIsImRtYSI6MCwiYWN0aXZlUmVnaW9uIjoiRlIiLCJkZXZpY2VMYXQiOjUwLjY4OTk5ODYyNjcwODk4NCwiZGV2aWNlTG9uIjozLjE4MDAwMDA2Njc1NzIwMiwicHJlZmVycmVkTGFuZ3VhZ2UiOiJlbiIsImRldmljZVR5cGUiOiJ3ZWIiLCJkZXZpY2VWZXJzaW9uIjoiMTIyLjAuMCIsImRldmljZU1ha2UiOiJjaHJvbWUiLCJkZXZpY2VNb2RlbCI6IndlYiIsImFwcE5hbWUiOiJ3ZWIiLCJhcHBWZXJzaW9uIjoiOS4yMC4wLTg5MjU4MjkwMjY0ODM4NTE1ZTI2NGY1YjA1MWI3YzE2MDJhNTg0ODIiLCJjbGllbnRJRCI6IjYyMWFhOWZjLTk5YjAtNDEyMy04NzdhLTU5NjNhMDVjZGRmZCIsImNtQXVkaWVuY2VJRCI6IiIsImlzQ2xpZW50RE5UIjpmYWxzZSwidXNlcklEIjoiIiwibG9nTGV2ZWwiOiJERUZBVUxUIiwidGltZVpvbmUiOiJFdXJvcGUvUGFyaXMiLCJzZXJ2ZXJTaWRlQWRzIjpmYWxzZSwiZTJlQmVhY29ucyI6ZmFsc2UsImZlYXR1cmVzIjp7Im11bHRpUG9kQWRzIjp7ImNvaG9ydCI6IiIsImVuYWJsZWQiOnRydWV9LCJzdGl0Y2hlckFkU2Vzc2lvbkV2ZW50Ijp7ImVuYWJsZWQiOnRydWV9LCJzdGl0Y2hlckRhc2hOZyI6eyJqaXRQYWNrIjoicmVwYWNrSml0LGRlY3J5cHQifSwic3RpdGNoZXJIbHNOZyI6eyJkZW11eGVkQXVkaW8iOiJqaXQifSwic3RpdGNoZXJIbHNOZ1ZsbCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJIbHNOZ1ZvZCI6eyJlbmFibGVkIjp0cnVlfX0sImZtc1BhcmFtcyI6eyJmd1ZjSUQyIjoiNjIxYWE5ZmMtOTliMC00MTIzLTg3N2EtNTk2M2EwNWNkZGZkIiwiZndWY0lEMkNvcHBhIjoiNjIxYWE5ZmMtOTliMC00MTIzLTg3N2EtNTk2M2EwNWNkZGZkIiwiY3VzdG9tUGFyYW1zIjp7ImZtc19saXZlcmFtcF9pZGwiOiIiLCJmbXNfZW1haWxoYXNoIjoiIiwiZm1zX3N1YnNjcmliZXJpZCI6IiIsImZtc19pZmEiOiIiLCJmbXNfaWRmdiI6IiIsImZtc191c2VyaWQiOiI2MjFhYTlmYy05OWIwLTQxMjMtODc3YS01OTYzYTA1Y2RkZmQiLCJmbXNfdmNpZDJ0eXBlIjoidXNlcmlkIiwiZm1zX3JhbXBfaWQiOiIiLCJmbXNfaGhfcmFtcF9pZCI6IiIsImZtc19iaWRpZHR5cGUiOiIiLCJfZndfM1BfVUlEIjoiIiwiZm1zX3J1bGVpZCI6IjEwMDIyLDEwMDAwLDEwMDE2LDEwMDIzLDEwMDI1LDEwMDA5LDEwMDEzLDEwMDE0LDEwMDE1LDEwMDIwLDEwMDIxIn19LCJzZXNzaW9uU3RhcnRUaW1lIjoxNzk4MzQxOTgyNzgzLCJpc3MiOiJib290LnBsdXRvLnR2Iiwic3ViIjoicHJpOnYxOnBsdXRvOmRldmljZXM6RlI6TmpJeFlXRTVabU10T1RsaU1DMDBNVEl6TFRnM04yRXROVGsyTTJFd05XTmtaR1prIiwiYXVkIjoiKi5wbHV0by50diIsImV4cCI6MTc5ODQyODM4MiwiaWF0IjoxNzk4MzQxOTgyLCJqdGkiOiI2MWRlYTM3Ny1jYTAxLTQ1ZDAtODk4ZC03NjljZTcxMDI0ZmEifQ.H5YnwHIwVUdeINs8TUa2b7PcXU7C7MbXGFQ9bNfT4N0&includeExtendedEvents=true",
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
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/68bb162bb3900870ec364cbe/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6IjJkYTQyZmUwLTQ4ZmEtNGMyMy04YmI2LTZjMzczMWFlNzljOSIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiIyZjY2ZDZmYi0wMWJlLTExZjItOTQ4MS00ZTdlMTljNTM1NTQiLCJjbGllbnRJUCI6IjE4NS4yMzYuMjAwLjE3MiIsImNpdHkiOiJMb3MgQW5nZWxlcyIsInBvc3RhbENvZGUiOiI5MDAxMSIsImNvdW50cnkiOiJVUyIsImRtYSI6ODAzLCJhY3RpdmVSZWdpb24iOiJVUyIsImRldmljZUxhdCI6MzQuMDA5OTk4MzIxNTMzMiwiZGV2aWNlTG9uIjotMTE4LjI2MDAwMjEzNjIzMDQ3LCJwcmVmZXJyZWRMYW5ndWFnZSI6ImVuIiwiZGV2aWNlVHlwZSI6IndlYiIsImRldmljZVZlcnNpb24iOiIxMjIuMC4wIiwiZGV2aWNlTWFrZSI6ImNocm9tZSIsImRldmljZU1vZGVsIjoid2ViIiwiYXBwTmFtZSI6IndlYiIsImFwcFZlcnNpb24iOiI5LjIwLjAtODkyNTgyOTAyNjQ4Mzg1MTVlMjY0ZjViMDUxYjdjMTYwMmE1ODQ4MiIsImNsaWVudElEIjoiOWEwMTYyNTItY2IxMC00YzA0LThkZjQtMzJjYTZkYmViYzk1IiwiY21BdWRpZW5jZUlEIjoiIiwiaXNDbGllbnRETlQiOmZhbHNlLCJ1c2VySUQiOiIiLCJsb2dMZXZlbCI6IkRFRkFVTFQiLCJ0aW1lWm9uZSI6IkFtZXJpY2EvTG9zX0FuZ2VsZXMiLCJzZXJ2ZXJTaWRlQWRzIjpmYWxzZSwiZTJlQmVhY29ucyI6ZmFsc2UsImZlYXR1cmVzIjp7ImFkTG9hZCI6eyJjb2hvcnQiOiIifSwibXVsdGlBdWRpbyI6eyJlbmFibGVkIjp0cnVlfSwibXVsdGlQb2RBZHMiOnsiY29ob3J0IjoiIiwiZW5hYmxlZCI6dHJ1ZX0sInNlYXJjaEFQSSI6eyJxdWVyeVZlcnNpb24iOiJoeWJyaWQifSwic3RpdGNoZXJBZFNlc3Npb25FdmVudCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJEYXNoTmciOnsiaml0UGFjayI6InJlcGFja0ppdCxkZWNyeXB0In0sInN0aXRjaGVySGxzTmciOnsiZGVtdXhlZEF1ZGlvIjoiaml0In0sInN0aXRjaGVySGxzTmdWbGwiOnsiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVySGxzTmdWb2QiOnsiZW5hYmxlZCI6dHJ1ZX19LCJmbXNQYXJhbXMiOnsiZndWY0lEMiI6IjlhMDE2MjUyLWNiMTAtNGMwNC04ZGY0LTMyY2E2ZGJlYmM5NSIsImZ3VmNJRDJDb3BwYSI6IjlhMDE2MjUyLWNiMTAtNGMwNC04ZGY0LTMyY2E2ZGJlYmM5NSIsImN1c3RvbVBhcmFtcyI6eyJmbXNfbGl2ZXJhbXBfaWRsIjoiIiwiZm1zX2VtYWlsaGFzaCI6IiIsImZtc19zdWJzY3JpYmVyaWQiOiIiLCJmbXNfaWZhIjoiIiwiZm1zX2lkZnYiOiIiLCJmbXNfdXNlcmlkIjoiOWEwMTYyNTItY2IxMC00YzA0LThkZjQtMzJjYTZkYmViYzk1IiwiZm1zX3ZjaWQydHlwZSI6InVzZXJpZCIsImZtc19yYW1wX2lkIjoiIiwiZm1zX2hoX3JhbXBfaWQiOiIiLCJmbXNfYmlkaWR0eXBlIjoiIiwiX2Z3XzNQX1VJRCI6IiIsImZtc19ydWxlaWQiOiIxMDAwMCwxMDAwOSJ9fSwic2Vzc2lvblN0YXJ0VGltZSI6MTc5ODM1MjY3NTI1OCwiaXNzIjoiYm9vdC5wbHV0by50diIsInN1YiI6InByaTp2MTpwbHV0bzpkZXZpY2VzOlVTOk9XRXdNVFl5TlRJdFkySXhNQzAwWXpBMExUaGtaalF0TXpKallUWmtZbVZpWXprMSIsImF1ZCI6IioucGx1dG8udHYiLCJleHAiOjE3OTg0MzkwNzUsImlhdCI6MTc5ODM1MjY3NSwianRpIjoiZWIwOWE2NTUtNGFhNi00Yjc0LWFjNmYtNTQxYTg0YmRmMWI0In0.a6iNJHGoQ3hiNup_3i8Pz3mwH2lu9yx3Cc00nSfg3bE&includeExtendedEvents=true",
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
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/691b023a7613e09a8b209539/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6IjJkYTQyZmUwLTQ4ZmEtNGMyMy04YmI2LTZjMzczMWFlNzljOSIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiIyYmZiMGU0YS0wMWJlLTExZjItYTgzYi05MjBkNGRiOTFlYzEiLCJjbGllbnRJUCI6IjE5Mi4yMDYuMTUxLjEzMSIsImNpdHkiOiJUb3JvbnRvIiwicG9zdGFsQ29kZSI6Im01diAwczgiLCJjb3VudHJ5IjoiQ0EiLCJkbWEiOjAsImFjdGl2ZVJlZ2lvbiI6IkNBIiwiZGV2aWNlTGF0Ijo0My42NTAwMDE1MjU4Nzg5MDYsImRldmljZUxvbiI6LTc5LjM3OTk5NzI1MzQxNzk3LCJwcmVmZXJyZWRMYW5ndWFnZSI6ImVuIiwiZGV2aWNlVHlwZSI6IndlYiIsImRldmljZVZlcnNpb24iOiIxMjIuMC4wIiwiZGV2aWNlTWFrZSI6ImNocm9tZSIsImRldmljZU1vZGVsIjoid2ViIiwiYXBwTmFtZSI6IndlYiIsImFwcFZlcnNpb24iOiI5LjIwLjAtODkyNTgyOTAyNjQ4Mzg1MTVlMjY0ZjViMDUxYjdjMTYwMmE1ODQ4MiIsImNsaWVudElEIjoiNTk0YTJiOGEtOWY4NS00MGE4LWE4MTQtNTNkMmFjNDAyOTk2IiwiY21BdWRpZW5jZUlEIjoiIiwiaXNDbGllbnRETlQiOmZhbHNlLCJ1c2VySUQiOiIiLCJsb2dMZXZlbCI6IkRFRkFVTFQiLCJ0aW1lWm9uZSI6IkFtZXJpY2EvVG9yb250byIsInNlcnZlclNpZGVBZHMiOmZhbHNlLCJlMmVCZWFjb25zIjpmYWxzZSwiZmVhdHVyZXMiOnsibXVsdGlQb2RBZHMiOnsiY29ob3J0IjoiIiwiZW5hYmxlZCI6dHJ1ZX0sInNlYXJjaEFQSSI6eyJxdWVyeVZlcnNpb24iOiJoeWJyaWQifSwic3RpdGNoZXJBZFNlc3Npb25FdmVudCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJEYXNoTmciOnsiaml0UGFjayI6InJlcGFja0ppdCxkZWNyeXB0In0sInN0aXRjaGVySGxzTmciOnsiZGVtdXhlZEF1ZGlvIjoiaml0In0sInN0aXRjaGVySGxzTmdWbGwiOnsiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVySGxzTmdWb2QiOnsiZW5hYmxlZCI6dHJ1ZX19LCJmbXNQYXJhbXMiOnsiZndWY0lEMiI6IjU5NGEyYjhhLTlmODUtNDBhOC1hODE0LTUzZDJhYzQwMjk5NiIsImZ3VmNJRDJDb3BwYSI6IjU5NGEyYjhhLTlmODUtNDBhOC1hODE0LTUzZDJhYzQwMjk5NiIsImN1c3RvbVBhcmFtcyI6eyJmbXNfbGl2ZXJhbXBfaWRsIjoiIiwiZm1zX2VtYWlsaGFzaCI6IiIsImZtc19zdWJzY3JpYmVyaWQiOiIiLCJmbXNfaWZhIjoiIiwiZm1zX2lkZnYiOiIiLCJmbXNfdXNlcmlkIjoiNTk0YTJiOGEtOWY4NS00MGE4LWE4MTQtNTNkMmFjNDAyOTk2IiwiZm1zX3ZjaWQydHlwZSI6InVzZXJpZCIsImZtc19yYW1wX2lkIjoiIiwiZm1zX2hoX3JhbXBfaWQiOiIiLCJmbXNfYmlkaWR0eXBlIjoiMTA0NSwxMDM1LDEwMTUiLCJfZndfM1BfVUlEIjoiSURMOkFub08ycjluenNieFpOWDh3QjBJZjRYVVBMVktfbzZXakR4N0N6QW1JZ1hPWjVUMjVFZERWRFEyMXJ5Xzdpck5WSDFYcnBQM1hFd2dtVm91MV9YVnJZa3pwWWZfN2xBMExLcTBIbzJ1QWxjY01Ha3hOU2I1cWF1dXNvLUhIbUdhenVoSS1GTjdfaTdaU25zbFVMMHZ0OElQeGJZMUpkSUlLRWVYTWM2V1ZMb1kyYWZzZmQzYWVaQmFNTHg1OTdYZzQ5ZWVBMUZKTmF3NzhGbVY0NnM0Q0t0QXJnSE5UUVotWnlDamhpM0RDY0xpTERKSTQxWlcwRUV4NS1NRGI4OXN6UFNCSTJadDJvYm5mMnlndEJuSThZUzRudkFwTHBLdEpNMXBmbHNqdENKQlpWaVVPTXFEalNMUG01UEl1RUgxNl9LR0VTQ0xYQUF0RlRrV2ZiUERhTkpIVFRwSVNGblRqbFVyMnJBU3pBLGNvbm5lY3RpZDpWYkRhSEJMUDRtZDJhVWlZUU1sdG9LdDFrVmZDci1CMU0yaEZDTzAyaXZlZUpyNklaazNjcGNsa3dsbU5ObVo3MWF4QkZGNGh2U19kQXZwcEhKZmFVdyxVSUQyOkE0QUFBRk0ycE95OGdaWFN0azRkZW5oSFI3U1plOUpVc3JwZGpLd29WVGo2ZVd0QkNTVUNBS1hTX25pdEliZkZ0djl6LVcyZExhMkNIRFpSQWFTdmNocXlHWHBsc0lnSGJmYmZXNWRkcXdYTVZCQWV4NERKSkU4ZFNsbGxHZmpTQk1vYzdKQXlJNHBrSGdRM09tWTRNSGhaR3hoR0E3QW83UGlVazhaNmdZQzQ1a2RIMGxRMW9XSUlMSVVURVd5bDMycXdqZjNvVHYyaTR5M2ZHTDh6aEJ0Wjd3IiwiZm1zX3J1bGVpZCI6IjEwMDAwLDEwMDA5In19LCJzZXNzaW9uU3RhcnRUaW1lIjoxNzk4MzUyNjY5NTE5LCJpc3MiOiJib290LnBsdXRvLnR2Iiwic3ViIjoicHJpOnYxOnBsdXRvOmRldmljZXM6Q0E6TlRrMFlUSmlPR0V0T1dZNE5TMDBNR0U0TFdFNE1UUXROVE5rTW1Gak5EQXlPVGsyIiwiYXVkIjoiKi5wbHV0by50diIsImV4cCI6MTc5ODQzOTA2OSwiaWF0IjoxNzk4MzUyNjY5LCJqdGkiOiIzZDA5ZTI2My1iOGMwLTQ5Y2YtYmJmMS1mYThhNGE5OTYwMDEifQ.ci7y1CCho-zW8opj3kiKSa2KnLYZmdMfYpEjrJcIh40&includeExtendedEvents=true",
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
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/69a164f76c0414a7ec68de54/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6IjJkYTQyZmUwLTQ4ZmEtNGMyMy04YmI2LTZjMzczMWFlNzljOSIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiI0NjFiMTAwZC0wMTczLTExZjItOGUzNC00NmM0MDI3MmMzZDMiLCJjbGllbnRJUCI6IjE4NS42LjguMiIsImNpdHkiOiJTdG9ja2hvbG0iLCJwb3N0YWxDb2RlIjoiMTExIDQ0IiwiY291bnRyeSI6IlNFIiwiZG1hIjowLCJhY3RpdmVSZWdpb24iOiJTRSIsImRldmljZUxhdCI6NTkuMzMwMDAxODMxMDU0NjksImRldmljZUxvbiI6MTguMDY5OTk5Njk0ODI0MjIsInByZWZlcnJlZExhbmd1YWdlIjoiZW4iLCJkZXZpY2VUeXBlIjoid2ViIiwiZGV2aWNlVmVyc2lvbiI6IjEyMi4wLjAiLCJkZXZpY2VNYWtlIjoiY2hyb21lIiwiZGV2aWNlTW9kZWwiOiJ3ZWIiLCJhcHBOYW1lIjoid2ViIiwiYXBwVmVyc2lvbiI6IjkuMjAuMC04OTI1ODI5MDI2NDgzODUxNWUyNjRmNWIwNTFiN2MxNjAyYTU4NDgyIiwiY2xpZW50SUQiOiI0NjRlNjJiZS02YmIxLTQxYTQtYjdlYi1iYzViNDE3MGY0NmEiLCJjbUF1ZGllbmNlSUQiOiIiLCJpc0NsaWVudEROVCI6ZmFsc2UsInVzZXJJRCI6IiIsImxvZ0xldmVsIjoiREVGQVVMVCIsInRpbWVab25lIjoiRXVyb3BlL1N0b2NraG9sbSIsInNlcnZlclNpZGVBZHMiOmZhbHNlLCJlMmVCZWFjb25zIjpmYWxzZSwiZmVhdHVyZXMiOnsibXVsdGlQb2RBZHMiOnsiY29ob3J0IjoiIiwiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVyQWRTZXNzaW9uRXZlbnQiOnsiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVyRGFzaE5nIjp7ImppdFBhY2siOiJyZXBhY2tKaXQsZGVjcnlwdCJ9LCJzdGl0Y2hlckhsc05nIjp7ImRlbXV4ZWRBdWRpbyI6ImppdCJ9LCJzdGl0Y2hlckhsc05nVmxsIjp7ImVuYWJsZWQiOnRydWV9LCJzdGl0Y2hlckhsc05nVm9kIjp7ImVuYWJsZWQiOnRydWV9fSwiZm1zUGFyYW1zIjp7ImZ3VmNJRDIiOiI0NjRlNjJiZS02YmIxLTQxYTQtYjdlYi1iYzViNDE3MGY0NmEiLCJmd1ZjSUQyQ29wcGEiOiI0NjRlNjJiZS02YmIxLTQxYTQtYjdlYi1iYzViNDE3MGY0NmEiLCJjdXN0b21QYXJhbXMiOnsiZm1zX2xpdmVyYW1wX2lkbCI6IiIsImZtc19lbWFpbGhhc2giOiIiLCJmbXNfc3Vic2NyaWJlcmlkIjoiIiwiZm1zX2lmYSI6IiIsImZtc19pZGZ2IjoiIiwiZm1zX3VzZXJpZCI6IjQ2NGU2MmJlLTZiYjEtNDFhNC1iN2ViLWJjNWI0MTcwZjQ2YSIsImZtc192Y2lkMnR5cGUiOiJ1c2VyaWQiLCJmbXNfcmFtcF9pZCI6IiIsImZtc19oaF9yYW1wX2lkIjoiIiwiZm1zX2JpZGlkdHlwZSI6IiIsIl9md18zUF9VSUQiOiIiLCJmbXNfcnVsZWlkIjoiMTAwMDAsMTAwMDksMTAwMTMsMTAwMTQsMTAwMTYsMTAwMTUsMTAwMjAsMTAwMjEsMTAwMjIsMTAwMjMsMTAwMjUifX0sInNlc3Npb25TdGFydFRpbWUiOjE3OTgzMjA1MDEwOTUsImlzcyI6ImJvb3QucGx1dG8udHYiLCJzdWIiOiJwcmk6djE6cGx1dG86ZGV2aWNlczpTRTpORFkwWlRZeVltVXRObUppTVMwME1XRTBMV0kzWldJdFltTTFZalF4TnpCbU5EWmgiLCJhdWQiOiIqLnBsdXRvLnR2IiwiZXhwIjoxNzk4NDA2OTAxLCJpYXQiOjE3OTgzMjA1MDEsImp0aSI6IjVjM2MxZjczLTkxYzAtNDFlNi1iZGIxLTkwYThlZTdiZThiMyJ9.-q9H_9Wg66KZH4iivOdJyhyUQ2XadPHU1DgpExKAncc&includeExtendedEvents=true",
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
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/69dd5d7bfcb9bf5e3063cb16/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6IjJkYTQyZmUwLTQ4ZmEtNGMyMy04YmI2LTZjMzczMWFlNzljOSIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiIyZDM1M2VmZi0wMWJlLTExZjItOGY5MS1iZTFhMWE3NzI5MDYiLCJjbGllbnRJUCI6IjE5Mi4yMDYuMTUxLjEzMSIsImNpdHkiOiJUb3JvbnRvIiwicG9zdGFsQ29kZSI6Im01diAwczgiLCJjb3VudHJ5IjoiQ0EiLCJkbWEiOjAsImFjdGl2ZVJlZ2lvbiI6IkNBIiwiZGV2aWNlTGF0Ijo0My42NTAwMDE1MjU4Nzg5MDYsImRldmljZUxvbiI6LTc5LjM3OTk5NzI1MzQxNzk3LCJwcmVmZXJyZWRMYW5ndWFnZSI6ImVuIiwiZGV2aWNlVHlwZSI6IndlYiIsImRldmljZVZlcnNpb24iOiIxMjIuMC4wIiwiZGV2aWNlTWFrZSI6ImNocm9tZSIsImRldmljZU1vZGVsIjoid2ViIiwiYXBwTmFtZSI6IndlYiIsImFwcFZlcnNpb24iOiI5LjIwLjAtODkyNTgyOTAyNjQ4Mzg1MTVlMjY0ZjViMDUxYjdjMTYwMmE1ODQ4MiIsImNsaWVudElEIjoiM2IwMjkzMDgtZTU5Ny00YmQ1LWJjM2UtNzQyNDljNTMxNGFkIiwiY21BdWRpZW5jZUlEIjoiIiwiaXNDbGllbnRETlQiOmZhbHNlLCJ1c2VySUQiOiIiLCJsb2dMZXZlbCI6IkRFRkFVTFQiLCJ0aW1lWm9uZSI6IkFtZXJpY2EvVG9yb250byIsInNlcnZlclNpZGVBZHMiOmZhbHNlLCJlMmVCZWFjb25zIjpmYWxzZSwiZmVhdHVyZXMiOnsibXVsdGlQb2RBZHMiOnsiY29ob3J0IjoiIiwiZW5hYmxlZCI6dHJ1ZX0sInNlYXJjaEFQSSI6eyJxdWVyeVZlcnNpb24iOiJoeWJyaWQifSwic3RpdGNoZXJBZFNlc3Npb25FdmVudCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJEYXNoTmciOnsiaml0UGFjayI6InJlcGFja0ppdCxkZWNyeXB0In0sInN0aXRjaGVySGxzTmciOnsiZGVtdXhlZEF1ZGlvIjoiaml0In0sInN0aXRjaGVySGxzTmdWbGwiOnsiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVySGxzTmdWb2QiOnsiZW5hYmxlZCI6dHJ1ZX19LCJmbXNQYXJhbXMiOnsiZndWY0lEMiI6IjNiMDI5MzA4LWU1OTctNGJkNS1iYzNlLTc0MjQ5YzUzMTRhZCIsImZ3VmNJRDJDb3BwYSI6IjNiMDI5MzA4LWU1OTctNGJkNS1iYzNlLTc0MjQ5YzUzMTRhZCIsImN1c3RvbVBhcmFtcyI6eyJmbXNfbGl2ZXJhbXBfaWRsIjoiIiwiZm1zX2VtYWlsaGFzaCI6IiIsImZtc19zdWJzY3JpYmVyaWQiOiIiLCJmbXNfaWZhIjoiIiwiZm1zX2lkZnYiOiIiLCJmbXNfdXNlcmlkIjoiM2IwMjkzMDgtZTU5Ny00YmQ1LWJjM2UtNzQyNDljNTMxNGFkIiwiZm1zX3ZjaWQydHlwZSI6InVzZXJpZCIsImZtc19yYW1wX2lkIjoiIiwiZm1zX2hoX3JhbXBfaWQiOiIiLCJmbXNfYmlkaWR0eXBlIjoiMTA0NSwxMDM1LDEwMTUiLCJfZndfM1BfVUlEIjoiSURMOkFub08ycjluenNieFpOWDh3QjBJZjRYVVBMVktfbzZXakR4N0N6QW1JZ1hPWjVUMjVFZERWRFEyMXJ5Xzdpck5WSDFYcnBQM1hFd2dtVm91MV9YVnJZa3pwWWZfN2xBMExLcTBIbzJ1QWxjY01Ha3hOU2I1cWF1dXNvLUhIbUdhenVoSS1GTjdfaTdaU25zbFVMMHZ0OElQeGJZMUpkSUlLRWVYTWM2V1ZMb1kyYWZzZmQzYWVaQmFNTHg1OTdYZzQ5ZWVBMUZKTmF3NzhGbVY0NnM0Q0t0QXJnSE5UUVotWnlDamhpM0RDY0xpTERKSTQxWlcwRUV4NS1NRGI4OXN6UFNCSTJadDJvYm5mMnlndEJuSThZUzRudkFwTHBLdEpNMXBmbHNqdENKQlpWaVVPTXFEalNMUG01UEl1RUgxNl9LR0VTQ0xYQUF0RlRrV2ZiUERhTkpIVFRwSVNGblRqbFVyMnJBU3pBLGNvbm5lY3RpZDpWYkRhSEJMUDRtZDJhVWlZUU1sdG9LdDFrVmZDci1CMU0yaEZDTzAyaXZlZUpyNklaazNjcGNsa3dsbU5ObVo3MWF4QkZGNGh2U19kQXZwcEhKZmFVdyxVSUQyOkE0QUFBRk0ycE95OGdaWFN0azRkZW5oSFI3U1plOUpVc3JwZGpLd29WVGo2ZVd0QkNTVUNBS1hTX25pdEliZkZ0djl6LVcyZExhMkNIRFpSQWFTdmNocXlHWHBsc0lnSGJmYmZXNWRkcXdYTVZCQWV4NERKSkU4ZFNsbGxHZmpTQk1vYzdKQXlJNHBrSGdRM09tWTRNSGhaR3hoR0E3QW83UGlVazhaNmdZQzQ1a2RIMGxRMW9XSUlMSVVURVd5bDMycXdqZjNvVHYyaTR5M2ZHTDh6aEJ0Wjd3IiwiZm1zX3J1bGVpZCI6IjEwMDAwLDEwMDA5In19LCJzZXNzaW9uU3RhcnRUaW1lIjoxNzk4MzUyNjcxNTc4LCJpc3MiOiJib290LnBsdXRvLnR2Iiwic3ViIjoicHJpOnYxOnBsdXRvOmRldmljZXM6Q0E6TTJJd01qa3pNRGd0WlRVNU55MDBZbVExTFdKak0yVXROelF5TkRsak5UTXhOR0ZrIiwiYXVkIjoiKi5wbHV0by50diIsImV4cCI6MTc5ODQzOTA3MSwiaWF0IjoxNzk4MzUyNjcxLCJqdGkiOiI1M2NlMDY4NS03NzM1LTQ2OGYtODExZS00YzFhMjlkZDY4NTIifQ.agL5W6vNtk1PD5jFfA3LDvfctPZMCbW9ML51_3NYkDI&includeExtendedEvents=true",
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
    "score": 24.4,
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
    "score": 24.4,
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
        "url": "https://dai.google.com/linear/hls/pa/event/f4TrySe8SoiGF8Lu3EIq1g/stream/6ab7413f-0325-4016-9006-6d1821d60de3:TUL/master.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://raw.githubusercontent.com/Free-TV/IPTV/master/playlist.m3u8",
    "verified_count": 2,
    "score": 61.33,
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
    "score": 66.65,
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
    "verified_count": 4,
    "score": 99.97,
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
    "score": 33.29,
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
    "score": 26.29,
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
    "score": 33.32,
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
    "score": 33.29,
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
    "score": 32.67,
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
    "score": 33.2,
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
    "score": 32.67,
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
    "score": 33.01,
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
