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
    "http://45.228.234.30:16000/play/a00y/index.m3u8",
    "http://85.237.89.160:9590/usa-s/ESPN-HD/index.m3u8",
    "http://85.237.89.160:9590/usa-s/FOX-SPORTS-1/index.m3u8#fb:M3U_World_4K",
    "http://88.212.15.50/live/test_black/playlist.m3u8",
    "http://88.212.7.14/live/travel_xp/index.m3u8",
    "http://amg00627-banijaygroup-surviour-uk-samsunguk-uyz22.amagi.tv/ts-eu-w1-n2/playlist/amg00627-banijaygroup-survivor-samsunguk/playlist.m3u8",
    "http://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/anandatv.stream/index.m3u8",
    "http://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/rtv-sg.stream/index.m3u8",
    "http://hz1.teleport.cc/HLS/SD0.ts",
    "http://live.playmax.live/matribhumi/index.m3u8",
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
    "https://amg01444-tennischannelth-tennischannelnl-samsungnl-x3dq1.amagi.tv/playlist/amg01444-tennischannelth-tennischannelnl-samsungnl/playlist.m3u8",
    "https://amg01448-samsungin-news18bangla-samsungin-ad-qy.amagi.tv/ts-eu-w1-n2/playlist/amg01448-samsungin-news18bangla-samsungin/cb573e1e657b6c9098c93878d1f14682a07b3dcb0e6c886470af4a9765d9775884b7e1bfb415aa204cd717d80e0c69484d168b59822966928c01f1152b791473849bb46baac15056ef8d102b28b36a7d00a85f57893a56218ea7495ec779b0205246b05e6d507f88b85fae6b53c4d60b96772ddfaec0633b75090a9f555bb0a05af09daa676de0bd5a7c2e62a74a26f5bf27978d58eed4c438da12c223b236b5a8c2f5a2301f525c51836acc3b1b4c2a3db88d7c81c05eb7a0fa2b4cf4cebec47c278494b284240b87544b55f6f8dfb06bb5739cc34d090746de54e919d89dad4bd3c771e3511958857f083218a9c1496824a1aa8c85e80a12b361feaeecce497df3dd39775dc061d423646ddead8b5cbc9244cdf60f8cba7c0578d8c913a4cbe6caaf919d5a9020fdc2f6b3345601365755c80ef4da4ed33bd275ad8142730c0d77ac9c54d68f960b633501d5d62cb3797e95d28596c7745288073f5ffb6bcd541566af65392a054c26149cd4efba0bd56dbd853c3ddb50f381351eccd3/156/1920x1080_2790000/index.m3u8",
    "https://amg01448-samsungin-tv9bangla-samsungin-9lgnh.amagi.tv/playlist/amg01448-samsungin-tv9bangla-samsungin/playlist.m3u8",
    "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/423780/117144161/7ccd289a8a91cc0bd69ea697db6a60e3/hls-v2/1200-00391.ts",
    "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/423780/117144161/7ccd289a8a91cc0bd69ea697db6a60e3/hls-v2/1200-00392.ts",
    "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/423780/117144161/7ccd289a8a91cc0bd69ea697db6a60e3/hls-v2/1200-00396.ts",
    "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/423780/117144161/7ccd289a8a91cc0bd69ea697db6a60e3/hls-v2/512-00390.ts",
    "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/423780/117144161/7ccd289a8a91cc0bd69ea697db6a60e3/hls-v2/512-00391.ts",
    "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/423780/117144161/7ccd289a8a91cc0bd69ea697db6a60e3/hls-v2/512-00393.ts",
    "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/423780/117144161/7ccd289a8a91cc0bd69ea697db6a60e3/hls-v2/512-00396.ts",
    "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/1200-00183.ts",
    "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/1200-00185.ts",
    "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/1200-00186.ts",
    "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/512-00188.ts",
    "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/512-00190.ts",
    "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/512-00192.ts",
    "https://banglajagotv.livebox.co.in/banglajagohls/24x7.m3u8",
    "https://cc-3cyxq80qusspd.akamaized.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-3cyxq80qusspd/playlist.m3u8",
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
    "https://d2lk5u59tns74c.cloudfront.net/out/v1/60ab07b02a2942498cdd81f045a625a1/index.m3u8",
    "https://d2lk5u59tns74c.cloudfront.net/out/v1/75f3183e143240a29fbddd502a6a3f8d/index.m3u8",
    "https://d2lk5u59tns74c.cloudfront.net/out/v1/aed713462c734923aac946a547265288/index.m3u8",
    "https://d2lk5u59tns74c.cloudfront.net/out/v1/ffc601b3dc8d41c5b09115702538d75a/index.m3u8",
    "https://d3f088nnrrvkwf.cloudfront.net/v1/amc_anime_x_hidive_1/samsungheadend_us/latest/main/hls/playlist.m3u8",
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
    "https://raw.githubusercontent.com/iptv-org/iptv/master/streams/bd.m3u",
    "https://raw.githubusercontent.com/iptv-org/iptv/master/streams/in.m3u",
    "https://rtvelivestream.rtve.es/rtvesec/24h/24h_main_dvr.m3u8",
    "https://samitaorigin.tangotv.in/APNAPUNJAB/SAMITAORIGIN/index.m3u8",
    "https://samsungau-rialtosamsungaustralia-al2rg.amagi.tv/playlist/samsungau-rialtosamsungaustralia/playlist.m3u8",
    "https://server.thelegitpro.in/kalingatv/kalingatv/index.m3u8",
    "https://server.zillarbarta.com/zbbhakti/index.m3u8",
    "https://server.zillarbarta.com/zbcatun/video.m3u8",
    "https://stream.diyatvinc.com/diya.m3u8",
    "https://stream.ottlive.co.in/aajkikhabar/index.m3u8",
    "https://stream.ottlive.co.in/aryatvtamil/index.m3u8",
    "https://stream.ottlive.co.in/rplusgold/index.m3u8",
    "https://streams.tangotv.in/REPUBLICBHARAT/ORIGIN/index.m3u8",
    "https://streams.tangotv.in/SHEMAROOTV/ORIGIN/index.m3u8",
    "https://toffeelive.com/en",
    "https://vglivessai.akamaized.net/sg/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/7c8ab820-a4ad-4c48-b326-2d7bc6639cef/index.m3u8",
    "https://yuppnimrestreammum.akamaized.net/181224/smil:aradanatv.smil/playlist.m3u8?hdnts=st=1735898689~exp=1835898688~acl=*~hmac=f5fe24724fe05481e3841f9eb5ab8efdee0a3dd83645ae9dcf45703f525bab7b",
]

SYNTHESIZED_ENDPOINT_DETAILS: List[Dict[str, Any]] = [
  {
    "url": "http://103.190.133.68:1935/news21live/live/chunklist_w870394000.m3u8",
    "verified_count": 1,
    "score": 31.41,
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
    "score": 33.28,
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
    "score": 21.9,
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
    "score": 33.32,
    "verified_streams": [
      {
        "url": "http://31.42.176.223:80/live.ts?channelId=132160&uid=10223&deviceMac=00:1A:79:07:07:43#K3NDC",
        "kind": "ts",
        "reason": "verified_mpeg_ts"
      }
    ]
  },
  {
    "url": "http://45.228.234.30:16000/play/a00y/index.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "http://45.228.234.30:16000/play/a00y/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "http://85.237.89.160:9590/usa-s/ESPN-HD/index.m3u8",
    "verified_count": 1,
    "score": 25.33,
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
    "score": 18.23,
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
    "score": 20.46,
    "verified_streams": [
      {
        "url": "http://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/rtv-sg.stream/index.m3u8",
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
    "url": "http://live.playmax.live/matribhumi/index.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "http://live.playmax.live/matribhumi/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "http://stream.mediawork.cz/retrotv//retrotvHQ1/playlist.m3u8",
    "verified_count": 1,
    "score": 33.29,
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
    "score": 31.41,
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
    "score": 27.73,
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
    "score": 31.41,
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
    "score": 31.41,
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
    "score": 33.32,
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
    "score": 31.41,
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
    "score": 33.31,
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
    "score": 31.41,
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
    "score": 31.41,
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
    "score": 31.41,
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
    "score": 31.41,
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
    "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/423780/117144161/7ccd289a8a91cc0bd69ea697db6a60e3/hls-v2/1200-00391.ts",
    "verified_count": 1,
    "score": 32.59,
    "verified_streams": [
      {
        "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/423780/117144161/7ccd289a8a91cc0bd69ea697db6a60e3/hls-v2/1200-00391.ts",
        "kind": "ts",
        "reason": "verified_mpeg_ts"
      }
    ]
  },
  {
    "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/423780/117144161/7ccd289a8a91cc0bd69ea697db6a60e3/hls-v2/1200-00392.ts",
    "verified_count": 1,
    "score": 32.59,
    "verified_streams": [
      {
        "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/423780/117144161/7ccd289a8a91cc0bd69ea697db6a60e3/hls-v2/1200-00392.ts",
        "kind": "ts",
        "reason": "verified_mpeg_ts"
      }
    ]
  },
  {
    "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/423780/117144161/7ccd289a8a91cc0bd69ea697db6a60e3/hls-v2/1200-00396.ts",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/423780/117144161/7ccd289a8a91cc0bd69ea697db6a60e3/hls-v2/1200-00396.ts",
        "kind": "ts",
        "reason": "verified_mpeg_ts"
      }
    ]
  },
  {
    "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/423780/117144161/7ccd289a8a91cc0bd69ea697db6a60e3/hls-v2/512-00390.ts",
    "verified_count": 1,
    "score": 32.59,
    "verified_streams": [
      {
        "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/423780/117144161/7ccd289a8a91cc0bd69ea697db6a60e3/hls-v2/512-00390.ts",
        "kind": "ts",
        "reason": "verified_mpeg_ts"
      }
    ]
  },
  {
    "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/423780/117144161/7ccd289a8a91cc0bd69ea697db6a60e3/hls-v2/512-00391.ts",
    "verified_count": 1,
    "score": 32.81,
    "verified_streams": [
      {
        "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/423780/117144161/7ccd289a8a91cc0bd69ea697db6a60e3/hls-v2/512-00391.ts",
        "kind": "ts",
        "reason": "verified_mpeg_ts"
      }
    ]
  },
  {
    "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/423780/117144161/7ccd289a8a91cc0bd69ea697db6a60e3/hls-v2/512-00393.ts",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/423780/117144161/7ccd289a8a91cc0bd69ea697db6a60e3/hls-v2/512-00393.ts",
        "kind": "ts",
        "reason": "verified_mpeg_ts"
      }
    ]
  },
  {
    "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/423780/117144161/7ccd289a8a91cc0bd69ea697db6a60e3/hls-v2/512-00396.ts",
    "verified_count": 1,
    "score": 32.59,
    "verified_streams": [
      {
        "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/423780/117144161/7ccd289a8a91cc0bd69ea697db6a60e3/hls-v2/512-00396.ts",
        "kind": "ts",
        "reason": "verified_mpeg_ts"
      }
    ]
  },
  {
    "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/1200-00183.ts",
    "verified_count": 1,
    "score": 33.32,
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
    "score": 33.32,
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
    "score": 33.32,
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
    "score": 33.32,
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
    "score": 33.32,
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
    "score": 32.59,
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
    "score": 29.41,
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
    "score": 32.27,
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
    "score": 33.16,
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
    "url": "https://d3f088nnrrvkwf.cloudfront.net/v1/amc_anime_x_hidive_1/samsungheadend_us/latest/main/hls/playlist.m3u8",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://d3f088nnrrvkwf.cloudfront.net/v1/amc_anime_x_hidive_1/samsungheadend_us/latest/main/hls/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://da86m1sqpm3o0.cloudfront.net/28072023/smil:starasianet.smil/chunklist_b1928000.m3u8",
    "verified_count": 1,
    "score": 27.73,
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
    "score": 27.73,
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
    "score": 29.41,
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
    "score": 31.99,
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
    "score": 31.99,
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
    "score": 27.73,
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
    "url": "https://iptv-org.github.io/iptv/categories/movies.m3u",
    "verified_count": 6,
    "score": 98.02,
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
    "score": 94.23,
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
    "score": 88.51,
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
    "verified_count": 4,
    "score": 94.23,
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
      }
    ]
  },
  {
    "url": "https://iptv-org.github.io/iptv/index.m3u",
    "verified_count": 5,
    "score": 83.19,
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
    "score": 94.23,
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
    "score": 33.32,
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
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/5dbfedccc563080009b60f4a/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6ImQxMjQwZTlkLTIzZTAtNDgyOC04OGE3LTA1YjU5NWU4ZjY2MSIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiI4MzQxMDg3Ni0wMDVlLTExZjItYTkxYi02YTlhYzU3OGIzZGEiLCJjbGllbnRJUCI6Ijg0LjE3LjUwLjE3MyIsImNpdHkiOiJMb25kb24iLCJwb3N0YWxDb2RlIjoiZWMybiAzYXIiLCJjb3VudHJ5IjoiR0IiLCJkbWEiOjAsImFjdGl2ZVJlZ2lvbiI6IkdCIiwiZGV2aWNlTGF0Ijo1MS41MDk5OTgzMjE1MzMyLCJkZXZpY2VMb24iOi0wLjA3OTk5OTk5ODIxMTg2MDY2LCJwcmVmZXJyZWRMYW5ndWFnZSI6ImVuIiwiZGV2aWNlVHlwZSI6IndlYiIsImRldmljZVZlcnNpb24iOiIxMjIuMC4wIiwiZGV2aWNlTWFrZSI6ImNocm9tZSIsImRldmljZU1vZGVsIjoid2ViIiwiYXBwTmFtZSI6IndlYiIsImFwcFZlcnNpb24iOiI5LjIwLjAtODkyNTgyOTAyNjQ4Mzg1MTVlMjY0ZjViMDUxYjdjMTYwMmE1ODQ4MiIsImNsaWVudElEIjoiMjBlZDFkZGQtMGIzMS00ZGEwLWE5MzctOTMzMjE3ODU2NzBkIiwiY21BdWRpZW5jZUlEIjoiIiwiaXNDbGllbnRETlQiOmZhbHNlLCJ1c2VySUQiOiIiLCJsb2dMZXZlbCI6IkRFRkFVTFQiLCJ0aW1lWm9uZSI6IkV1cm9wZS9Mb25kb24iLCJzZXJ2ZXJTaWRlQWRzIjpmYWxzZSwiZTJlQmVhY29ucyI6ZmFsc2UsImZlYXR1cmVzIjp7Im11bHRpUG9kQWRzIjp7ImNvaG9ydCI6IiIsImVuYWJsZWQiOnRydWV9LCJzdGl0Y2hlckFkU2Vzc2lvbkV2ZW50Ijp7ImVuYWJsZWQiOnRydWV9LCJzdGl0Y2hlckRhc2hOZyI6eyJqaXRQYWNrIjoicmVwYWNrSml0LGRlY3J5cHQifSwic3RpdGNoZXJIbHNOZyI6eyJkZW11eGVkQXVkaW8iOiJqaXQifSwic3RpdGNoZXJIbHNOZ1ZsbCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJIbHNOZ1ZvZCI6eyJlbmFibGVkIjp0cnVlfX0sImZtc1BhcmFtcyI6eyJmd1ZjSUQyIjoiMjBlZDFkZGQtMGIzMS00ZGEwLWE5MzctOTMzMjE3ODU2NzBkIiwiZndWY0lEMkNvcHBhIjoiMjBlZDFkZGQtMGIzMS00ZGEwLWE5MzctOTMzMjE3ODU2NzBkIiwiY3VzdG9tUGFyYW1zIjp7ImZtc19saXZlcmFtcF9pZGwiOiIiLCJmbXNfZW1haWxoYXNoIjoiIiwiZm1zX3N1YnNjcmliZXJpZCI6IiIsImZtc19pZmEiOiIiLCJmbXNfaWRmdiI6IiIsImZtc191c2VyaWQiOiIyMGVkMWRkZC0wYjMxLTRkYTAtYTkzNy05MzMyMTc4NTY3MGQiLCJmbXNfdmNpZDJ0eXBlIjoidXNlcmlkIiwiZm1zX3JhbXBfaWQiOiIiLCJmbXNfaGhfcmFtcF9pZCI6IiIsImZtc19iaWRpZHR5cGUiOiIiLCJfZndfM1BfVUlEIjoiIiwiZm1zX3J1bGVpZCI6IjEwMDAwLDEwMDE0LDEwMDE1LDEwMDIxLDEwMDIyLDEwMDIzLDEwMDI1LDEwMDA5LDEwMDEzLDEwMDE2LDEwMDIwIn19LCJzZXNzaW9uU3RhcnRUaW1lIjoxNzk4MjAxNjMzMDkwLCJpc3MiOiJib290LnBsdXRvLnR2Iiwic3ViIjoicHJpOnYxOnBsdXRvOmRldmljZXM6R0I6TWpCbFpERmtaR1F0TUdJek1TMDBaR0V3TFdFNU16Y3RPVE16TWpFM09EVTJOekJrIiwiYXVkIjoiKi5wbHV0by50diIsImV4cCI6MTc5ODI4ODAzMywiaWF0IjoxNzk4MjAxNjMzLCJqdGkiOiIyZDM5NDQwZC0yNzY5LTRjMTUtYTZiOC1jYTZjZWEwOTExOTIifQ.402R953TD5kDWTGYMvbskF4sJKV27dH_P3Lc_HANplU&includeExtendedEvents=true",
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
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/60dafb9a0df1ba000758d37b/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6ImQxMjQwZTlkLTIzZTAtNDgyOC04OGE3LTA1YjU5NWU4ZjY2MSIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiI1OTlmYjVjNy0wMDc3LTExZjItYmU4ZS02YWRkYTY3YzcxYzUiLCJjbGllbnRJUCI6Ijg4LjI2LjI0MS4yNDgiLCJjaXR5IjoiRWl2aXNzYSIsInBvc3RhbENvZGUiOiIwNzgwMCIsImNvdW50cnkiOiJFUyIsImRtYSI6MCwiYWN0aXZlUmVnaW9uIjoiRVMiLCJkZXZpY2VMYXQiOjM4LjkwOTk5OTg0NzQxMjExLCJkZXZpY2VMb24iOjEuNDE5OTk5OTU3MDg0NjU1OCwicHJlZmVycmVkTGFuZ3VhZ2UiOiJlbiIsImRldmljZVR5cGUiOiJ3ZWIiLCJkZXZpY2VWZXJzaW9uIjoiMTIyLjAuMCIsImRldmljZU1ha2UiOiJjaHJvbWUiLCJkZXZpY2VNb2RlbCI6IndlYiIsImFwcE5hbWUiOiJ3ZWIiLCJhcHBWZXJzaW9uIjoiOS4yMC4wLTg5MjU4MjkwMjY0ODM4NTE1ZTI2NGY1YjA1MWI3YzE2MDJhNTg0ODIiLCJjbGllbnRJRCI6IjRlOTI2YmNmLWE0NTktNGEwMi1iYzVjLTk1MjE1NzIzNzFkYyIsImNtQXVkaWVuY2VJRCI6IiIsImlzQ2xpZW50RE5UIjpmYWxzZSwidXNlcklEIjoiIiwibG9nTGV2ZWwiOiJERUZBVUxUIiwidGltZVpvbmUiOiJFdXJvcGUvTWFkcmlkIiwic2VydmVyU2lkZUFkcyI6ZmFsc2UsImUyZUJlYWNvbnMiOmZhbHNlLCJmZWF0dXJlcyI6eyJtdWx0aVBvZEFkcyI6eyJjb2hvcnQiOiIiLCJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJBZFNlc3Npb25FdmVudCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJEYXNoTmciOnsiaml0UGFjayI6InJlcGFja0ppdCxkZWNyeXB0In0sInN0aXRjaGVySGxzTmciOnsiZGVtdXhlZEF1ZGlvIjoiaml0In0sInN0aXRjaGVySGxzTmdWbGwiOnsiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVySGxzTmdWb2QiOnsiZW5hYmxlZCI6dHJ1ZX19LCJmbXNQYXJhbXMiOnsiZndWY0lEMiI6IjRlOTI2YmNmLWE0NTktNGEwMi1iYzVjLTk1MjE1NzIzNzFkYyIsImZ3VmNJRDJDb3BwYSI6IjRlOTI2YmNmLWE0NTktNGEwMi1iYzVjLTk1MjE1NzIzNzFkYyIsImN1c3RvbVBhcmFtcyI6eyJmbXNfbGl2ZXJhbXBfaWRsIjoiIiwiZm1zX2VtYWlsaGFzaCI6IiIsImZtc19zdWJzY3JpYmVyaWQiOiIiLCJmbXNfaWZhIjoiIiwiZm1zX2lkZnYiOiIiLCJmbXNfdXNlcmlkIjoiNGU5MjZiY2YtYTQ1OS00YTAyLWJjNWMtOTUyMTU3MjM3MWRjIiwiZm1zX3ZjaWQydHlwZSI6InVzZXJpZCIsImZtc19yYW1wX2lkIjoiIiwiZm1zX2hoX3JhbXBfaWQiOiIiLCJmbXNfYmlkaWR0eXBlIjoiIiwiX2Z3XzNQX1VJRCI6IiIsImZtc19ydWxlaWQiOiIxMDAyMywxMDAyNSwxMDAwOSwxMDAxMywxMDAxNSwxMDAyMCwxMDAwMCwxMDAxNCwxMDAxNiwxMDAyMSwxMDAyMiJ9fSwic2Vzc2lvblN0YXJ0VGltZSI6MTc5ODIxMjMwMDY2NSwiaXNzIjoiYm9vdC5wbHV0by50diIsInN1YiI6InByaTp2MTpwbHV0bzpkZXZpY2VzOkVTOk5HVTVNalppWTJZdFlUUTFPUzAwWVRBeUxXSmpOV010T1RVeU1UVTNNak0zTVdSaiIsImF1ZCI6IioucGx1dG8udHYiLCJleHAiOjE3OTgyOTg3MDAsImlhdCI6MTc5ODIxMjMwMCwianRpIjoiMWUxZmMwNzMtY2M0NC00YWI4LTgwNDUtMjY1ZTQ4ZGE0NThmIn0.XRBGDiamW5v7lykIDpeKBKSPVKldZsIIDiAvZ2nNRRA&includeExtendedEvents=true",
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
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/642abea1283aa4000805bb5b/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6IjdhNDlmMGI2LTkyYmEtNDgyYi05MDIwLTJiMmMzZjg1ODcyOCIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiI2Yjg1NDU5NC0wMDJjLTExZjItOWI4NS1mZTdmN2NmMWM5OWMiLCJjbGllbnRJUCI6IjIxNy45NC4xODQuNjYiLCJjaXR5IjoiRHJhZ2UiLCJwb3N0YWxDb2RlIjoiMjE0MjMiLCJjb3VudHJ5IjoiREUiLCJkbWEiOjAsImFjdGl2ZVJlZ2lvbiI6IkRFIiwiZGV2aWNlTGF0Ijo1My4zNjAwMDA2MTAzNTE1NiwiZGV2aWNlTG9uIjoxMC4yMjAwMDAyNjcwMjg4MDksInByZWZlcnJlZExhbmd1YWdlIjoiZW4iLCJkZXZpY2VUeXBlIjoid2ViIiwiZGV2aWNlVmVyc2lvbiI6IjEyMi4wLjAiLCJkZXZpY2VNYWtlIjoiY2hyb21lIiwiZGV2aWNlTW9kZWwiOiJ3ZWIiLCJhcHBOYW1lIjoid2ViIiwiYXBwVmVyc2lvbiI6IjkuMjAuMC04OTI1ODI5MDI2NDgzODUxNWUyNjRmNWIwNTFiN2MxNjAyYTU4NDgyIiwiY2xpZW50SUQiOiIzYjBjZTQ2Ny1kZWI3LTQ2OTAtOTU4NS1mODQ4YjE5MDhiYWMiLCJjbUF1ZGllbmNlSUQiOiIiLCJpc0NsaWVudEROVCI6ZmFsc2UsInVzZXJJRCI6IiIsImxvZ0xldmVsIjoiREVGQVVMVCIsInRpbWVab25lIjoiRXVyb3BlL0JlcmxpbiIsInNlcnZlclNpZGVBZHMiOmZhbHNlLCJlMmVCZWFjb25zIjpmYWxzZSwiZmVhdHVyZXMiOnsibXVsdGlQb2RBZHMiOnsiY29ob3J0IjoiIiwiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVyQWRTZXNzaW9uRXZlbnQiOnsiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVyRGFzaE5nIjp7ImppdFBhY2siOiJyZXBhY2tKaXQsZGVjcnlwdCJ9LCJzdGl0Y2hlckhsc05nIjp7ImRlbXV4ZWRBdWRpbyI6ImppdCJ9LCJzdGl0Y2hlckhsc05nVmxsIjp7ImVuYWJsZWQiOnRydWV9LCJzdGl0Y2hlckhsc05nVm9kIjp7ImVuYWJsZWQiOnRydWV9fSwiZm1zUGFyYW1zIjp7ImZ3VmNJRDIiOiIzYjBjZTQ2Ny1kZWI3LTQ2OTAtOTU4NS1mODQ4YjE5MDhiYWMiLCJmd1ZjSUQyQ29wcGEiOiIzYjBjZTQ2Ny1kZWI3LTQ2OTAtOTU4NS1mODQ4YjE5MDhiYWMiLCJjdXN0b21QYXJhbXMiOnsiZm1zX2xpdmVyYW1wX2lkbCI6IiIsImZtc19lbWFpbGhhc2giOiIiLCJmbXNfc3Vic2NyaWJlcmlkIjoiIiwiZm1zX2lmYSI6IiIsImZtc19pZGZ2IjoiIiwiZm1zX3VzZXJpZCI6IjNiMGNlNDY3LWRlYjctNDY5MC05NTg1LWY4NDhiMTkwOGJhYyIsImZtc192Y2lkMnR5cGUiOiJ1c2VyaWQiLCJmbXNfcmFtcF9pZCI6IiIsImZtc19oaF9yYW1wX2lkIjoiIiwiZm1zX2JpZGlkdHlwZSI6IiIsIl9md18zUF9VSUQiOiIiLCJmbXNfcnVsZWlkIjoiMTAwMDksMTAwMTQsMTAwMjAsMTAwMDAsMTAwMTMsMTAwMTYsMTAwMTUsMTAwMjEsMTAwMjIsMTAwMjMsMTAwMjUifX0sInNlc3Npb25TdGFydFRpbWUiOjE3OTgxODAxMTg0MzYsImlzcyI6ImJvb3QucGx1dG8udHYiLCJzdWIiOiJwcmk6djE6cGx1dG86ZGV2aWNlczpERTpNMkl3WTJVME5qY3RaR1ZpTnkwME5qa3dMVGsxT0RVdFpqZzBPR0l4T1RBNFltRmoiLCJhdWQiOiIqLnBsdXRvLnR2IiwiZXhwIjoxNzk4MjY2NTE4LCJpYXQiOjE3OTgxODAxMTgsImp0aSI6Ijk0MjgyM2Q5LTRiNGYtNGM3Yy04ZTRiLTdlNDU2ZWY4YTcxOSJ9.etp-Ch2C_QaEaBGyn257DsbouQAGnXc6t_MWQqxp8r8&includeExtendedEvents=true",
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
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/6514346fa76507000887d441/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6ImQxMjQwZTlkLTIzZTAtNDgyOC04OGE3LTA1YjU5NWU4ZjY2MSIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiI4NGJlMmE4OC0wMDVlLTExZjItYTZjYi04ZWZkYjY4MTk2MzAiLCJjbGllbnRJUCI6Ijg0LjE3LjUwLjE3MyIsImNpdHkiOiJMb25kb24iLCJwb3N0YWxDb2RlIjoiZWMybiAzYXIiLCJjb3VudHJ5IjoiR0IiLCJkbWEiOjAsImFjdGl2ZVJlZ2lvbiI6IkdCIiwiZGV2aWNlTGF0Ijo1MS41MDk5OTgzMjE1MzMyLCJkZXZpY2VMb24iOi0wLjA3OTk5OTk5ODIxMTg2MDY2LCJwcmVmZXJyZWRMYW5ndWFnZSI6ImVuIiwiZGV2aWNlVHlwZSI6IndlYiIsImRldmljZVZlcnNpb24iOiIxMjIuMC4wIiwiZGV2aWNlTWFrZSI6ImNocm9tZSIsImRldmljZU1vZGVsIjoid2ViIiwiYXBwTmFtZSI6IndlYiIsImFwcFZlcnNpb24iOiI5LjIwLjAtODkyNTgyOTAyNjQ4Mzg1MTVlMjY0ZjViMDUxYjdjMTYwMmE1ODQ4MiIsImNsaWVudElEIjoiZWZmN2U0NzktMTEyZi00OTM4LTkzNjMtMjAwZWUzNjQ1ZTAzIiwiY21BdWRpZW5jZUlEIjoiIiwiaXNDbGllbnRETlQiOmZhbHNlLCJ1c2VySUQiOiIiLCJsb2dMZXZlbCI6IkRFRkFVTFQiLCJ0aW1lWm9uZSI6IkV1cm9wZS9Mb25kb24iLCJzZXJ2ZXJTaWRlQWRzIjpmYWxzZSwiZTJlQmVhY29ucyI6ZmFsc2UsImZlYXR1cmVzIjp7Im11bHRpUG9kQWRzIjp7ImNvaG9ydCI6IiIsImVuYWJsZWQiOnRydWV9LCJzdGl0Y2hlckFkU2Vzc2lvbkV2ZW50Ijp7ImVuYWJsZWQiOnRydWV9LCJzdGl0Y2hlckRhc2hOZyI6eyJqaXRQYWNrIjoicmVwYWNrSml0LGRlY3J5cHQifSwic3RpdGNoZXJIbHNOZyI6eyJkZW11eGVkQXVkaW8iOiJqaXQifSwic3RpdGNoZXJIbHNOZ1ZsbCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJIbHNOZ1ZvZCI6eyJlbmFibGVkIjp0cnVlfX0sImZtc1BhcmFtcyI6eyJmd1ZjSUQyIjoiZWZmN2U0NzktMTEyZi00OTM4LTkzNjMtMjAwZWUzNjQ1ZTAzIiwiZndWY0lEMkNvcHBhIjoiZWZmN2U0NzktMTEyZi00OTM4LTkzNjMtMjAwZWUzNjQ1ZTAzIiwiY3VzdG9tUGFyYW1zIjp7ImZtc19saXZlcmFtcF9pZGwiOiIiLCJmbXNfZW1haWxoYXNoIjoiIiwiZm1zX3N1YnNjcmliZXJpZCI6IiIsImZtc19pZmEiOiIiLCJmbXNfaWRmdiI6IiIsImZtc191c2VyaWQiOiJlZmY3ZTQ3OS0xMTJmLTQ5MzgtOTM2My0yMDBlZTM2NDVlMDMiLCJmbXNfdmNpZDJ0eXBlIjoidXNlcmlkIiwiZm1zX3JhbXBfaWQiOiIiLCJmbXNfaGhfcmFtcF9pZCI6IiIsImZtc19iaWRpZHR5cGUiOiIiLCJfZndfM1BfVUlEIjoiIiwiZm1zX3J1bGVpZCI6IjEwMDAwLDEwMDA5LDEwMDE0LDEwMDE2LDEwMDIyLDEwMDI1LDEwMDEzLDEwMDE1LDEwMDIwLDEwMDIxLDEwMDIzIn19LCJzZXNzaW9uU3RhcnRUaW1lIjoxNzk4MjAxNjM1NTg4LCJpc3MiOiJib290LnBsdXRvLnR2Iiwic3ViIjoicHJpOnYxOnBsdXRvOmRldmljZXM6R0I6WldabU4yVTBOemt0TVRFeVppMDBPVE00TFRrek5qTXRNakF3WldVek5qUTFaVEF6IiwiYXVkIjoiKi5wbHV0by50diIsImV4cCI6MTc5ODI4ODAzNSwiaWF0IjoxNzk4MjAxNjM1LCJqdGkiOiI2NzJiZjBmNS0wZDQ0LTQ0MWMtYjA3OC0yMGU5MTQ2Y2E1ODgifQ.axXmvQokDbebOjl19HphNVQzL80Bk248axPhSV-msks&includeExtendedEvents=true",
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
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/654a4ab92c1d330008657ae5/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6IjdhNDlmMGI2LTkyYmEtNDgyYi05MDIwLTJiMmMzZjg1ODcyOCIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiJhOGMwOGQzNi0wMDQ1LTExZjItYWMzYy05ZTcyMWRiZmQyZmIiLCJjbGllbnRJUCI6IjE5Mi4zNi4yNy43IiwiY2l0eSI6IkNvcGVuaGFnZW4iLCJwb3N0YWxDb2RlIjoiMTA1MCIsImNvdW50cnkiOiJESyIsImRtYSI6MCwiYWN0aXZlUmVnaW9uIjoiREsiLCJkZXZpY2VMYXQiOjU1LjY4MDAwMDMwNTE3NTc4LCJkZXZpY2VMb24iOjEyLjU5MDAwMDE1MjU4Nzg5LCJwcmVmZXJyZWRMYW5ndWFnZSI6ImVuIiwiZGV2aWNlVHlwZSI6IndlYiIsImRldmljZVZlcnNpb24iOiIxMjIuMC4wIiwiZGV2aWNlTWFrZSI6ImNocm9tZSIsImRldmljZU1vZGVsIjoid2ViIiwiYXBwTmFtZSI6IndlYiIsImFwcFZlcnNpb24iOiI5LjIwLjAtODkyNTgyOTAyNjQ4Mzg1MTVlMjY0ZjViMDUxYjdjMTYwMmE1ODQ4MiIsImNsaWVudElEIjoiN2RjN2FjM2ItZjc3NC00MGMwLTliZjMtMDY4MWU2ZTg2NmM2IiwiY21BdWRpZW5jZUlEIjoiIiwiaXNDbGllbnRETlQiOmZhbHNlLCJ1c2VySUQiOiIiLCJsb2dMZXZlbCI6IkRFRkFVTFQiLCJ0aW1lWm9uZSI6IkV1cm9wZS9Db3BlbmhhZ2VuIiwic2VydmVyU2lkZUFkcyI6ZmFsc2UsImUyZUJlYWNvbnMiOmZhbHNlLCJmZWF0dXJlcyI6eyJtdWx0aVBvZEFkcyI6eyJjb2hvcnQiOiIiLCJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJBZFNlc3Npb25FdmVudCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJEYXNoTmciOnsiaml0UGFjayI6InJlcGFja0ppdCxkZWNyeXB0In0sInN0aXRjaGVySGxzTmciOnsiZGVtdXhlZEF1ZGlvIjoiaml0In0sInN0aXRjaGVySGxzTmdWbGwiOnsiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVySGxzTmdWb2QiOnsiZW5hYmxlZCI6dHJ1ZX19LCJmbXNQYXJhbXMiOnsiZndWY0lEMiI6IjdkYzdhYzNiLWY3NzQtNDBjMC05YmYzLTA2ODFlNmU4NjZjNiIsImZ3VmNJRDJDb3BwYSI6IjdkYzdhYzNiLWY3NzQtNDBjMC05YmYzLTA2ODFlNmU4NjZjNiIsImN1c3RvbVBhcmFtcyI6eyJmbXNfbGl2ZXJhbXBfaWRsIjoiIiwiZm1zX2VtYWlsaGFzaCI6IiIsImZtc19zdWJzY3JpYmVyaWQiOiIiLCJmbXNfaWZhIjoiIiwiZm1zX2lkZnYiOiIiLCJmbXNfdXNlcmlkIjoiN2RjN2FjM2ItZjc3NC00MGMwLTliZjMtMDY4MWU2ZTg2NmM2IiwiZm1zX3ZjaWQydHlwZSI6InVzZXJpZCIsImZtc19yYW1wX2lkIjoiIiwiZm1zX2hoX3JhbXBfaWQiOiIiLCJmbXNfYmlkaWR0eXBlIjoiIiwiX2Z3XzNQX1VJRCI6IiIsImZtc19ydWxlaWQiOiIxMDAwMCwxMDAwOSwxMDAxNCwxMDAxNSwxMDAyMCwxMDAyMiwxMDAyMywxMDAyNSwxMDAxMywxMDAxNiwxMDAyMSJ9fSwic2Vzc2lvblN0YXJ0VGltZSI6MTc5ODE5MDk1ODU4NCwiaXNzIjoiYm9vdC5wbHV0by50diIsInN1YiI6InByaTp2MTpwbHV0bzpkZXZpY2VzOkRLOk4yUmpOMkZqTTJJdFpqYzNOQzAwTUdNd0xUbGlaak10TURZNE1XVTJaVGcyTm1NMiIsImF1ZCI6IioucGx1dG8udHYiLCJleHAiOjE3OTgyNzczNTgsImlhdCI6MTc5ODE5MDk1OCwianRpIjoiNGEwZDBhN2YtN2EyZS00NWUzLWFkMmEtYjZmMWJkYjUzNzc1In0.mbsWTvl81kJCu3vd0iJhmDnEAO37x39n2oR06NWzTdo&includeExtendedEvents=true",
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
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/655ca7405812e80008883d4e/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6ImQxMjQwZTlkLTIzZTAtNDgyOC04OGE3LTA1YjU5NWU4ZjY2MSIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiI1MTlmYzk4NS0wMDVmLTExZjItYWQ0Yi05ZWJhMjNkM2FhMzAiLCJjbGllbnRJUCI6IjE5Mi4zNi4yNy43IiwiY2l0eSI6IkNvcGVuaGFnZW4iLCJwb3N0YWxDb2RlIjoiMTA1MCIsImNvdW50cnkiOiJESyIsImRtYSI6MCwiYWN0aXZlUmVnaW9uIjoiREsiLCJkZXZpY2VMYXQiOjU1LjY4MDAwMDMwNTE3NTc4LCJkZXZpY2VMb24iOjEyLjU5MDAwMDE1MjU4Nzg5LCJwcmVmZXJyZWRMYW5ndWFnZSI6ImVuIiwiZGV2aWNlVHlwZSI6IndlYiIsImRldmljZVZlcnNpb24iOiIxMjIuMC4wIiwiZGV2aWNlTWFrZSI6ImNocm9tZSIsImRldmljZU1vZGVsIjoid2ViIiwiYXBwTmFtZSI6IndlYiIsImFwcFZlcnNpb24iOiI5LjIwLjAtODkyNTgyOTAyNjQ4Mzg1MTVlMjY0ZjViMDUxYjdjMTYwMmE1ODQ4MiIsImNsaWVudElEIjoiY2RlMTQxZmUtMDk5Yi00MDZjLWJhZDAtM2VhODBiMjgyNjUyIiwiY21BdWRpZW5jZUlEIjoiIiwiaXNDbGllbnRETlQiOmZhbHNlLCJ1c2VySUQiOiIiLCJsb2dMZXZlbCI6IkRFRkFVTFQiLCJ0aW1lWm9uZSI6IkV1cm9wZS9Db3BlbmhhZ2VuIiwic2VydmVyU2lkZUFkcyI6ZmFsc2UsImUyZUJlYWNvbnMiOmZhbHNlLCJmZWF0dXJlcyI6eyJtdWx0aVBvZEFkcyI6eyJjb2hvcnQiOiIiLCJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJBZFNlc3Npb25FdmVudCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJEYXNoTmciOnsiaml0UGFjayI6InJlcGFja0ppdCxkZWNyeXB0In0sInN0aXRjaGVySGxzTmciOnsiZGVtdXhlZEF1ZGlvIjoiaml0In0sInN0aXRjaGVySGxzTmdWbGwiOnsiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVySGxzTmdWb2QiOnsiZW5hYmxlZCI6dHJ1ZX19LCJzZXNzaW9uU3RhcnRUaW1lIjoxNzk4MjAxOTc5MzIyLCJpc3MiOiJib290LnBsdXRvLnR2Iiwic3ViIjoicHJpOnYxOnBsdXRvOmRldmljZXM6REs6WTJSbE1UUXhabVV0TURrNVlpMDBNRFpqTFdKaFpEQXRNMlZoT0RCaU1qZ3lOalV5IiwiYXVkIjoiKi5wbHV0by50diIsImV4cCI6MTc5ODI4ODM3OSwiaWF0IjoxNzk4MjAxOTc5LCJqdGkiOiI5Y2NiM2QzZS1lNDRkLTQxYjAtYTJmZi1hYjhiOWY0MmJkNmQifQ.7UZLx5Ni3J5xVB2GjdScQGJ5IB1lVKq4eF9hDkT6Iac&includeExtendedEvents=true",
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
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/6578843432c1b300089a9a98/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6ImQxMjQwZTlkLTIzZTAtNDgyOC04OGE3LTA1YjU5NWU4ZjY2MSIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiJmZTQzMWQ1MC0wMDc3LTExZjItYTFlOC04YTcwMzAxODg5MjAiLCJjbGllbnRJUCI6Ijc4LjI2LjM4LjEwMyIsImNpdHkiOiJWYWFnIiwicG9zdGFsQ29kZSI6IjgyODkiLCJjb3VudHJ5IjoiTk8iLCJkbWEiOjAsImFjdGl2ZVJlZ2lvbiI6Ik5PIiwiZGV2aWNlTGF0Ijo2Ny4xMjk5OTcyNTM0MTc5NywiZGV2aWNlTG9uIjoxNC4wNjAwMDA0MTk2MTY3LCJwcmVmZXJyZWRMYW5ndWFnZSI6ImVuIiwiZGV2aWNlVHlwZSI6IndlYiIsImRldmljZVZlcnNpb24iOiIxMjIuMC4wIiwiZGV2aWNlTWFrZSI6ImNocm9tZSIsImRldmljZU1vZGVsIjoid2ViIiwiYXBwTmFtZSI6IndlYiIsImFwcFZlcnNpb24iOiI5LjIwLjAtODkyNTgyOTAyNjQ4Mzg1MTVlMjY0ZjViMDUxYjdjMTYwMmE1ODQ4MiIsImNsaWVudElEIjoiOTRlMmNlYzUtNGUxYy00YjMxLWFkOGUtNjk4ZGZkNjZhODAyIiwiY21BdWRpZW5jZUlEIjoiIiwiaXNDbGllbnRETlQiOmZhbHNlLCJ1c2VySUQiOiIiLCJsb2dMZXZlbCI6IkRFRkFVTFQiLCJ0aW1lWm9uZSI6IkV1cm9wZS9Pc2xvIiwic2VydmVyU2lkZUFkcyI6ZmFsc2UsImUyZUJlYWNvbnMiOmZhbHNlLCJmZWF0dXJlcyI6eyJtdWx0aVBvZEFkcyI6eyJjb2hvcnQiOiIiLCJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJBZFNlc3Npb25FdmVudCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJEYXNoTmciOnsiaml0UGFjayI6InJlcGFja0ppdCxkZWNyeXB0In0sInN0aXRjaGVySGxzTmciOnsiZGVtdXhlZEF1ZGlvIjoiaml0In0sInN0aXRjaGVySGxzTmdWbGwiOnsiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVySGxzTmdWb2QiOnsiZW5hYmxlZCI6dHJ1ZX19LCJmbXNQYXJhbXMiOnsiZndWY0lEMiI6Ijk0ZTJjZWM1LTRlMWMtNGIzMS1hZDhlLTY5OGRmZDY2YTgwMiIsImZ3VmNJRDJDb3BwYSI6Ijk0ZTJjZWM1LTRlMWMtNGIzMS1hZDhlLTY5OGRmZDY2YTgwMiIsImN1c3RvbVBhcmFtcyI6eyJmbXNfbGl2ZXJhbXBfaWRsIjoiIiwiZm1zX2VtYWlsaGFzaCI6IiIsImZtc19zdWJzY3JpYmVyaWQiOiIiLCJmbXNfaWZhIjoiIiwiZm1zX2lkZnYiOiIiLCJmbXNfdXNlcmlkIjoiOTRlMmNlYzUtNGUxYy00YjMxLWFkOGUtNjk4ZGZkNjZhODAyIiwiZm1zX3ZjaWQydHlwZSI6InVzZXJpZCIsImZtc19yYW1wX2lkIjoiIiwiZm1zX2hoX3JhbXBfaWQiOiIiLCJmbXNfYmlkaWR0eXBlIjoiIiwiX2Z3XzNQX1VJRCI6IiIsImZtc19ydWxlaWQiOiIxMDAyMCwxMDAyMSwxMDAyMiwxMDAyNSwxMDAwOSwxMDAxNCwxMDAxNiwxMDAxNSwxMDAyMywxMDAwMCwxMDAxMyJ9fSwic2Vzc2lvblN0YXJ0VGltZSI6MTc5ODIxMjU3Njg4MiwiaXNzIjoiYm9vdC5wbHV0by50diIsInN1YiI6InByaTp2MTpwbHV0bzpkZXZpY2VzOk5POk9UUmxNbU5sWXpVdE5HVXhZeTAwWWpNeExXRmtPR1V0TmprNFpHWmtOalpoT0RBeSIsImF1ZCI6IioucGx1dG8udHYiLCJleHAiOjE3OTgyOTg5NzcsImlhdCI6MTc5ODIxMjU3NywianRpIjoiMGIxNzJhZTYtY2M3MS00YjAyLWFjMWEtMjYzYjk4OWJhNTdlIn0.BLLTGiTa-2LAaUu6h6ZWxleAlDBoSwYPl5qqlyI5vT0&includeExtendedEvents=true",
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
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/65790cda6e4f6a0008768764/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6IjdhNDlmMGI2LTkyYmEtNDgyYi05MDIwLTJiMmMzZjg1ODcyOCIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiIzZjY2YTVmZC0wMDJjLTExZjItOTU1Mi00NjMyMTQzNzcwNjYiLCJjbGllbnRJUCI6IjE4NS4yMzYuMjAwLjE3MiIsImNpdHkiOiJMb3MgQW5nZWxlcyIsInBvc3RhbENvZGUiOiI5MDAxMSIsImNvdW50cnkiOiJVUyIsImRtYSI6ODAzLCJhY3RpdmVSZWdpb24iOiJVUyIsImRldmljZUxhdCI6MzQuMDA5OTk4MzIxNTMzMiwiZGV2aWNlTG9uIjotMTE4LjI2MDAwMjEzNjIzMDQ3LCJwcmVmZXJyZWRMYW5ndWFnZSI6ImVuIiwiZGV2aWNlVHlwZSI6IndlYiIsImRldmljZVZlcnNpb24iOiIxMjIuMC4wIiwiZGV2aWNlTWFrZSI6ImNocm9tZSIsImRldmljZU1vZGVsIjoid2ViIiwiYXBwTmFtZSI6IndlYiIsImFwcFZlcnNpb24iOiI5LjIwLjAtODkyNTgyOTAyNjQ4Mzg1MTVlMjY0ZjViMDUxYjdjMTYwMmE1ODQ4MiIsImNsaWVudElEIjoiZmI1NDQ5ZDUtYTBiNS00NDM4LWFlNTctZmE4MTM2MDYzMGYzIiwiY21BdWRpZW5jZUlEIjoiIiwiaXNDbGllbnRETlQiOmZhbHNlLCJ1c2VySUQiOiIiLCJsb2dMZXZlbCI6IkRFRkFVTFQiLCJ0aW1lWm9uZSI6IkFtZXJpY2EvTG9zX0FuZ2VsZXMiLCJzZXJ2ZXJTaWRlQWRzIjpmYWxzZSwiZTJlQmVhY29ucyI6ZmFsc2UsImZlYXR1cmVzIjp7ImFkTG9hZCI6eyJjb2hvcnQiOiIifSwibXVsdGlBdWRpbyI6eyJlbmFibGVkIjp0cnVlfSwibXVsdGlQb2RBZHMiOnsiY29ob3J0IjoiIiwiZW5hYmxlZCI6dHJ1ZX0sInNlYXJjaEFQSSI6eyJxdWVyeVZlcnNpb24iOiJoeWJyaWQifSwic3RpdGNoZXJEYXNoTmciOnsiaml0UGFjayI6InJlcGFja0ppdCxkZWNyeXB0In0sInN0aXRjaGVySGxzTmciOnsiZGVtdXhlZEF1ZGlvIjoiaml0In0sInN0aXRjaGVySGxzTmdWbGwiOnsiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVySGxzTmdWb2QiOnsiZW5hYmxlZCI6dHJ1ZX19LCJmbXNQYXJhbXMiOnsiZndWY0lEMiI6ImZiNTQ0OWQ1LWEwYjUtNDQzOC1hZTU3LWZhODEzNjA2MzBmMyIsImZ3VmNJRDJDb3BwYSI6ImZiNTQ0OWQ1LWEwYjUtNDQzOC1hZTU3LWZhODEzNjA2MzBmMyIsImN1c3RvbVBhcmFtcyI6eyJmbXNfbGl2ZXJhbXBfaWRsIjoiIiwiZm1zX2VtYWlsaGFzaCI6IiIsImZtc19zdWJzY3JpYmVyaWQiOiIiLCJmbXNfaWZhIjoiIiwiZm1zX2lkZnYiOiIiLCJmbXNfdXNlcmlkIjoiZmI1NDQ5ZDUtYTBiNS00NDM4LWFlNTctZmE4MTM2MDYzMGYzIiwiZm1zX3ZjaWQydHlwZSI6InVzZXJpZCIsImZtc19yYW1wX2lkIjoiIiwiZm1zX2hoX3JhbXBfaWQiOiIiLCJmbXNfYmlkaWR0eXBlIjoiIiwiX2Z3XzNQX1VJRCI6IiIsImZtc19ydWxlaWQiOiIxMDAwMCwxMDAwOSJ9fSwic2Vzc2lvblN0YXJ0VGltZSI6MTc5ODE4MDA0NDQxNSwiaXNzIjoiYm9vdC5wbHV0by50diIsInN1YiI6InByaTp2MTpwbHV0bzpkZXZpY2VzOlVTOlptSTFORFE1WkRVdFlUQmlOUzAwTkRNNExXRmxOVGN0Wm1FNE1UTTJNRFl6TUdZeiIsImF1ZCI6IioucGx1dG8udHYiLCJleHAiOjE3OTgyNjY0NDQsImlhdCI6MTc5ODE4MDA0NCwianRpIjoiOTA0MTYwODQtODBlMC00YTUzLThkN2YtMTVjNWMzMDUwNGMzIn0.RufnAhHI-Q2qXptWVMmnk5XDOhbEWckM8bPMw9Wdv2U&includeExtendedEvents=true",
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
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/65d87a908145cb0008265c6d/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6IjdhNDlmMGI2LTkyYmEtNDgyYi05MDIwLTJiMmMzZjg1ODcyOCIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiIyOTM1NDZkMy0wMDJkLTExZjItOTk4ZS1kZTQyODUxZmU3YmYiLCJjbGllbnRJUCI6IjE5Mi4zNi4yNy43IiwiY2l0eSI6IkNvcGVuaGFnZW4iLCJwb3N0YWxDb2RlIjoiMTA1MCIsImNvdW50cnkiOiJESyIsImRtYSI6MCwiYWN0aXZlUmVnaW9uIjoiREsiLCJkZXZpY2VMYXQiOjU1LjY4MDAwMDMwNTE3NTc4LCJkZXZpY2VMb24iOjEyLjU5MDAwMDE1MjU4Nzg5LCJwcmVmZXJyZWRMYW5ndWFnZSI6ImVuIiwiZGV2aWNlVHlwZSI6IndlYiIsImRldmljZVZlcnNpb24iOiIxMjIuMC4wIiwiZGV2aWNlTWFrZSI6ImNocm9tZSIsImRldmljZU1vZGVsIjoid2ViIiwiYXBwTmFtZSI6IndlYiIsImFwcFZlcnNpb24iOiI5LjIwLjAtODkyNTgyOTAyNjQ4Mzg1MTVlMjY0ZjViMDUxYjdjMTYwMmE1ODQ4MiIsImNsaWVudElEIjoiODE0YzQxYmMtZDMyOS00ZjI4LTk5OGMtOTYyNGM0NTYzYjQ1IiwiY21BdWRpZW5jZUlEIjoiIiwiaXNDbGllbnRETlQiOmZhbHNlLCJ1c2VySUQiOiIiLCJsb2dMZXZlbCI6IkRFRkFVTFQiLCJ0aW1lWm9uZSI6IkV1cm9wZS9Db3BlbmhhZ2VuIiwic2VydmVyU2lkZUFkcyI6ZmFsc2UsImUyZUJlYWNvbnMiOmZhbHNlLCJmZWF0dXJlcyI6eyJtdWx0aVBvZEFkcyI6eyJjb2hvcnQiOiIiLCJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJBZFNlc3Npb25FdmVudCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJEYXNoTmciOnsiaml0UGFjayI6InJlcGFja0ppdCxkZWNyeXB0In0sInN0aXRjaGVySGxzTmciOnsiZGVtdXhlZEF1ZGlvIjoiaml0In0sInN0aXRjaGVySGxzTmdWbGwiOnsiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVySGxzTmdWb2QiOnsiZW5hYmxlZCI6dHJ1ZX19LCJmbXNQYXJhbXMiOnsiZndWY0lEMiI6IjgxNGM0MWJjLWQzMjktNGYyOC05OThjLTk2MjRjNDU2M2I0NSIsImZ3VmNJRDJDb3BwYSI6IjgxNGM0MWJjLWQzMjktNGYyOC05OThjLTk2MjRjNDU2M2I0NSIsImN1c3RvbVBhcmFtcyI6eyJmbXNfbGl2ZXJhbXBfaWRsIjoiIiwiZm1zX2VtYWlsaGFzaCI6IiIsImZtc19zdWJzY3JpYmVyaWQiOiIiLCJmbXNfaWZhIjoiIiwiZm1zX2lkZnYiOiIiLCJmbXNfdXNlcmlkIjoiODE0YzQxYmMtZDMyOS00ZjI4LTk5OGMtOTYyNGM0NTYzYjQ1IiwiZm1zX3ZjaWQydHlwZSI6InVzZXJpZCIsImZtc19yYW1wX2lkIjoiIiwiZm1zX2hoX3JhbXBfaWQiOiIiLCJmbXNfYmlkaWR0eXBlIjoiIiwiX2Z3XzNQX1VJRCI6IiIsImZtc19ydWxlaWQiOiIxMDAyMywxMDAyNSwxMDAxNiwxMDAyMCwxMDAyMSwxMDAyMiwxMDAwMCwxMDAwOSwxMDAxMywxMDAxNCwxMDAxNSJ9fSwic2Vzc2lvblN0YXJ0VGltZSI6MTc5ODE4MDQzNjY3OSwiaXNzIjoiYm9vdC5wbHV0by50diIsInN1YiI6InByaTp2MTpwbHV0bzpkZXZpY2VzOkRLOk9ERTBZelF4WW1NdFpETXlPUzAwWmpJNExUazVPR010T1RZeU5HTTBOVFl6WWpRMSIsImF1ZCI6IioucGx1dG8udHYiLCJleHAiOjE3OTgyNjY4MzYsImlhdCI6MTc5ODE4MDQzNiwianRpIjoiNGNiZGJkMTQtMTM1NC00NGFkLWFlYzItYzgyYTA4ZTA5MjI0In0.n3Yn42qb-qme7_Wxe1z4tLOX9wW9sqVBcCIRNlZAl5o&includeExtendedEvents=true",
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
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/65d87fa0f7f0af0008b2358b/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6ImQxMjQwZTlkLTIzZTAtNDgyOC04OGE3LTA1YjU5NWU4ZjY2MSIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiJmZDZiZjUyMi0wMDc3LTExZjItYWMzYy05ZTcyMWRiZmQyZmIiLCJjbGllbnRJUCI6Ijc4LjI2LjM4LjEwMyIsImNpdHkiOiJWYWFnIiwicG9zdGFsQ29kZSI6IjgyODkiLCJjb3VudHJ5IjoiTk8iLCJkbWEiOjAsImFjdGl2ZVJlZ2lvbiI6Ik5PIiwiZGV2aWNlTGF0Ijo2Ny4xMjk5OTcyNTM0MTc5NywiZGV2aWNlTG9uIjoxNC4wNjAwMDA0MTk2MTY3LCJwcmVmZXJyZWRMYW5ndWFnZSI6ImVuIiwiZGV2aWNlVHlwZSI6IndlYiIsImRldmljZVZlcnNpb24iOiIxMjIuMC4wIiwiZGV2aWNlTWFrZSI6ImNocm9tZSIsImRldmljZU1vZGVsIjoid2ViIiwiYXBwTmFtZSI6IndlYiIsImFwcFZlcnNpb24iOiI5LjIwLjAtODkyNTgyOTAyNjQ4Mzg1MTVlMjY0ZjViMDUxYjdjMTYwMmE1ODQ4MiIsImNsaWVudElEIjoiNTRhODVkNWMtMjQ5OC00NzA3LWE0MjUtMWYxMjRlN2RhZDMyIiwiY21BdWRpZW5jZUlEIjoiIiwiaXNDbGllbnRETlQiOmZhbHNlLCJ1c2VySUQiOiIiLCJsb2dMZXZlbCI6IkRFRkFVTFQiLCJ0aW1lWm9uZSI6IkV1cm9wZS9Pc2xvIiwic2VydmVyU2lkZUFkcyI6ZmFsc2UsImUyZUJlYWNvbnMiOmZhbHNlLCJmZWF0dXJlcyI6eyJtdWx0aVBvZEFkcyI6eyJjb2hvcnQiOiIiLCJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJBZFNlc3Npb25FdmVudCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJEYXNoTmciOnsiaml0UGFjayI6InJlcGFja0ppdCxkZWNyeXB0In0sInN0aXRjaGVySGxzTmciOnsiZGVtdXhlZEF1ZGlvIjoiaml0In0sInN0aXRjaGVySGxzTmdWbGwiOnsiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVySGxzTmdWb2QiOnsiZW5hYmxlZCI6dHJ1ZX19LCJmbXNQYXJhbXMiOnsiZndWY0lEMiI6IjU0YTg1ZDVjLTI0OTgtNDcwNy1hNDI1LTFmMTI0ZTdkYWQzMiIsImZ3VmNJRDJDb3BwYSI6IjU0YTg1ZDVjLTI0OTgtNDcwNy1hNDI1LTFmMTI0ZTdkYWQzMiIsImN1c3RvbVBhcmFtcyI6eyJmbXNfbGl2ZXJhbXBfaWRsIjoiIiwiZm1zX2VtYWlsaGFzaCI6IiIsImZtc19zdWJzY3JpYmVyaWQiOiIiLCJmbXNfaWZhIjoiIiwiZm1zX2lkZnYiOiIiLCJmbXNfdXNlcmlkIjoiNTRhODVkNWMtMjQ5OC00NzA3LWE0MjUtMWYxMjRlN2RhZDMyIiwiZm1zX3ZjaWQydHlwZSI6InVzZXJpZCIsImZtc19yYW1wX2lkIjoiIiwiZm1zX2hoX3JhbXBfaWQiOiIiLCJmbXNfYmlkaWR0eXBlIjoiIiwiX2Z3XzNQX1VJRCI6IiIsImZtc19ydWxlaWQiOiIxMDAxMywxMDAxNSwxMDAyMCwxMDAyMSwxMDAyMiwxMDAyNSwxMDAwMCwxMDAwOSwxMDAxNCwxMDAxNiwxMDAyMyJ9fSwic2Vzc2lvblN0YXJ0VGltZSI6MTc5ODIxMjU3NTQ3MiwiaXNzIjoiYm9vdC5wbHV0by50diIsInN1YiI6InByaTp2MTpwbHV0bzpkZXZpY2VzOk5POk5UUmhPRFZrTldNdE1qUTVPQzAwTnpBM0xXRTBNalV0TVdZeE1qUmxOMlJoWkRNeSIsImF1ZCI6IioucGx1dG8udHYiLCJleHAiOjE3OTgyOTg5NzUsImlhdCI6MTc5ODIxMjU3NSwianRpIjoiZGI1NmI1MjYtNTY2MS00NGMwLTk2ZjktYjI0ZGM0ODUzZmEzIn0.6Q8aQ9WbvGlp9PeE_mlLzeebCknS9P6WgbFy0700ko4&includeExtendedEvents=true",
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
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/6759eeb1bd523200083b4f29/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6IjdhNDlmMGI2LTkyYmEtNDgyYi05MDIwLTJiMmMzZjg1ODcyOCIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiI2ZGI3MTYyNS0wMDJjLTExZjItYTA2My01Njk2YWU1MWUxZmYiLCJjbGllbnRJUCI6IjE3Ny4xOTIuMjU1LjM4IiwiY2l0eSI6IlJpbyBEZSBKYW5laXJvIiwicG9zdGFsQ29kZSI6IjIxNTQ1LTI3MCIsImNvdW50cnkiOiJCUiIsImRtYSI6MCwiYWN0aXZlUmVnaW9uIjoiQlIiLCJkZXZpY2VMYXQiOi0yMi44NDAwMDAxNTI1ODc4OSwiZGV2aWNlTG9uIjotNDMuMzQwMDAwMTUyNTg3ODksInByZWZlcnJlZExhbmd1YWdlIjoiZW4iLCJkZXZpY2VUeXBlIjoid2ViIiwiZGV2aWNlVmVyc2lvbiI6IjEyMi4wLjAiLCJkZXZpY2VNYWtlIjoiY2hyb21lIiwiZGV2aWNlTW9kZWwiOiJ3ZWIiLCJhcHBOYW1lIjoid2ViIiwiYXBwVmVyc2lvbiI6IjkuMjAuMC04OTI1ODI5MDI2NDgzODUxNWUyNjRmNWIwNTFiN2MxNjAyYTU4NDgyIiwiY2xpZW50SUQiOiI4NjYxN2EyNi01MGVjLTRmODAtODViMy1lMzExYjhiYTVlM2EiLCJjbUF1ZGllbmNlSUQiOiIiLCJpc0NsaWVudEROVCI6ZmFsc2UsInVzZXJJRCI6IiIsImxvZ0xldmVsIjoiREVGQVVMVCIsInRpbWVab25lIjoiQW1lcmljYS9TYW9fUGF1bG8iLCJzZXJ2ZXJTaWRlQWRzIjpmYWxzZSwiZTJlQmVhY29ucyI6ZmFsc2UsImZlYXR1cmVzIjp7Im11bHRpUG9kQWRzIjp7ImNvaG9ydCI6IiIsImVuYWJsZWQiOnRydWV9LCJzdGl0Y2hlckFkU2Vzc2lvbkV2ZW50Ijp7ImVuYWJsZWQiOnRydWV9LCJzdGl0Y2hlckRhc2hOZyI6eyJqaXRQYWNrIjoicmVwYWNrSml0LGRlY3J5cHQifSwic3RpdGNoZXJIbHNOZyI6eyJkZW11eGVkQXVkaW8iOiJqaXQifSwic3RpdGNoZXJIbHNOZ1ZsbCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJIbHNOZ1ZvZCI6eyJlbmFibGVkIjp0cnVlfX0sImZtc1BhcmFtcyI6eyJmd1ZjSUQyIjoiODY2MTdhMjYtNTBlYy00ZjgwLTg1YjMtZTMxMWI4YmE1ZTNhIiwiZndWY0lEMkNvcHBhIjoiODY2MTdhMjYtNTBlYy00ZjgwLTg1YjMtZTMxMWI4YmE1ZTNhIiwiY3VzdG9tUGFyYW1zIjp7ImZtc19saXZlcmFtcF9pZGwiOiIiLCJmbXNfZW1haWxoYXNoIjoiIiwiZm1zX3N1YnNjcmliZXJpZCI6IiIsImZtc19pZmEiOiIiLCJmbXNfaWRmdiI6IiIsImZtc191c2VyaWQiOiI4NjYxN2EyNi01MGVjLTRmODAtODViMy1lMzExYjhiYTVlM2EiLCJmbXNfdmNpZDJ0eXBlIjoidXNlcmlkIiwiZm1zX3JhbXBfaWQiOiIiLCJmbXNfaGhfcmFtcF9pZCI6IiIsImZtc19iaWRpZHR5cGUiOiIiLCJfZndfM1BfVUlEIjoiIiwiZm1zX3J1bGVpZCI6IjEwMDIzLDEwMDAwLDEwMDEzLDEwMDIxLDEwMDA5LDEwMDE0LDEwMDE2LDEwMDE1LDEwMDIwLDEwMDIyIn19LCJzZXNzaW9uU3RhcnRUaW1lIjoxNzk4MTgwMTIyMTE4LCJpc3MiOiJib290LnBsdXRvLnR2Iiwic3ViIjoicHJpOnYxOnBsdXRvOmRldmljZXM6QlI6T0RZMk1UZGhNall0TlRCbFl5MDBaamd3TFRnMVlqTXRaVE14TVdJNFltRTFaVE5oIiwiYXVkIjoiKi5wbHV0by50diIsImV4cCI6MTc5ODI2NjUyMiwiaWF0IjoxNzk4MTgwMTIyLCJqdGkiOiI4MDczNzhiMy1jMzc0LTRmNmItOTFmOC00NjYwMjAzYTNjN2EifQ.sAmdf3981IihOECcFvfy3T7E-tcn4YlpMyQdgFJceAs&includeExtendedEvents=true",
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
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/6850408053d981d1fdb01696/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6ImQxMjQwZTlkLTIzZTAtNDgyOC04OGE3LTA1YjU5NWU4ZjY2MSIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiI1YjEzYmFjYi0wMDc3LTExZjItYTA1OC1lMjFlYzlhNTFmNmIiLCJjbGllbnRJUCI6Ijg0LjE3LjUwLjE3MyIsImNpdHkiOiJMb25kb24iLCJwb3N0YWxDb2RlIjoiZWMybiAzYXIiLCJjb3VudHJ5IjoiR0IiLCJkbWEiOjAsImFjdGl2ZVJlZ2lvbiI6IkdCIiwiZGV2aWNlTGF0Ijo1MS41MDk5OTgzMjE1MzMyLCJkZXZpY2VMb24iOi0wLjA3OTk5OTk5ODIxMTg2MDY2LCJwcmVmZXJyZWRMYW5ndWFnZSI6ImVuIiwiZGV2aWNlVHlwZSI6IndlYiIsImRldmljZVZlcnNpb24iOiIxMjIuMC4wIiwiZGV2aWNlTWFrZSI6ImNocm9tZSIsImRldmljZU1vZGVsIjoid2ViIiwiYXBwTmFtZSI6IndlYiIsImFwcFZlcnNpb24iOiI5LjIwLjAtODkyNTgyOTAyNjQ4Mzg1MTVlMjY0ZjViMDUxYjdjMTYwMmE1ODQ4MiIsImNsaWVudElEIjoiMmE4YTc1M2YtNDE2MC00Nzk5LWI0YTYtNTU3ODI2Mjc4MzcxIiwiY21BdWRpZW5jZUlEIjoiIiwiaXNDbGllbnRETlQiOmZhbHNlLCJ1c2VySUQiOiIiLCJsb2dMZXZlbCI6IkRFRkFVTFQiLCJ0aW1lWm9uZSI6IkV1cm9wZS9Mb25kb24iLCJzZXJ2ZXJTaWRlQWRzIjpmYWxzZSwiZTJlQmVhY29ucyI6ZmFsc2UsImZlYXR1cmVzIjp7Im11bHRpUG9kQWRzIjp7ImNvaG9ydCI6IiIsImVuYWJsZWQiOnRydWV9LCJzdGl0Y2hlckFkU2Vzc2lvbkV2ZW50Ijp7ImVuYWJsZWQiOnRydWV9LCJzdGl0Y2hlckRhc2hOZyI6eyJqaXRQYWNrIjoicmVwYWNrSml0LGRlY3J5cHQifSwic3RpdGNoZXJIbHNOZyI6eyJkZW11eGVkQXVkaW8iOiJqaXQifSwic3RpdGNoZXJIbHNOZ1ZsbCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJIbHNOZ1ZvZCI6eyJlbmFibGVkIjp0cnVlfX0sInNlc3Npb25TdGFydFRpbWUiOjE3OTgyMTIzMDMxMDMsImlzcyI6ImJvb3QucGx1dG8udHYiLCJzdWIiOiJwcmk6djE6cGx1dG86ZGV2aWNlczpHQjpNbUU0WVRjMU0yWXROREUyTUMwME56azVMV0kwWVRZdE5UVTNPREkyTWpjNE16Y3giLCJhdWQiOiIqLnBsdXRvLnR2IiwiZXhwIjoxNzk4Mjk4NzAzLCJpYXQiOjE3OTgyMTIzMDMsImp0aSI6IjkwMDI0YWM1LTlmZGQtNDNjZC1hY2VkLTI4M2ZlZTEwYjFhYSJ9.oXs4VsWi0muh3hNbBBBr3_yMkyniCZHSWNZGpSd-CZ0&includeExtendedEvents=true",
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
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/686e7499e0ecf0e0cc25dbe3/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6IjdhNDlmMGI2LTkyYmEtNDgyYi05MDIwLTJiMmMzZjg1ODcyOCIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiJjN2JkN2YzZC0wMDJjLTExZjItOTQzOS02YTE2MDBhN2U3NGIiLCJjbGllbnRJUCI6IjE3Ni4zMS44NC4yNDkiLCJjaXR5IjoiUm91YmFpeCIsInBvc3RhbENvZGUiOiI1OTEwMCIsImNvdW50cnkiOiJGUiIsImRtYSI6MCwiYWN0aXZlUmVnaW9uIjoiRlIiLCJkZXZpY2VMYXQiOjUwLjY4OTk5ODYyNjcwODk4NCwiZGV2aWNlTG9uIjozLjE4MDAwMDA2Njc1NzIwMiwicHJlZmVycmVkTGFuZ3VhZ2UiOiJlbiIsImRldmljZVR5cGUiOiJ3ZWIiLCJkZXZpY2VWZXJzaW9uIjoiMTIyLjAuMCIsImRldmljZU1ha2UiOiJjaHJvbWUiLCJkZXZpY2VNb2RlbCI6IndlYiIsImFwcE5hbWUiOiJ3ZWIiLCJhcHBWZXJzaW9uIjoiOS4yMC4wLTg5MjU4MjkwMjY0ODM4NTE1ZTI2NGY1YjA1MWI3YzE2MDJhNTg0ODIiLCJjbGllbnRJRCI6IjFkZWIyZjY5LTI1M2UtNDQzMC1hMGJkLTMzM2YxZjM3NzMzNCIsImNtQXVkaWVuY2VJRCI6IiIsImlzQ2xpZW50RE5UIjpmYWxzZSwidXNlcklEIjoiIiwibG9nTGV2ZWwiOiJERUZBVUxUIiwidGltZVpvbmUiOiJFdXJvcGUvUGFyaXMiLCJzZXJ2ZXJTaWRlQWRzIjpmYWxzZSwiZTJlQmVhY29ucyI6ZmFsc2UsImZlYXR1cmVzIjp7Im11bHRpUG9kQWRzIjp7ImNvaG9ydCI6IiIsImVuYWJsZWQiOnRydWV9LCJzdGl0Y2hlckFkU2Vzc2lvbkV2ZW50Ijp7ImVuYWJsZWQiOnRydWV9LCJzdGl0Y2hlckRhc2hOZyI6eyJqaXRQYWNrIjoicmVwYWNrSml0LGRlY3J5cHQifSwic3RpdGNoZXJIbHNOZyI6eyJkZW11eGVkQXVkaW8iOiJqaXQifSwic3RpdGNoZXJIbHNOZ1ZsbCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJIbHNOZ1ZvZCI6eyJlbmFibGVkIjp0cnVlfX0sImZtc1BhcmFtcyI6eyJmd1ZjSUQyIjoiMWRlYjJmNjktMjUzZS00NDMwLWEwYmQtMzMzZjFmMzc3MzM0IiwiZndWY0lEMkNvcHBhIjoiMWRlYjJmNjktMjUzZS00NDMwLWEwYmQtMzMzZjFmMzc3MzM0IiwiY3VzdG9tUGFyYW1zIjp7ImZtc19saXZlcmFtcF9pZGwiOiIiLCJmbXNfZW1haWxoYXNoIjoiIiwiZm1zX3N1YnNjcmliZXJpZCI6IiIsImZtc19pZmEiOiIiLCJmbXNfaWRmdiI6IiIsImZtc191c2VyaWQiOiIxZGViMmY2OS0yNTNlLTQ0MzAtYTBiZC0zMzNmMWYzNzczMzQiLCJmbXNfdmNpZDJ0eXBlIjoidXNlcmlkIiwiZm1zX3JhbXBfaWQiOiIiLCJmbXNfaGhfcmFtcF9pZCI6IiIsImZtc19iaWRpZHR5cGUiOiIiLCJfZndfM1BfVUlEIjoiIiwiZm1zX3J1bGVpZCI6IjEwMDIxLDEwMDIyLDEwMDIzLDEwMDI1LDEwMDE0LDEwMDE2LDEwMDIwLDEwMDAwLDEwMDA5LDEwMDEzLDEwMDE1In19LCJzZXNzaW9uU3RhcnRUaW1lIjoxNzk4MTgwMjczMTU1LCJpc3MiOiJib290LnBsdXRvLnR2Iiwic3ViIjoicHJpOnYxOnBsdXRvOmRldmljZXM6RlI6TVdSbFlqSm1Oamt0TWpVelpTMDBORE13TFdFd1ltUXRNek16WmpGbU16YzNNek0wIiwiYXVkIjoiKi5wbHV0by50diIsImV4cCI6MTc5ODI2NjY3MywiaWF0IjoxNzk4MTgwMjczLCJqdGkiOiI4YWE5ZWU2YS1kZDFlLTRiZDQtYmY5Mi00ZTVlNWU4NjdiODYifQ.EJM6EjcMeDbFrFLrD8PwjDchk9VWCSRbow7ApwEDfwM&includeExtendedEvents=true",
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
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/68bb162bb3900870ec364cbe/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6IjdhNDlmMGI2LTkyYmEtNDgyYi05MDIwLTJiMmMzZjg1ODcyOCIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiJlODc2NjcxNi0wMDQ0LTExZjItYjMwOS00NmM0MDI3MmMzZDMiLCJjbGllbnRJUCI6IjE4NS4yMzYuMjAwLjE3MiIsImNpdHkiOiJMb3MgQW5nZWxlcyIsInBvc3RhbENvZGUiOiI5MDAxMSIsImNvdW50cnkiOiJVUyIsImRtYSI6ODAzLCJhY3RpdmVSZWdpb24iOiJVUyIsImRldmljZUxhdCI6MzQuMDA5OTk4MzIxNTMzMiwiZGV2aWNlTG9uIjotMTE4LjI2MDAwMjEzNjIzMDQ3LCJwcmVmZXJyZWRMYW5ndWFnZSI6ImVuIiwiZGV2aWNlVHlwZSI6IndlYiIsImRldmljZVZlcnNpb24iOiIxMjIuMC4wIiwiZGV2aWNlTWFrZSI6ImNocm9tZSIsImRldmljZU1vZGVsIjoid2ViIiwiYXBwTmFtZSI6IndlYiIsImFwcFZlcnNpb24iOiI5LjIwLjAtODkyNTgyOTAyNjQ4Mzg1MTVlMjY0ZjViMDUxYjdjMTYwMmE1ODQ4MiIsImNsaWVudElEIjoiODY3YWMzZDgtNDVlZC00YzVlLTkxNWUtMDlmZWI1ZjE0NzQwIiwiY21BdWRpZW5jZUlEIjoiIiwiaXNDbGllbnRETlQiOmZhbHNlLCJ1c2VySUQiOiIiLCJsb2dMZXZlbCI6IkRFRkFVTFQiLCJ0aW1lWm9uZSI6IkFtZXJpY2EvTG9zX0FuZ2VsZXMiLCJzZXJ2ZXJTaWRlQWRzIjpmYWxzZSwiZTJlQmVhY29ucyI6ZmFsc2UsImZlYXR1cmVzIjp7ImFkTG9hZCI6eyJjb2hvcnQiOiIifSwibXVsdGlBdWRpbyI6eyJlbmFibGVkIjp0cnVlfSwibXVsdGlQb2RBZHMiOnsiY29ob3J0IjoiIiwiZW5hYmxlZCI6dHJ1ZX0sInNlYXJjaEFQSSI6eyJxdWVyeVZlcnNpb24iOiJoeWJyaWQifSwic3RpdGNoZXJBZFNlc3Npb25FdmVudCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJEYXNoTmciOnsiaml0UGFjayI6InJlcGFja0ppdCxkZWNyeXB0In0sInN0aXRjaGVySGxzTmciOnsiZGVtdXhlZEF1ZGlvIjoiaml0In0sInN0aXRjaGVySGxzTmdWbGwiOnsiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVySGxzTmdWb2QiOnsiZW5hYmxlZCI6dHJ1ZX19LCJmbXNQYXJhbXMiOnsiZndWY0lEMiI6Ijg2N2FjM2Q4LTQ1ZWQtNGM1ZS05MTVlLTA5ZmViNWYxNDc0MCIsImZ3VmNJRDJDb3BwYSI6Ijg2N2FjM2Q4LTQ1ZWQtNGM1ZS05MTVlLTA5ZmViNWYxNDc0MCIsImN1c3RvbVBhcmFtcyI6eyJmbXNfbGl2ZXJhbXBfaWRsIjoiIiwiZm1zX2VtYWlsaGFzaCI6IiIsImZtc19zdWJzY3JpYmVyaWQiOiIiLCJmbXNfaWZhIjoiIiwiZm1zX2lkZnYiOiIiLCJmbXNfdXNlcmlkIjoiODY3YWMzZDgtNDVlZC00YzVlLTkxNWUtMDlmZWI1ZjE0NzQwIiwiZm1zX3ZjaWQydHlwZSI6InVzZXJpZCIsImZtc19yYW1wX2lkIjoiIiwiZm1zX2hoX3JhbXBfaWQiOiIiLCJmbXNfYmlkaWR0eXBlIjoiIiwiX2Z3XzNQX1VJRCI6IiIsImZtc19ydWxlaWQiOiIxMDAwMCwxMDAwOSJ9fSwic2Vzc2lvblN0YXJ0VGltZSI6MTc5ODE5MDYzNTk3NSwiaXNzIjoiYm9vdC5wbHV0by50diIsInN1YiI6InByaTp2MTpwbHV0bzpkZXZpY2VzOlVTOk9EWTNZV016WkRndE5EVmxaQzAwWXpWbExUa3hOV1V0TURsbVpXSTFaakUwTnpRdyIsImF1ZCI6IioucGx1dG8udHYiLCJleHAiOjE3OTgyNzcwMzYsImlhdCI6MTc5ODE5MDYzNiwianRpIjoiZTU2Zjk0NmMtNWM1NC00Nzg0LTkyNzktMWVmYTkxYzgwYjlmIn0.xgwtGzLb3ZhvcstJVo4DEuUSolAhbJXyFCV1H73kqJM&includeExtendedEvents=true",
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
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/691b023a7613e09a8b209539/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6ImQxMjQwZTlkLTIzZTAtNDgyOC04OGE3LTA1YjU5NWU4ZjY2MSIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiI4NGUzZmQyYi0wMDVlLTExZjItOWY1ZC02YTRiYTAxZWMxNmYiLCJjbGllbnRJUCI6IjE5Mi4yMDYuMTUxLjEzMSIsImNpdHkiOiJUb3JvbnRvIiwicG9zdGFsQ29kZSI6Im01diAwczgiLCJjb3VudHJ5IjoiQ0EiLCJkbWEiOjAsImFjdGl2ZVJlZ2lvbiI6IkNBIiwiZGV2aWNlTGF0Ijo0My42NTAwMDE1MjU4Nzg5MDYsImRldmljZUxvbiI6LTc5LjM3OTk5NzI1MzQxNzk3LCJwcmVmZXJyZWRMYW5ndWFnZSI6ImVuIiwiZGV2aWNlVHlwZSI6IndlYiIsImRldmljZVZlcnNpb24iOiIxMjIuMC4wIiwiZGV2aWNlTWFrZSI6ImNocm9tZSIsImRldmljZU1vZGVsIjoid2ViIiwiYXBwTmFtZSI6IndlYiIsImFwcFZlcnNpb24iOiI5LjIwLjAtODkyNTgyOTAyNjQ4Mzg1MTVlMjY0ZjViMDUxYjdjMTYwMmE1ODQ4MiIsImNsaWVudElEIjoiOTA4OTY2NjItZGVjZC00NjgwLTgwMjEtM2E4NTcwOTdiZDFkIiwiY21BdWRpZW5jZUlEIjoiIiwiaXNDbGllbnRETlQiOmZhbHNlLCJ1c2VySUQiOiIiLCJsb2dMZXZlbCI6IkRFRkFVTFQiLCJ0aW1lWm9uZSI6IkFtZXJpY2EvVG9yb250byIsInNlcnZlclNpZGVBZHMiOmZhbHNlLCJlMmVCZWFjb25zIjpmYWxzZSwiZmVhdHVyZXMiOnsibXVsdGlQb2RBZHMiOnsiY29ob3J0IjoiIiwiZW5hYmxlZCI6dHJ1ZX0sInNlYXJjaEFQSSI6eyJxdWVyeVZlcnNpb24iOiJoeWJyaWQifSwic3RpdGNoZXJBZFNlc3Npb25FdmVudCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJEYXNoTmciOnsiaml0UGFjayI6InJlcGFja0ppdCxkZWNyeXB0In0sInN0aXRjaGVySGxzTmciOnsiZGVtdXhlZEF1ZGlvIjoiaml0In0sInN0aXRjaGVySGxzTmdWbGwiOnsiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVySGxzTmdWb2QiOnsiZW5hYmxlZCI6dHJ1ZX19LCJmbXNQYXJhbXMiOnsiZndWY0lEMiI6IjkwODk2NjYyLWRlY2QtNDY4MC04MDIxLTNhODU3MDk3YmQxZCIsImZ3VmNJRDJDb3BwYSI6IjkwODk2NjYyLWRlY2QtNDY4MC04MDIxLTNhODU3MDk3YmQxZCIsImN1c3RvbVBhcmFtcyI6eyJmbXNfbGl2ZXJhbXBfaWRsIjoiIiwiZm1zX2VtYWlsaGFzaCI6IiIsImZtc19zdWJzY3JpYmVyaWQiOiIiLCJmbXNfaWZhIjoiIiwiZm1zX2lkZnYiOiIiLCJmbXNfdXNlcmlkIjoiOTA4OTY2NjItZGVjZC00NjgwLTgwMjEtM2E4NTcwOTdiZDFkIiwiZm1zX3ZjaWQydHlwZSI6InVzZXJpZCIsImZtc19yYW1wX2lkIjoiIiwiZm1zX2hoX3JhbXBfaWQiOiIiLCJmbXNfYmlkaWR0eXBlIjoiMTA0NSwxMDM1LDEwMTUiLCJfZndfM1BfVUlEIjoiSURMOkFub08ycjluenNieFpOWDh3QjBJZjRYVVBMVktfbzZXakR4N0N6QW1JZ1hPWjVUMjVFZERWRFEyMXJ5Xzdpck5WSDFYcnBQM1hFd2dtVm91MV9YVnJZa3pwWWZfN2xBMExLcTBIbzJ1QWxjY01Ha3hOU2I1cWF1dXNvLUhIbUdhenVoSS1GTjdfaTdaU25zbFVMMHZ0OElQeGJZMUpkSUlLRWVYTWM2V1ZMb1kyYWZzZmQzYWVaQmFNTHg1OTdYZzQ5ZWVBMUZKTmF3NzhGbVY0NnM0Q0t0QXJnSE5UUVotWnlDamhpM0RDY0xpTERKSTQxWlcwRUV4NS1NRGI4OXN6UFNCSTJadDJvYm5mMnlndEJuSThZUzRudkFwTHBLdEpNMXBmbHNqdENKQlpWaVVPTXFEalNMUG01UEl1RUgxNl9LR0VTQ0xYQUF0RlRrV2ZiUERhTkpIVFRwSVNGblRqbFVyMnJBU3pBLGNvbm5lY3RpZDpUV1pTVXphZlN3clYweVFMV2xRbnhxcHN1MlRsN0toV2JWQXdGSTlBVGpyclNzdWxmY2VERXZ6cC1jbjVzcXZKazU5d0gwanJYSHJfVExBbUw5WlNXdyxVSUQyOkE0QUFBRk0ycE95OGdaWFN0azRkZW5oSFI3U1plOUpVc3JwZGpLd29WVGo2ZVd0QkNTVUNBS1hTX25pdEliZkZ0djl6LVcyZExhMkNIRFpSQWFTdmNocXlHWHBsc0lnSGJmYmZXNWRkcXdYTVZCQWV4NERKSkU4ZFNsbGxHZmpTQk1vYzdKQXlJNHBrSGdRM09tWTRNSGhaR3hoR0E3QW83UGlVazhaNmdZQzQ1a2RIMGxRMW9XSUlMSVVURVd5bDMycXdqZjNvVHYyaTR5M2ZHTDh6aEJ0Wjd3IiwiZm1zX3J1bGVpZCI6IjEwMDAwLDEwMDA5In19LCJzZXNzaW9uU3RhcnRUaW1lIjoxNzk4MjAxNjM1ODM2LCJpc3MiOiJib290LnBsdXRvLnR2Iiwic3ViIjoicHJpOnYxOnBsdXRvOmRldmljZXM6Q0E6T1RBNE9UWTJOakl0WkdWalpDMDBOamd3TFRnd01qRXRNMkU0TlRjd09UZGlaREZrIiwiYXVkIjoiKi5wbHV0by50diIsImV4cCI6MTc5ODI4ODAzNSwiaWF0IjoxNzk4MjAxNjM1LCJqdGkiOiIzMTdhNmRlMC1mMGZjLTQwYjEtOTlhMS1lZTljZGYzZWQzNGEifQ.esPpRSnO7CWr2GsQnY4ioAgfd6bbXebGS-Jo2zf4iOA&includeExtendedEvents=true",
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
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/69a164f76c0414a7ec68de54/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6IjdhNDlmMGI2LTkyYmEtNDgyYi05MDIwLTJiMmMzZjg1ODcyOCIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiI5YjE5MmM1NC0wMDQ1LTExZjItOGNjMC0zYTQ5NTlmODFmZjgiLCJjbGllbnRJUCI6IjE4NS42LjguMiIsImNpdHkiOiJTdG9ja2hvbG0iLCJwb3N0YWxDb2RlIjoiMTExIDQ0IiwiY291bnRyeSI6IlNFIiwiZG1hIjowLCJhY3RpdmVSZWdpb24iOiJTRSIsImRldmljZUxhdCI6NTkuMzMwMDAxODMxMDU0NjksImRldmljZUxvbiI6MTguMDY5OTk5Njk0ODI0MjIsInByZWZlcnJlZExhbmd1YWdlIjoiZW4iLCJkZXZpY2VUeXBlIjoid2ViIiwiZGV2aWNlVmVyc2lvbiI6IjEyMi4wLjAiLCJkZXZpY2VNYWtlIjoiY2hyb21lIiwiZGV2aWNlTW9kZWwiOiJ3ZWIiLCJhcHBOYW1lIjoid2ViIiwiYXBwVmVyc2lvbiI6IjkuMjAuMC04OTI1ODI5MDI2NDgzODUxNWUyNjRmNWIwNTFiN2MxNjAyYTU4NDgyIiwiY2xpZW50SUQiOiI0ZTM3NzQ3ZS0zZjkyLTQ0NDAtYjVkYy1iODQxMGFkYTExZDciLCJjbUF1ZGllbmNlSUQiOiIiLCJpc0NsaWVudEROVCI6ZmFsc2UsInVzZXJJRCI6IiIsImxvZ0xldmVsIjoiREVGQVVMVCIsInRpbWVab25lIjoiRXVyb3BlL1N0b2NraG9sbSIsInNlcnZlclNpZGVBZHMiOmZhbHNlLCJlMmVCZWFjb25zIjpmYWxzZSwiZmVhdHVyZXMiOnsibXVsdGlQb2RBZHMiOnsiY29ob3J0IjoiIiwiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVyQWRTZXNzaW9uRXZlbnQiOnsiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVyRGFzaE5nIjp7ImppdFBhY2siOiJyZXBhY2tKaXQsZGVjcnlwdCJ9LCJzdGl0Y2hlckhsc05nIjp7ImRlbXV4ZWRBdWRpbyI6ImppdCJ9LCJzdGl0Y2hlckhsc05nVmxsIjp7ImVuYWJsZWQiOnRydWV9LCJzdGl0Y2hlckhsc05nVm9kIjp7ImVuYWJsZWQiOnRydWV9fSwiZm1zUGFyYW1zIjp7ImZ3VmNJRDIiOiI0ZTM3NzQ3ZS0zZjkyLTQ0NDAtYjVkYy1iODQxMGFkYTExZDciLCJmd1ZjSUQyQ29wcGEiOiI0ZTM3NzQ3ZS0zZjkyLTQ0NDAtYjVkYy1iODQxMGFkYTExZDciLCJjdXN0b21QYXJhbXMiOnsiZm1zX2xpdmVyYW1wX2lkbCI6IiIsImZtc19lbWFpbGhhc2giOiIiLCJmbXNfc3Vic2NyaWJlcmlkIjoiIiwiZm1zX2lmYSI6IiIsImZtc19pZGZ2IjoiIiwiZm1zX3VzZXJpZCI6IjRlMzc3NDdlLTNmOTItNDQ0MC1iNWRjLWI4NDEwYWRhMTFkNyIsImZtc192Y2lkMnR5cGUiOiJ1c2VyaWQiLCJmbXNfcmFtcF9pZCI6IiIsImZtc19oaF9yYW1wX2lkIjoiIiwiZm1zX2JpZGlkdHlwZSI6IiIsIl9md18zUF9VSUQiOiIiLCJmbXNfcnVsZWlkIjoiMTAwMDAsMTAwMDksMTAwMTMsMTAwMTYsMTAwMjAsMTAwMjMsMTAwMjUsMTAwMTQsMTAwMTUsMTAwMjEsMTAwMjIifX0sInNlc3Npb25TdGFydFRpbWUiOjE3OTgxOTA5MzU2NzYsImlzcyI6ImJvb3QucGx1dG8udHYiLCJzdWIiOiJwcmk6djE6cGx1dG86ZGV2aWNlczpTRTpOR1V6TnpjME4yVXRNMlk1TWkwME5EUXdMV0kxWkdNdFlqZzBNVEJoWkdFeE1XUTMiLCJhdWQiOiIqLnBsdXRvLnR2IiwiZXhwIjoxNzk4Mjc3MzM1LCJpYXQiOjE3OTgxOTA5MzUsImp0aSI6ImZmNDJiNGZmLTNkZTktNDU4ZC1hNWVmLTZhYTIxNzgwMWVkNiJ9.pzOt-3hZxhgcHzzlKdyGZo8ilVj8utiTU5hwJbQmjCM&includeExtendedEvents=true",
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
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/69dd5d7bfcb9bf5e3063cb16/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6ImQxMjQwZTlkLTIzZTAtNDgyOC04OGE3LTA1YjU5NWU4ZjY2MSIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiI1Y2QzNWViNi0wMDc3LTExZjItYmE0Yi02ZTBmOTZjNzRkZTYiLCJjbGllbnRJUCI6IjE5Mi4yMDYuMTUxLjEzMSIsImNpdHkiOiJUb3JvbnRvIiwicG9zdGFsQ29kZSI6Im01diAwczgiLCJjb3VudHJ5IjoiQ0EiLCJkbWEiOjAsImFjdGl2ZVJlZ2lvbiI6IkNBIiwiZGV2aWNlTGF0Ijo0My42NTAwMDE1MjU4Nzg5MDYsImRldmljZUxvbiI6LTc5LjM3OTk5NzI1MzQxNzk3LCJwcmVmZXJyZWRMYW5ndWFnZSI6ImVuIiwiZGV2aWNlVHlwZSI6IndlYiIsImRldmljZVZlcnNpb24iOiIxMjIuMC4wIiwiZGV2aWNlTWFrZSI6ImNocm9tZSIsImRldmljZU1vZGVsIjoid2ViIiwiYXBwTmFtZSI6IndlYiIsImFwcFZlcnNpb24iOiI5LjIwLjAtODkyNTgyOTAyNjQ4Mzg1MTVlMjY0ZjViMDUxYjdjMTYwMmE1ODQ4MiIsImNsaWVudElEIjoiZDA2NWYyNTQtNTBiMy00NzdiLTk1MjktYTBlZWYyMmNkNjc0IiwiY21BdWRpZW5jZUlEIjoiIiwiaXNDbGllbnRETlQiOmZhbHNlLCJ1c2VySUQiOiIiLCJsb2dMZXZlbCI6IkRFRkFVTFQiLCJ0aW1lWm9uZSI6IkFtZXJpY2EvVG9yb250byIsInNlcnZlclNpZGVBZHMiOmZhbHNlLCJlMmVCZWFjb25zIjpmYWxzZSwiZmVhdHVyZXMiOnsibXVsdGlQb2RBZHMiOnsiY29ob3J0IjoiIiwiZW5hYmxlZCI6dHJ1ZX0sInNlYXJjaEFQSSI6eyJxdWVyeVZlcnNpb24iOiJoeWJyaWQifSwic3RpdGNoZXJBZFNlc3Npb25FdmVudCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJEYXNoTmciOnsiaml0UGFjayI6InJlcGFja0ppdCxkZWNyeXB0In0sInN0aXRjaGVySGxzTmciOnsiZGVtdXhlZEF1ZGlvIjoiaml0In0sInN0aXRjaGVySGxzTmdWbGwiOnsiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVySGxzTmdWb2QiOnsiZW5hYmxlZCI6dHJ1ZX19LCJmbXNQYXJhbXMiOnsiZndWY0lEMiI6ImQwNjVmMjU0LTUwYjMtNDc3Yi05NTI5LWEwZWVmMjJjZDY3NCIsImZ3VmNJRDJDb3BwYSI6ImQwNjVmMjU0LTUwYjMtNDc3Yi05NTI5LWEwZWVmMjJjZDY3NCIsImN1c3RvbVBhcmFtcyI6eyJmbXNfbGl2ZXJhbXBfaWRsIjoiIiwiZm1zX2VtYWlsaGFzaCI6IiIsImZtc19zdWJzY3JpYmVyaWQiOiIiLCJmbXNfaWZhIjoiIiwiZm1zX2lkZnYiOiIiLCJmbXNfdXNlcmlkIjoiZDA2NWYyNTQtNTBiMy00NzdiLTk1MjktYTBlZWYyMmNkNjc0IiwiZm1zX3ZjaWQydHlwZSI6InVzZXJpZCIsImZtc19yYW1wX2lkIjoiIiwiZm1zX2hoX3JhbXBfaWQiOiIiLCJmbXNfYmlkaWR0eXBlIjoiMTA0NSwxMDM1LDEwMTUiLCJfZndfM1BfVUlEIjoiSURMOkFub08ycjluenNieFpOWDh3QjBJZjRYVVBMVktfbzZXakR4N0N6QW1JZ1hPWjVUMjVFZERWRFEyMXJ5Xzdpck5WSDFYcnBQM1hFd2dtVm91MV9YVnJZa3pwWWZfN2xBMExLcTBIbzJ1QWxjY01Ha3hOU2I1cWF1dXNvLUhIbUdhenVoSS1GTjdfaTdaU25zbFVMMHZ0OElQeGJZMUpkSUlLRWVYTWM2V1ZMb1kyYWZzZmQzYWVaQmFNTHg1OTdYZzQ5ZWVBMUZKTmF3NzhGbVY0NnM0Q0t0QXJnSE5UUVotWnlDamhpM0RDY0xpTERKSTQxWlcwRUV4NS1NRGI4OXN6UFNCSTJadDJvYm5mMnlndEJuSThZUzRudkFwTHBLdEpNMXBmbHNqdENKQlpWaVVPTXFEalNMUG01UEl1RUgxNl9LR0VTQ0xYQUF0RlRrV2ZiUERhTkpIVFRwSVNGblRqbFVyMnJBU3pBLGNvbm5lY3RpZDpUV1pTVXphZlN3clYweVFMV2xRbnhxcHN1MlRsN0toV2JWQXdGSTlBVGpyclNzdWxmY2VERXZ6cC1jbjVzcXZKazU5d0gwanJYSHJfVExBbUw5WlNXdyxVSUQyOkE0QUFBRk0ycE95OGdaWFN0azRkZW5oSFI3U1plOUpVc3JwZGpLd29WVGo2ZVd0QkNTVUNBS1hTX25pdEliZkZ0djl6LVcyZExhMkNIRFpSQWFTdmNocXlHWHBsc0lnSGJmYmZXNWRkcXdYTVZCQWV4NERKSkU4ZFNsbGxHZmpTQk1vYzdKQXlJNHBrSGdRM09tWTRNSGhaR3hoR0E3QW83UGlVazhaNmdZQzQ1a2RIMGxRMW9XSUlMSVVURVd5bDMycXdqZjNvVHYyaTR5M2ZHTDh6aEJ0Wjd3IiwiZm1zX3J1bGVpZCI6IjEwMDAwLDEwMDA5In19LCJzZXNzaW9uU3RhcnRUaW1lIjoxNzk4MjEyMzA2MDM3LCJpc3MiOiJib290LnBsdXRvLnR2Iiwic3ViIjoicHJpOnYxOnBsdXRvOmRldmljZXM6Q0E6WkRBMk5XWXlOVFF0TlRCaU15MDBOemRpTFRrMU1qa3RZVEJsWldZeU1tTmtOamMwIiwiYXVkIjoiKi5wbHV0by50diIsImV4cCI6MTc5ODI5ODcwNiwiaWF0IjoxNzk4MjEyMzA2LCJqdGkiOiI2MmEzYjU4Mi1mZTM1LTRmZTQtOTc0Zi04Njk1ZDU0YmIyMGIifQ.1SoHWyCsD_mEK9hcESX86mNAu49T_L1mb-YEgNfIsDc&includeExtendedEvents=true",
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
    "score": 32.27,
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
    "score": 32.26,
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
        "url": "https://dai.google.com/linear/hls/pa/event/f4TrySe8SoiGF8Lu3EIq1g/stream/3994ec07-d979-45de-b2a7-079ddb6e6ca4:DLS/master.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://raw.githubusercontent.com/iptv-org/iptv/master/streams/bd.m3u",
    "verified_count": 2,
    "score": 62.0,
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
    "score": 94.23,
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
    "score": 24.34,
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
    "score": 33.32,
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
    "score": 24.32,
    "verified_streams": [
      {
        "url": "https://server.zillarbarta.com/zbcatun/video.m3u8",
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
    "score": 31.41,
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
