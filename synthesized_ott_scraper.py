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
    "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/423780/117144161/7ccd289a8a91cc0bd69ea697db6a60e3/hls-v2/1200-00390.ts",
    "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/423780/117144161/7ccd289a8a91cc0bd69ea697db6a60e3/hls-v2/1200-00391.ts",
    "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/423780/117144161/7ccd289a8a91cc0bd69ea697db6a60e3/hls-v2/1200-00392.ts",
    "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/423780/117144161/7ccd289a8a91cc0bd69ea697db6a60e3/hls-v2/1200-00396.ts",
    "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/423780/117144161/7ccd289a8a91cc0bd69ea697db6a60e3/hls-v2/512-00389.ts",
    "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/423780/117144161/7ccd289a8a91cc0bd69ea697db6a60e3/hls-v2/512-00390.ts",
    "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/423780/117144161/7ccd289a8a91cc0bd69ea697db6a60e3/hls-v2/512-00391.ts",
    "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/423780/117144161/7ccd289a8a91cc0bd69ea697db6a60e3/hls-v2/512-00393.ts",
    "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/423780/117144161/7ccd289a8a91cc0bd69ea697db6a60e3/hls-v2/512-00396.ts",
    "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/1200-00183.ts",
    "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/1200-00185.ts",
    "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/1200-00186.ts",
    "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/1200-00187.ts",
    "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/1200-00188.ts",
    "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/1200-00189.ts",
    "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/1200-00190.ts",
    "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/1200-00191.ts",
    "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/1200-00192.ts",
    "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/512-00184.ts",
    "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/512-00186.ts",
    "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/512-00187.ts",
    "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/512-00188.ts",
    "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/512-00190.ts",
    "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/512-00191.ts",
    "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/512-00192.ts",
    "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/512-00193.ts",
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
    "score": 27.73,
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
    "score": 33.18,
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
    "score": 10.0,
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
    "score": 12.53,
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
    "score": 20.12,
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
    "score": 33.21,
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
    "score": 27.73,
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
    "score": 17.0,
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
    "score": 27.73,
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
    "score": 27.73,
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
    "score": 33.29,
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
    "score": 27.73,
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
    "score": 33.26,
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
    "score": 27.73,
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
    "score": 27.73,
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
    "score": 27.73,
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
    "score": 27.73,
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
    "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/423780/117144161/7ccd289a8a91cc0bd69ea697db6a60e3/hls-v2/1200-00390.ts",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/423780/117144161/7ccd289a8a91cc0bd69ea697db6a60e3/hls-v2/1200-00390.ts",
        "kind": "ts",
        "reason": "verified_mpeg_ts"
      }
    ]
  },
  {
    "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/423780/117144161/7ccd289a8a91cc0bd69ea697db6a60e3/hls-v2/1200-00391.ts",
    "verified_count": 1,
    "score": 31.17,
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
    "score": 31.17,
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
    "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/423780/117144161/7ccd289a8a91cc0bd69ea697db6a60e3/hls-v2/512-00389.ts",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/423780/117144161/7ccd289a8a91cc0bd69ea697db6a60e3/hls-v2/512-00389.ts",
        "kind": "ts",
        "reason": "verified_mpeg_ts"
      }
    ]
  },
  {
    "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/423780/117144161/7ccd289a8a91cc0bd69ea697db6a60e3/hls-v2/512-00390.ts",
    "verified_count": 1,
    "score": 31.17,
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
    "score": 31.82,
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
    "score": 31.17,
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
    "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/1200-00187.ts",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/1200-00187.ts",
        "kind": "ts",
        "reason": "verified_mpeg_ts"
      }
    ]
  },
  {
    "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/1200-00188.ts",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/1200-00188.ts",
        "kind": "ts",
        "reason": "verified_mpeg_ts"
      }
    ]
  },
  {
    "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/1200-00189.ts",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/1200-00189.ts",
        "kind": "ts",
        "reason": "verified_mpeg_ts"
      }
    ]
  },
  {
    "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/1200-00190.ts",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/1200-00190.ts",
        "kind": "ts",
        "reason": "verified_mpeg_ts"
      }
    ]
  },
  {
    "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/1200-00191.ts",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/1200-00191.ts",
        "kind": "ts",
        "reason": "verified_mpeg_ts"
      }
    ]
  },
  {
    "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/1200-00192.ts",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/1200-00192.ts",
        "kind": "ts",
        "reason": "verified_mpeg_ts"
      }
    ]
  },
  {
    "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/512-00184.ts",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/512-00184.ts",
        "kind": "ts",
        "reason": "verified_mpeg_ts"
      }
    ]
  },
  {
    "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/512-00186.ts",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/512-00186.ts",
        "kind": "ts",
        "reason": "verified_mpeg_ts"
      }
    ]
  },
  {
    "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/512-00187.ts",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/512-00187.ts",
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
    "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/512-00191.ts",
    "verified_count": 1,
    "score": 31.17,
    "verified_streams": [
      {
        "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/512-00191.ts",
        "kind": "ts",
        "reason": "verified_mpeg_ts"
      }
    ]
  },
  {
    "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/512-00192.ts",
    "verified_count": 1,
    "score": 31.17,
    "verified_streams": [
      {
        "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/512-00192.ts",
        "kind": "ts",
        "reason": "verified_mpeg_ts"
      }
    ]
  },
  {
    "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/512-00193.ts",
    "verified_count": 1,
    "score": 33.32,
    "verified_streams": [
      {
        "url": "https://autentic-autentichistory-1-eu.rlaxxtv.wurl.tv/345/424209/120190474/099450e8d5618dac6bdb07870056b0c0/hls-v2/512-00193.ts",
        "kind": "ts",
        "reason": "verified_mpeg_ts"
      }
    ]
  },
  {
    "url": "https://banglajagotv.livebox.co.in/banglajagohls/24x7.m3u8",
    "verified_count": 1,
    "score": 21.9,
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
    "score": 30.25,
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
    "score": 32.81,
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
    "score": 33.31,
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
    "score": 33.29,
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
    "score": 17.0,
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
    "score": 17.0,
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
    "score": 21.9,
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
    "score": 29.41,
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
    "score": 29.41,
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
    "score": 17.0,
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
    "score": 94.23,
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
    "score": 83.19,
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
    "score": 80.79,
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
    "score": 83.19,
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
    "score": 51.0,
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
    "score": 83.19,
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
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/5dbfedccc563080009b60f4a/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6IjdhNDlmMGI2LTkyYmEtNDgyYi05MDIwLTJiMmMzZjg1ODcyOCIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiIwYjJkZTQ4Yy1mZmZhLTExZjEtODA1ZC04NjFjYzYyYjM0MmUiLCJjbGllbnRJUCI6Ijg0LjE3LjUwLjE3MyIsImNpdHkiOiJMb25kb24iLCJwb3N0YWxDb2RlIjoiZWMybiAzYXIiLCJjb3VudHJ5IjoiR0IiLCJkbWEiOjAsImFjdGl2ZVJlZ2lvbiI6IkdCIiwiZGV2aWNlTGF0Ijo1MS41MDk5OTgzMjE1MzMyLCJkZXZpY2VMb24iOi0wLjA3OTk5OTk5ODIxMTg2MDY2LCJwcmVmZXJyZWRMYW5ndWFnZSI6ImVuIiwiZGV2aWNlVHlwZSI6IndlYiIsImRldmljZVZlcnNpb24iOiIxMjIuMC4wIiwiZGV2aWNlTWFrZSI6ImNocm9tZSIsImRldmljZU1vZGVsIjoid2ViIiwiYXBwTmFtZSI6IndlYiIsImFwcFZlcnNpb24iOiI5LjIwLjAtODkyNTgyOTAyNjQ4Mzg1MTVlMjY0ZjViMDUxYjdjMTYwMmE1ODQ4MiIsImNsaWVudElEIjoiOWIwZmI3NTctZTlkZS00NzRlLTgyOGYtMjUwZjY5MDA3Y2MyIiwiY21BdWRpZW5jZUlEIjoiIiwiaXNDbGllbnRETlQiOmZhbHNlLCJ1c2VySUQiOiIiLCJsb2dMZXZlbCI6IkRFRkFVTFQiLCJ0aW1lWm9uZSI6IkV1cm9wZS9Mb25kb24iLCJzZXJ2ZXJTaWRlQWRzIjpmYWxzZSwiZTJlQmVhY29ucyI6ZmFsc2UsImZlYXR1cmVzIjp7Im11bHRpUG9kQWRzIjp7ImNvaG9ydCI6IiIsImVuYWJsZWQiOnRydWV9LCJzdGl0Y2hlckFkU2Vzc2lvbkV2ZW50Ijp7ImVuYWJsZWQiOnRydWV9LCJzdGl0Y2hlckRhc2hOZyI6eyJqaXRQYWNrIjoicmVwYWNrSml0LGRlY3J5cHQifSwic3RpdGNoZXJIbHNOZyI6eyJkZW11eGVkQXVkaW8iOiJqaXQifSwic3RpdGNoZXJIbHNOZ1ZsbCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJIbHNOZ1ZvZCI6eyJlbmFibGVkIjp0cnVlfX0sImZtc1BhcmFtcyI6eyJmd1ZjSUQyIjoiOWIwZmI3NTctZTlkZS00NzRlLTgyOGYtMjUwZjY5MDA3Y2MyIiwiZndWY0lEMkNvcHBhIjoiOWIwZmI3NTctZTlkZS00NzRlLTgyOGYtMjUwZjY5MDA3Y2MyIiwiY3VzdG9tUGFyYW1zIjp7ImZtc19saXZlcmFtcF9pZGwiOiIiLCJmbXNfZW1haWxoYXNoIjoiIiwiZm1zX3N1YnNjcmliZXJpZCI6IiIsImZtc19pZmEiOiIiLCJmbXNfaWRmdiI6IiIsImZtc191c2VyaWQiOiI5YjBmYjc1Ny1lOWRlLTQ3NGUtODI4Zi0yNTBmNjkwMDdjYzIiLCJmbXNfdmNpZDJ0eXBlIjoidXNlcmlkIiwiZm1zX3JhbXBfaWQiOiIiLCJmbXNfaGhfcmFtcF9pZCI6IiIsImZtc19iaWRpZHR5cGUiOiIiLCJfZndfM1BfVUlEIjoiIiwiZm1zX3J1bGVpZCI6IjEwMDE0LDEwMDE2LDEwMDIxLDEwMDEzLDEwMDE1LDEwMDIwLDEwMDIyLDEwMDIzLDEwMDI1LDEwMDAwLDEwMDA5In19LCJzZXNzaW9uU3RhcnRUaW1lIjoxNzk4MTU4NDgxOTY1LCJpc3MiOiJib290LnBsdXRvLnR2Iiwic3ViIjoicHJpOnYxOnBsdXRvOmRldmljZXM6R0I6T1dJd1ptSTNOVGN0WlRsa1pTMDBOelJsTFRneU9HWXRNalV3WmpZNU1EQTNZMk15IiwiYXVkIjoiKi5wbHV0by50diIsImV4cCI6MTc5ODI0NDg4MiwiaWF0IjoxNzk4MTU4NDgyLCJqdGkiOiI2OTUyYjI0MC1mOWVmLTQxNDAtOTliNS0xN2JhM2YzMDk3MGEifQ.9z8nJRN6ln545eRfBcwV7JeSspfujHJ7XXaQz8vY4ag&includeExtendedEvents=true",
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
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/60dafb9a0df1ba000758d37b/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6IjdhNDlmMGI2LTkyYmEtNDgyYi05MDIwLTJiMmMzZjg1ODcyOCIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiJjZmYxZTZmZi0wMDEyLTExZjItOGJjZS05MjcxNDM4ZDgxMDEiLCJjbGllbnRJUCI6Ijg4LjI2LjI0MS4yNDgiLCJjaXR5IjoiRWl2aXNzYSIsInBvc3RhbENvZGUiOiIwNzgwMCIsImNvdW50cnkiOiJFUyIsImRtYSI6MCwiYWN0aXZlUmVnaW9uIjoiRVMiLCJkZXZpY2VMYXQiOjM4LjkwOTk5OTg0NzQxMjExLCJkZXZpY2VMb24iOjEuNDE5OTk5OTU3MDg0NjU1OCwicHJlZmVycmVkTGFuZ3VhZ2UiOiJlbiIsImRldmljZVR5cGUiOiJ3ZWIiLCJkZXZpY2VWZXJzaW9uIjoiMTIyLjAuMCIsImRldmljZU1ha2UiOiJjaHJvbWUiLCJkZXZpY2VNb2RlbCI6IndlYiIsImFwcE5hbWUiOiJ3ZWIiLCJhcHBWZXJzaW9uIjoiOS4yMC4wLTg5MjU4MjkwMjY0ODM4NTE1ZTI2NGY1YjA1MWI3YzE2MDJhNTg0ODIiLCJjbGllbnRJRCI6ImY5YWJhMmFkLTI5YmUtNDhjZC05OWU0LTNmNjgzZWMzMTg3OSIsImNtQXVkaWVuY2VJRCI6IiIsImlzQ2xpZW50RE5UIjpmYWxzZSwidXNlcklEIjoiIiwibG9nTGV2ZWwiOiJERUZBVUxUIiwidGltZVpvbmUiOiJFdXJvcGUvTWFkcmlkIiwic2VydmVyU2lkZUFkcyI6ZmFsc2UsImUyZUJlYWNvbnMiOmZhbHNlLCJmZWF0dXJlcyI6eyJtdWx0aVBvZEFkcyI6eyJjb2hvcnQiOiIiLCJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJBZFNlc3Npb25FdmVudCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJEYXNoTmciOnsiaml0UGFjayI6InJlcGFja0ppdCxkZWNyeXB0In0sInN0aXRjaGVySGxzTmciOnsiZGVtdXhlZEF1ZGlvIjoiaml0In0sInN0aXRjaGVySGxzTmdWbGwiOnsiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVySGxzTmdWb2QiOnsiZW5hYmxlZCI6dHJ1ZX19LCJmbXNQYXJhbXMiOnsiZndWY0lEMiI6ImY5YWJhMmFkLTI5YmUtNDhjZC05OWU0LTNmNjgzZWMzMTg3OSIsImZ3VmNJRDJDb3BwYSI6ImY5YWJhMmFkLTI5YmUtNDhjZC05OWU0LTNmNjgzZWMzMTg3OSIsImN1c3RvbVBhcmFtcyI6eyJmbXNfbGl2ZXJhbXBfaWRsIjoiIiwiZm1zX2VtYWlsaGFzaCI6IiIsImZtc19zdWJzY3JpYmVyaWQiOiIiLCJmbXNfaWZhIjoiIiwiZm1zX2lkZnYiOiIiLCJmbXNfdXNlcmlkIjoiZjlhYmEyYWQtMjliZS00OGNkLTk5ZTQtM2Y2ODNlYzMxODc5IiwiZm1zX3ZjaWQydHlwZSI6InVzZXJpZCIsImZtc19yYW1wX2lkIjoiIiwiZm1zX2hoX3JhbXBfaWQiOiIiLCJmbXNfYmlkaWR0eXBlIjoiIiwiX2Z3XzNQX1VJRCI6IiIsImZtc19ydWxlaWQiOiIxMDAwOSwxMDAxNiwxMDAxNSwxMDAyMSwxMDAyMiwxMDAyNSwxMDAwMCwxMDAxMywxMDAxNCwxMDAyMCwxMDAyMyJ9fSwic2Vzc2lvblN0YXJ0VGltZSI6MTc5ODE2OTEyMDAwNSwiaXNzIjoiYm9vdC5wbHV0by50diIsInN1YiI6InByaTp2MTpwbHV0bzpkZXZpY2VzOkVTOlpqbGhZbUV5WVdRdE1qbGlaUzAwT0dOa0xUazVaVFF0TTJZMk9ETmxZek14T0RjNSIsImF1ZCI6IioucGx1dG8udHYiLCJleHAiOjE3OTgyNTU1MjAsImlhdCI6MTc5ODE2OTEyMCwianRpIjoiM2YzMzA2YjgtYThlMy00NTI5LWE1ODAtNTBlOTBkN2QxN2VjIn0.Fn5wpPC-YN4ZKqyqLD4-5Ga4TZ5caGvx_pm7AumvDBs&includeExtendedEvents=true",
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
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/642abea1283aa4000805bb5b/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6IjdhNDlmMGI2LTkyYmEtNDgyYi05MDIwLTJiMmMzZjg1ODcyOCIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiI5Yzc0MGY5NS1mZmM3LTExZjEtOGZjNy1hZTNmYjU0ZGM0ODkiLCJjbGllbnRJUCI6IjIxNy45NC4xODQuNjYiLCJjaXR5IjoiRHJhZ2UiLCJwb3N0YWxDb2RlIjoiMjE0MjMiLCJjb3VudHJ5IjoiREUiLCJkbWEiOjAsImFjdGl2ZVJlZ2lvbiI6IkRFIiwiZGV2aWNlTGF0Ijo1My4zNjAwMDA2MTAzNTE1NiwiZGV2aWNlTG9uIjoxMC4yMjAwMDAyNjcwMjg4MDksInByZWZlcnJlZExhbmd1YWdlIjoiZW4iLCJkZXZpY2VUeXBlIjoid2ViIiwiZGV2aWNlVmVyc2lvbiI6IjEyMi4wLjAiLCJkZXZpY2VNYWtlIjoiY2hyb21lIiwiZGV2aWNlTW9kZWwiOiJ3ZWIiLCJhcHBOYW1lIjoid2ViIiwiYXBwVmVyc2lvbiI6IjkuMjAuMC04OTI1ODI5MDI2NDgzODUxNWUyNjRmNWIwNTFiN2MxNjAyYTU4NDgyIiwiY2xpZW50SUQiOiJiNTZlNTcyNy03ZDk1LTQ5YmItOTUzYy1jMzQwNzQzODcyNjIiLCJjbUF1ZGllbmNlSUQiOiIiLCJpc0NsaWVudEROVCI6ZmFsc2UsInVzZXJJRCI6IiIsImxvZ0xldmVsIjoiREVGQVVMVCIsInRpbWVab25lIjoiRXVyb3BlL0JlcmxpbiIsInNlcnZlclNpZGVBZHMiOmZhbHNlLCJlMmVCZWFjb25zIjpmYWxzZSwiZmVhdHVyZXMiOnsibXVsdGlQb2RBZHMiOnsiY29ob3J0IjoiIiwiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVyRGFzaE5nIjp7ImppdFBhY2siOiJyZXBhY2tKaXQsZGVjcnlwdCJ9LCJzdGl0Y2hlckhsc05nIjp7ImRlbXV4ZWRBdWRpbyI6ImppdCJ9LCJzdGl0Y2hlckhsc05nVmxsIjp7ImVuYWJsZWQiOnRydWV9LCJzdGl0Y2hlckhsc05nVm9kIjp7ImVuYWJsZWQiOnRydWV9fSwiZm1zUGFyYW1zIjp7ImZ3VmNJRDIiOiJiNTZlNTcyNy03ZDk1LTQ5YmItOTUzYy1jMzQwNzQzODcyNjIiLCJmd1ZjSUQyQ29wcGEiOiJiNTZlNTcyNy03ZDk1LTQ5YmItOTUzYy1jMzQwNzQzODcyNjIiLCJjdXN0b21QYXJhbXMiOnsiZm1zX2xpdmVyYW1wX2lkbCI6IiIsImZtc19lbWFpbGhhc2giOiIiLCJmbXNfc3Vic2NyaWJlcmlkIjoiIiwiZm1zX2lmYSI6IiIsImZtc19pZGZ2IjoiIiwiZm1zX3VzZXJpZCI6ImI1NmU1NzI3LTdkOTUtNDliYi05NTNjLWMzNDA3NDM4NzI2MiIsImZtc192Y2lkMnR5cGUiOiJ1c2VyaWQiLCJmbXNfcmFtcF9pZCI6IiIsImZtc19oaF9yYW1wX2lkIjoiIiwiZm1zX2JpZGlkdHlwZSI6IiIsIl9md18zUF9VSUQiOiIiLCJmbXNfcnVsZWlkIjoiMTAwMDAsMTAwMTMsMTAwMTYsMTAwMTUsMTAwMjAsMTAwMjEsMTAwMjIsMTAwMjMsMTAwMDksMTAwMTQsMTAwMjUifX0sInNlc3Npb25TdGFydFRpbWUiOjE3OTgxMzY4MjEzNjIsImlzcyI6ImJvb3QucGx1dG8udHYiLCJzdWIiOiJwcmk6djE6cGx1dG86ZGV2aWNlczpERTpZalUyWlRVM01qY3ROMlE1TlMwME9XSmlMVGsxTTJNdFl6TTBNRGMwTXpnM01qWXkiLCJhdWQiOiIqLnBsdXRvLnR2IiwiZXhwIjoxNzk4MjIzMjIxLCJpYXQiOjE3OTgxMzY4MjEsImp0aSI6IjcwNmNkN2I1LWVkZjYtNGJkYS1hOTk1LTIzMmNiZjc3MWY1MyJ9.foZEXAvtJEsRWgaOP7NKtq9h34Ad43ZBpbA1AbOcyWg&includeExtendedEvents=true",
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
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/6514346fa76507000887d441/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6IjdhNDlmMGI2LTkyYmEtNDgyYi05MDIwLTJiMmMzZjg1ODcyOCIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiJkMjE1YTYwYy0wMDEyLTExZjItOGJjZS05MjcxNDM4ZDgxMDEiLCJjbGllbnRJUCI6Ijg0LjE3LjUwLjE3MyIsImNpdHkiOiJMb25kb24iLCJwb3N0YWxDb2RlIjoiZWMybiAzYXIiLCJjb3VudHJ5IjoiR0IiLCJkbWEiOjAsImFjdGl2ZVJlZ2lvbiI6IkdCIiwiZGV2aWNlTGF0Ijo1MS41MDk5OTgzMjE1MzMyLCJkZXZpY2VMb24iOi0wLjA3OTk5OTk5ODIxMTg2MDY2LCJwcmVmZXJyZWRMYW5ndWFnZSI6ImVuIiwiZGV2aWNlVHlwZSI6IndlYiIsImRldmljZVZlcnNpb24iOiIxMjIuMC4wIiwiZGV2aWNlTWFrZSI6ImNocm9tZSIsImRldmljZU1vZGVsIjoid2ViIiwiYXBwTmFtZSI6IndlYiIsImFwcFZlcnNpb24iOiI5LjIwLjAtODkyNTgyOTAyNjQ4Mzg1MTVlMjY0ZjViMDUxYjdjMTYwMmE1ODQ4MiIsImNsaWVudElEIjoiYzc1YmIzZDAtMmY3OC00OTczLWE0NjYtMGIyZTc1NGE4OWU1IiwiY21BdWRpZW5jZUlEIjoiIiwiaXNDbGllbnRETlQiOmZhbHNlLCJ1c2VySUQiOiIiLCJsb2dMZXZlbCI6IkRFRkFVTFQiLCJ0aW1lWm9uZSI6IkV1cm9wZS9Mb25kb24iLCJzZXJ2ZXJTaWRlQWRzIjpmYWxzZSwiZTJlQmVhY29ucyI6ZmFsc2UsImZlYXR1cmVzIjp7Im11bHRpUG9kQWRzIjp7ImNvaG9ydCI6IiIsImVuYWJsZWQiOnRydWV9LCJzdGl0Y2hlckRhc2hOZyI6eyJqaXRQYWNrIjoicmVwYWNrSml0LGRlY3J5cHQifSwic3RpdGNoZXJIbHNOZyI6eyJkZW11eGVkQXVkaW8iOiJqaXQifSwic3RpdGNoZXJIbHNOZ1ZsbCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJIbHNOZ1ZvZCI6eyJlbmFibGVkIjp0cnVlfX0sImZtc1BhcmFtcyI6eyJmd1ZjSUQyIjoiYzc1YmIzZDAtMmY3OC00OTczLWE0NjYtMGIyZTc1NGE4OWU1IiwiZndWY0lEMkNvcHBhIjoiYzc1YmIzZDAtMmY3OC00OTczLWE0NjYtMGIyZTc1NGE4OWU1IiwiY3VzdG9tUGFyYW1zIjp7ImZtc19saXZlcmFtcF9pZGwiOiIiLCJmbXNfZW1haWxoYXNoIjoiIiwiZm1zX3N1YnNjcmliZXJpZCI6IiIsImZtc19pZmEiOiIiLCJmbXNfaWRmdiI6IiIsImZtc191c2VyaWQiOiJjNzViYjNkMC0yZjc4LTQ5NzMtYTQ2Ni0wYjJlNzU0YTg5ZTUiLCJmbXNfdmNpZDJ0eXBlIjoidXNlcmlkIiwiZm1zX3JhbXBfaWQiOiIiLCJmbXNfaGhfcmFtcF9pZCI6IiIsImZtc19iaWRpZHR5cGUiOiIiLCJfZndfM1BfVUlEIjoiIiwiZm1zX3J1bGVpZCI6IjEwMDEzLDEwMDE0LDEwMDE2LDEwMDIwLDEwMDIxLDEwMDI1LDEwMDAwLDEwMDA5LDEwMDE1LDEwMDIyLDEwMDIzIn19LCJzZXNzaW9uU3RhcnRUaW1lIjoxNzk4MTY5MTIzNTk1LCJpc3MiOiJib290LnBsdXRvLnR2Iiwic3ViIjoicHJpOnYxOnBsdXRvOmRldmljZXM6R0I6WXpjMVltSXpaREF0TW1ZM09DMDBPVGN6TFdFME5qWXRNR0l5WlRjMU5HRTRPV1UxIiwiYXVkIjoiKi5wbHV0by50diIsImV4cCI6MTc5ODI1NTUyMywiaWF0IjoxNzk4MTY5MTIzLCJqdGkiOiJiNzJlY2UwZC1kNjlhLTQwOTEtYmE0Ni02NjJiZWFmOTZmZDIifQ.vflQyCeL4k21OO_eqDF9404j8Onoc9r3CCO34ubAvS4&includeExtendedEvents=true",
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
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/654a4ab92c1d330008657ae5/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6IjdhNDlmMGI2LTkyYmEtNDgyYi05MDIwLTJiMmMzZjg1ODcyOCIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiIwMDVhNjQ0NS1mZmUxLTExZjEtOGNjMC0zYTQ5NTlmODFmZjgiLCJjbGllbnRJUCI6IjE5Mi4zNi4yNy43IiwiY2l0eSI6IkNvcGVuaGFnZW4iLCJwb3N0YWxDb2RlIjoiMTA1MCIsImNvdW50cnkiOiJESyIsImRtYSI6MCwiYWN0aXZlUmVnaW9uIjoiREsiLCJkZXZpY2VMYXQiOjU1LjY4MDAwMDMwNTE3NTc4LCJkZXZpY2VMb24iOjEyLjU5MDAwMDE1MjU4Nzg5LCJwcmVmZXJyZWRMYW5ndWFnZSI6ImVuIiwiZGV2aWNlVHlwZSI6IndlYiIsImRldmljZVZlcnNpb24iOiIxMjIuMC4wIiwiZGV2aWNlTWFrZSI6ImNocm9tZSIsImRldmljZU1vZGVsIjoid2ViIiwiYXBwTmFtZSI6IndlYiIsImFwcFZlcnNpb24iOiI5LjIwLjAtODkyNTgyOTAyNjQ4Mzg1MTVlMjY0ZjViMDUxYjdjMTYwMmE1ODQ4MiIsImNsaWVudElEIjoiZjIxOGM5NzQtZmY3Yy00YWU1LWIyYWYtZDA5MGI5YWY4YzdkIiwiY21BdWRpZW5jZUlEIjoiIiwiaXNDbGllbnRETlQiOmZhbHNlLCJ1c2VySUQiOiIiLCJsb2dMZXZlbCI6IkRFRkFVTFQiLCJ0aW1lWm9uZSI6IkV1cm9wZS9Db3BlbmhhZ2VuIiwic2VydmVyU2lkZUFkcyI6ZmFsc2UsImUyZUJlYWNvbnMiOmZhbHNlLCJmZWF0dXJlcyI6eyJtdWx0aVBvZEFkcyI6eyJjb2hvcnQiOiIiLCJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJBZFNlc3Npb25FdmVudCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJEYXNoTmciOnsiaml0UGFjayI6InJlcGFja0ppdCxkZWNyeXB0In0sInN0aXRjaGVySGxzTmciOnsiZGVtdXhlZEF1ZGlvIjoiaml0In0sInN0aXRjaGVySGxzTmdWbGwiOnsiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVySGxzTmdWb2QiOnsiZW5hYmxlZCI6dHJ1ZX19LCJmbXNQYXJhbXMiOnsiZndWY0lEMiI6ImYyMThjOTc0LWZmN2MtNGFlNS1iMmFmLWQwOTBiOWFmOGM3ZCIsImZ3VmNJRDJDb3BwYSI6ImYyMThjOTc0LWZmN2MtNGFlNS1iMmFmLWQwOTBiOWFmOGM3ZCIsImN1c3RvbVBhcmFtcyI6eyJmbXNfbGl2ZXJhbXBfaWRsIjoiIiwiZm1zX2VtYWlsaGFzaCI6IiIsImZtc19zdWJzY3JpYmVyaWQiOiIiLCJmbXNfaWZhIjoiIiwiZm1zX2lkZnYiOiIiLCJmbXNfdXNlcmlkIjoiZjIxOGM5NzQtZmY3Yy00YWU1LWIyYWYtZDA5MGI5YWY4YzdkIiwiZm1zX3ZjaWQydHlwZSI6InVzZXJpZCIsImZtc19yYW1wX2lkIjoiIiwiZm1zX2hoX3JhbXBfaWQiOiIiLCJmbXNfYmlkaWR0eXBlIjoiIiwiX2Z3XzNQX1VJRCI6IiIsImZtc19ydWxlaWQiOiIxMDAyMiwxMDAwMCwxMDAxNiwxMDAxNSwxMDAyMywxMDAyNSwxMDAwOSwxMDAxMywxMDAxNCwxMDAyMCwxMDAyMSJ9fSwic2Vzc2lvblN0YXJ0VGltZSI6MTc5ODE0NzcyNjM4NCwiaXNzIjoiYm9vdC5wbHV0by50diIsInN1YiI6InByaTp2MTpwbHV0bzpkZXZpY2VzOkRLOlpqSXhPR001TnpRdFptWTNZeTAwWVdVMUxXSXlZV1l0WkRBNU1HSTVZV1k0WXpkayIsImF1ZCI6IioucGx1dG8udHYiLCJleHAiOjE3OTgyMzQxMjYsImlhdCI6MTc5ODE0NzcyNiwianRpIjoiNTQ4M2VmYjItYjEwZi00ZDMyLWE1M2ItOTBhMmJmNzAzOGM0In0.r-RPOdu7ISeMUijE44MsF8QrIQnXeSrp0gpxdRFmsg0&includeExtendedEvents=true",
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
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/655ca7405812e80008883d4e/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6IjdhNDlmMGI2LTkyYmEtNDgyYi05MDIwLTJiMmMzZjg1ODcyOCIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiJiNGE2NWZjNS1mZmZhLTExZjEtOTU1Mi00NjMyMTQzNzcwNjYiLCJjbGllbnRJUCI6IjE5Mi4zNi4yNy43IiwiY2l0eSI6IkNvcGVuaGFnZW4iLCJwb3N0YWxDb2RlIjoiMTA1MCIsImNvdW50cnkiOiJESyIsImRtYSI6MCwiYWN0aXZlUmVnaW9uIjoiREsiLCJkZXZpY2VMYXQiOjU1LjY4MDAwMDMwNTE3NTc4LCJkZXZpY2VMb24iOjEyLjU5MDAwMDE1MjU4Nzg5LCJwcmVmZXJyZWRMYW5ndWFnZSI6ImVuIiwiZGV2aWNlVHlwZSI6IndlYiIsImRldmljZVZlcnNpb24iOiIxMjIuMC4wIiwiZGV2aWNlTWFrZSI6ImNocm9tZSIsImRldmljZU1vZGVsIjoid2ViIiwiYXBwTmFtZSI6IndlYiIsImFwcFZlcnNpb24iOiI5LjIwLjAtODkyNTgyOTAyNjQ4Mzg1MTVlMjY0ZjViMDUxYjdjMTYwMmE1ODQ4MiIsImNsaWVudElEIjoiYmQzYzIwY2UtY2ZjZi00OTg3LTg4ODktOWJkMjc1NjE3OTQ3IiwiY21BdWRpZW5jZUlEIjoiIiwiaXNDbGllbnRETlQiOmZhbHNlLCJ1c2VySUQiOiIiLCJsb2dMZXZlbCI6IkRFRkFVTFQiLCJ0aW1lWm9uZSI6IkV1cm9wZS9Db3BlbmhhZ2VuIiwic2VydmVyU2lkZUFkcyI6ZmFsc2UsImUyZUJlYWNvbnMiOmZhbHNlLCJmZWF0dXJlcyI6eyJtdWx0aVBvZEFkcyI6eyJjb2hvcnQiOiIiLCJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJBZFNlc3Npb25FdmVudCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJEYXNoTmciOnsiaml0UGFjayI6InJlcGFja0ppdCxkZWNyeXB0In0sInN0aXRjaGVySGxzTmciOnsiZGVtdXhlZEF1ZGlvIjoiaml0In0sInN0aXRjaGVySGxzTmdWbGwiOnsiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVySGxzTmdWb2QiOnsiZW5hYmxlZCI6dHJ1ZX19LCJmbXNQYXJhbXMiOnsiZndWY0lEMiI6ImJkM2MyMGNlLWNmY2YtNDk4Ny04ODg5LTliZDI3NTYxNzk0NyIsImZ3VmNJRDJDb3BwYSI6ImJkM2MyMGNlLWNmY2YtNDk4Ny04ODg5LTliZDI3NTYxNzk0NyIsImN1c3RvbVBhcmFtcyI6eyJmbXNfbGl2ZXJhbXBfaWRsIjoiIiwiZm1zX2VtYWlsaGFzaCI6IiIsImZtc19zdWJzY3JpYmVyaWQiOiIiLCJmbXNfaWZhIjoiIiwiZm1zX2lkZnYiOiIiLCJmbXNfdXNlcmlkIjoiYmQzYzIwY2UtY2ZjZi00OTg3LTg4ODktOWJkMjc1NjE3OTQ3IiwiZm1zX3ZjaWQydHlwZSI6InVzZXJpZCIsImZtc19yYW1wX2lkIjoiIiwiZm1zX2hoX3JhbXBfaWQiOiIiLCJmbXNfYmlkaWR0eXBlIjoiIiwiX2Z3XzNQX1VJRCI6IiIsImZtc19ydWxlaWQiOiIxMDAxNSwxMDAyMSwxMDAyMiwxMDAxMywxMDAyMCwxMDAyMywxMDAyNSwxMDAwMCwxMDAwOSwxMDAxNCwxMDAxNiJ9fSwic2Vzc2lvblN0YXJ0VGltZSI6MTc5ODE1ODc2NjI5MCwiaXNzIjoiYm9vdC5wbHV0by50diIsInN1YiI6InByaTp2MTpwbHV0bzpkZXZpY2VzOkRLOlltUXpZekl3WTJVdFkyWmpaaTAwT1RnM0xUZzRPRGt0T1dKa01qYzFOakUzT1RRMyIsImF1ZCI6IioucGx1dG8udHYiLCJleHAiOjE3OTgyNDUxNjYsImlhdCI6MTc5ODE1ODc2NiwianRpIjoiNjVjZjkwMmQtY2U3NC00MjJkLWE4OWYtYTJmODliZTcxODdiIn0.IlmTmJt0Vyw6opzmC9UeFqk0FIoXNmrCGn-PHXU_Z2A&includeExtendedEvents=true",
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
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/6578843432c1b300089a9a98/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6IjdhNDlmMGI2LTkyYmEtNDgyYi05MDIwLTJiMmMzZjg1ODcyOCIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiI2ZGM3NjNkZi0wMDEzLTExZjItOGE3Ny0zZTQ0NWQ4OWIyOGYiLCJjbGllbnRJUCI6Ijc4LjI2LjM4LjEwMyIsImNpdHkiOiJWYWFnIiwicG9zdGFsQ29kZSI6IjgyODkiLCJjb3VudHJ5IjoiTk8iLCJkbWEiOjAsImFjdGl2ZVJlZ2lvbiI6Ik5PIiwiZGV2aWNlTGF0Ijo2Ny4xMjk5OTcyNTM0MTc5NywiZGV2aWNlTG9uIjoxNC4wNjAwMDA0MTk2MTY3LCJwcmVmZXJyZWRMYW5ndWFnZSI6ImVuIiwiZGV2aWNlVHlwZSI6IndlYiIsImRldmljZVZlcnNpb24iOiIxMjIuMC4wIiwiZGV2aWNlTWFrZSI6ImNocm9tZSIsImRldmljZU1vZGVsIjoid2ViIiwiYXBwTmFtZSI6IndlYiIsImFwcFZlcnNpb24iOiI5LjIwLjAtODkyNTgyOTAyNjQ4Mzg1MTVlMjY0ZjViMDUxYjdjMTYwMmE1ODQ4MiIsImNsaWVudElEIjoiZDZlZGM1Y2QtYWUyNi00ODc0LWFlZTEtZDQxNTczOTI5Mjk4IiwiY21BdWRpZW5jZUlEIjoiIiwiaXNDbGllbnRETlQiOmZhbHNlLCJ1c2VySUQiOiIiLCJsb2dMZXZlbCI6IkRFRkFVTFQiLCJ0aW1lWm9uZSI6IkV1cm9wZS9Pc2xvIiwic2VydmVyU2lkZUFkcyI6ZmFsc2UsImUyZUJlYWNvbnMiOmZhbHNlLCJmZWF0dXJlcyI6eyJtdWx0aVBvZEFkcyI6eyJjb2hvcnQiOiIiLCJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJBZFNlc3Npb25FdmVudCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJEYXNoTmciOnsiaml0UGFjayI6InJlcGFja0ppdCxkZWNyeXB0In0sInN0aXRjaGVySGxzTmciOnsiZGVtdXhlZEF1ZGlvIjoiaml0In0sInN0aXRjaGVySGxzTmdWbGwiOnsiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVySGxzTmdWb2QiOnsiZW5hYmxlZCI6dHJ1ZX19LCJmbXNQYXJhbXMiOnsiZndWY0lEMiI6ImQ2ZWRjNWNkLWFlMjYtNDg3NC1hZWUxLWQ0MTU3MzkyOTI5OCIsImZ3VmNJRDJDb3BwYSI6ImQ2ZWRjNWNkLWFlMjYtNDg3NC1hZWUxLWQ0MTU3MzkyOTI5OCIsImN1c3RvbVBhcmFtcyI6eyJmbXNfbGl2ZXJhbXBfaWRsIjoiIiwiZm1zX2VtYWlsaGFzaCI6IiIsImZtc19zdWJzY3JpYmVyaWQiOiIiLCJmbXNfaWZhIjoiIiwiZm1zX2lkZnYiOiIiLCJmbXNfdXNlcmlkIjoiZDZlZGM1Y2QtYWUyNi00ODc0LWFlZTEtZDQxNTczOTI5Mjk4IiwiZm1zX3ZjaWQydHlwZSI6InVzZXJpZCIsImZtc19yYW1wX2lkIjoiIiwiZm1zX2hoX3JhbXBfaWQiOiIiLCJmbXNfYmlkaWR0eXBlIjoiIiwiX2Z3XzNQX1VJRCI6IiIsImZtc19ydWxlaWQiOiIxMDAxNCwxMDAxNiwxMDAxNSwxMDAyMSwxMDAyMywxMDAyNSwxMDAwOSwxMDAyMCwxMDAyMiwxMDAwMCwxMDAxMyJ9fSwic2Vzc2lvblN0YXJ0VGltZSI6MTc5ODE2OTM4NDgwNiwiaXNzIjoiYm9vdC5wbHV0by50diIsInN1YiI6InByaTp2MTpwbHV0bzpkZXZpY2VzOk5POlpEWmxaR00xWTJRdFlXVXlOaTAwT0RjMExXRmxaVEV0WkRReE5UY3pPVEk1TWprNCIsImF1ZCI6IioucGx1dG8udHYiLCJleHAiOjE3OTgyNTU3ODQsImlhdCI6MTc5ODE2OTM4NCwianRpIjoiYjY5ZDRhOGMtNWY1NS00M2NkLWI1MmQtMzI0ZDNkM2E1ODUxIn0.1DwqHQpR6BDvlK1NrFBZEq03EIOtiZ9IQPXoisnl-4A&includeExtendedEvents=true",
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
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/65790cda6e4f6a0008768764/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6IjdhNDlmMGI2LTkyYmEtNDgyYi05MDIwLTJiMmMzZjg1ODcyOCIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiI3MWU5ZmVhZS1mZmM3LTExZjEtOGZjNy1hZTNmYjU0ZGM0ODkiLCJjbGllbnRJUCI6IjE4NS4yMzYuMjAwLjE3MiIsImNpdHkiOiJMb3MgQW5nZWxlcyIsInBvc3RhbENvZGUiOiI5MDAxMSIsImNvdW50cnkiOiJVUyIsImRtYSI6ODAzLCJhY3RpdmVSZWdpb24iOiJVUyIsImRldmljZUxhdCI6MzQuMDA5OTk4MzIxNTMzMiwiZGV2aWNlTG9uIjotMTE4LjI2MDAwMjEzNjIzMDQ3LCJwcmVmZXJyZWRMYW5ndWFnZSI6ImVuIiwiZGV2aWNlVHlwZSI6IndlYiIsImRldmljZVZlcnNpb24iOiIxMjIuMC4wIiwiZGV2aWNlTWFrZSI6ImNocm9tZSIsImRldmljZU1vZGVsIjoid2ViIiwiYXBwTmFtZSI6IndlYiIsImFwcFZlcnNpb24iOiI5LjIwLjAtODkyNTgyOTAyNjQ4Mzg1MTVlMjY0ZjViMDUxYjdjMTYwMmE1ODQ4MiIsImNsaWVudElEIjoiYThlMWIwNmMtMjZiZi00MGE5LThlYWMtYTEzZmQxZjI2NDgxIiwiY21BdWRpZW5jZUlEIjoiIiwiaXNDbGllbnRETlQiOmZhbHNlLCJ1c2VySUQiOiIiLCJsb2dMZXZlbCI6IkRFRkFVTFQiLCJ0aW1lWm9uZSI6IkFtZXJpY2EvTG9zX0FuZ2VsZXMiLCJzZXJ2ZXJTaWRlQWRzIjpmYWxzZSwiZTJlQmVhY29ucyI6ZmFsc2UsImZlYXR1cmVzIjp7ImFkTG9hZCI6eyJjb2hvcnQiOiIifSwibXVsdGlBdWRpbyI6eyJlbmFibGVkIjp0cnVlfSwibXVsdGlQb2RBZHMiOnsiY29ob3J0IjoiIiwiZW5hYmxlZCI6dHJ1ZX0sInNlYXJjaEFQSSI6eyJxdWVyeVZlcnNpb24iOiJoeWJyaWQifSwic3RpdGNoZXJBZFNlc3Npb25FdmVudCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJEYXNoTmciOnsiaml0UGFjayI6InJlcGFja0ppdCxkZWNyeXB0In0sInN0aXRjaGVySGxzTmciOnsiZGVtdXhlZEF1ZGlvIjoiaml0In0sInN0aXRjaGVySGxzTmdWbGwiOnsiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVySGxzTmdWb2QiOnsiZW5hYmxlZCI6dHJ1ZX19LCJmbXNQYXJhbXMiOnsiZndWY0lEMiI6ImE4ZTFiMDZjLTI2YmYtNDBhOS04ZWFjLWExM2ZkMWYyNjQ4MSIsImZ3VmNJRDJDb3BwYSI6ImE4ZTFiMDZjLTI2YmYtNDBhOS04ZWFjLWExM2ZkMWYyNjQ4MSIsImN1c3RvbVBhcmFtcyI6eyJmbXNfbGl2ZXJhbXBfaWRsIjoiIiwiZm1zX2VtYWlsaGFzaCI6IiIsImZtc19zdWJzY3JpYmVyaWQiOiIiLCJmbXNfaWZhIjoiIiwiZm1zX2lkZnYiOiIiLCJmbXNfdXNlcmlkIjoiYThlMWIwNmMtMjZiZi00MGE5LThlYWMtYTEzZmQxZjI2NDgxIiwiZm1zX3ZjaWQydHlwZSI6InVzZXJpZCIsImZtc19yYW1wX2lkIjoiIiwiZm1zX2hoX3JhbXBfaWQiOiIiLCJmbXNfYmlkaWR0eXBlIjoiIiwiX2Z3XzNQX1VJRCI6IiIsImZtc19ydWxlaWQiOiIxMDAwOSwxMDAwMCJ9fSwic2Vzc2lvblN0YXJ0VGltZSI6MTc5ODEzNjc0OTk5MywiaXNzIjoiYm9vdC5wbHV0by50diIsInN1YiI6InByaTp2MTpwbHV0bzpkZXZpY2VzOlVTOllUaGxNV0l3Tm1NdE1qWmlaaTAwTUdFNUxUaGxZV010WVRFelptUXhaakkyTkRneCIsImF1ZCI6IioucGx1dG8udHYiLCJleHAiOjE3OTgyMjMxNTAsImlhdCI6MTc5ODEzNjc1MCwianRpIjoiMzgyYjU0YjktMWVjMy00NTcxLThhMjgtMjM4MTUzNzcwMzNiIn0.RQekzLnfUFis6K9atxNSblqZCeO4N9I29_jyltqbmUM&includeExtendedEvents=true",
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
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/65d87a908145cb0008265c6d/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6IjdhNDlmMGI2LTkyYmEtNDgyYi05MDIwLTJiMmMzZjg1ODcyOCIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiIzYzg5ZWE1MC1mZmM4LTExZjEtYmU4ZS02YWRkYTY3YzcxYzUiLCJjbGllbnRJUCI6IjE5Mi4zNi4yNy43IiwiY2l0eSI6IkNvcGVuaGFnZW4iLCJwb3N0YWxDb2RlIjoiMTA1MCIsImNvdW50cnkiOiJESyIsImRtYSI6MCwiYWN0aXZlUmVnaW9uIjoiREsiLCJkZXZpY2VMYXQiOjU1LjY4MDAwMDMwNTE3NTc4LCJkZXZpY2VMb24iOjEyLjU5MDAwMDE1MjU4Nzg5LCJwcmVmZXJyZWRMYW5ndWFnZSI6ImVuIiwiZGV2aWNlVHlwZSI6IndlYiIsImRldmljZVZlcnNpb24iOiIxMjIuMC4wIiwiZGV2aWNlTWFrZSI6ImNocm9tZSIsImRldmljZU1vZGVsIjoid2ViIiwiYXBwTmFtZSI6IndlYiIsImFwcFZlcnNpb24iOiI5LjIwLjAtODkyNTgyOTAyNjQ4Mzg1MTVlMjY0ZjViMDUxYjdjMTYwMmE1ODQ4MiIsImNsaWVudElEIjoiNzA2ZDViMWUtZTg2ZC00YWZhLTlmOTAtYmMwMTM5ZjYwNzRiIiwiY21BdWRpZW5jZUlEIjoiIiwiaXNDbGllbnRETlQiOmZhbHNlLCJ1c2VySUQiOiIiLCJsb2dMZXZlbCI6IkRFRkFVTFQiLCJ0aW1lWm9uZSI6IkV1cm9wZS9Db3BlbmhhZ2VuIiwic2VydmVyU2lkZUFkcyI6ZmFsc2UsImUyZUJlYWNvbnMiOmZhbHNlLCJmZWF0dXJlcyI6eyJtdWx0aVBvZEFkcyI6eyJjb2hvcnQiOiIiLCJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJBZFNlc3Npb25FdmVudCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJEYXNoTmciOnsiaml0UGFjayI6InJlcGFja0ppdCxkZWNyeXB0In0sInN0aXRjaGVySGxzTmciOnsiZGVtdXhlZEF1ZGlvIjoiaml0In0sInN0aXRjaGVySGxzTmdWbGwiOnsiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVySGxzTmdWb2QiOnsiZW5hYmxlZCI6dHJ1ZX19LCJmbXNQYXJhbXMiOnsiZndWY0lEMiI6IjcwNmQ1YjFlLWU4NmQtNGFmYS05ZjkwLWJjMDEzOWY2MDc0YiIsImZ3VmNJRDJDb3BwYSI6IjcwNmQ1YjFlLWU4NmQtNGFmYS05ZjkwLWJjMDEzOWY2MDc0YiIsImN1c3RvbVBhcmFtcyI6eyJmbXNfbGl2ZXJhbXBfaWRsIjoiIiwiZm1zX2VtYWlsaGFzaCI6IiIsImZtc19zdWJzY3JpYmVyaWQiOiIiLCJmbXNfaWZhIjoiIiwiZm1zX2lkZnYiOiIiLCJmbXNfdXNlcmlkIjoiNzA2ZDViMWUtZTg2ZC00YWZhLTlmOTAtYmMwMTM5ZjYwNzRiIiwiZm1zX3ZjaWQydHlwZSI6InVzZXJpZCIsImZtc19yYW1wX2lkIjoiIiwiZm1zX2hoX3JhbXBfaWQiOiIiLCJmbXNfYmlkaWR0eXBlIjoiIiwiX2Z3XzNQX1VJRCI6IiIsImZtc19ydWxlaWQiOiIxMDAxNCwxMDAxNiwxMDAyMCwxMDAyMSwxMDAwMCwxMDAxNSwxMDAyMiwxMDAyMywxMDAyNSwxMDAwOSwxMDAxMyJ9fSwic2Vzc2lvblN0YXJ0VGltZSI6MTc5ODEzNzA4OTk0MCwiaXNzIjoiYm9vdC5wbHV0by50diIsInN1YiI6InByaTp2MTpwbHV0bzpkZXZpY2VzOkRLOk56QTJaRFZpTVdVdFpUZzJaQzAwWVdaaExUbG1PVEF0WW1Nd01UTTVaall3TnpSaSIsImF1ZCI6IioucGx1dG8udHYiLCJleHAiOjE3OTgyMjM0OTAsImlhdCI6MTc5ODEzNzA5MCwianRpIjoiZTcwOTQ5ZTQtNjUzZC00OWIxLTllNmUtMmJlYzU1MmY1MDIzIn0.bFHyvzCHwqYtNHx-NzEDcM4SIj1EwDtmvMqrBnCNTyE&includeExtendedEvents=true",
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
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/65d87fa0f7f0af0008b2358b/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6IjdhNDlmMGI2LTkyYmEtNDgyYi05MDIwLTJiMmMzZjg1ODcyOCIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiI2YzYyMjJkYi0wMDEzLTExZjItYWE0Yy0wNjQxODdiMjg4MDMiLCJjbGllbnRJUCI6Ijc4LjI2LjM4LjEwMyIsImNpdHkiOiJWYWFnIiwicG9zdGFsQ29kZSI6IjgyODkiLCJjb3VudHJ5IjoiTk8iLCJkbWEiOjAsImFjdGl2ZVJlZ2lvbiI6Ik5PIiwiZGV2aWNlTGF0Ijo2Ny4xMjk5OTcyNTM0MTc5NywiZGV2aWNlTG9uIjoxNC4wNjAwMDA0MTk2MTY3LCJwcmVmZXJyZWRMYW5ndWFnZSI6ImVuIiwiZGV2aWNlVHlwZSI6IndlYiIsImRldmljZVZlcnNpb24iOiIxMjIuMC4wIiwiZGV2aWNlTWFrZSI6ImNocm9tZSIsImRldmljZU1vZGVsIjoid2ViIiwiYXBwTmFtZSI6IndlYiIsImFwcFZlcnNpb24iOiI5LjIwLjAtODkyNTgyOTAyNjQ4Mzg1MTVlMjY0ZjViMDUxYjdjMTYwMmE1ODQ4MiIsImNsaWVudElEIjoiMmM2N2NkYmQtOTAxNy00YmFkLWE5YjMtYjFiNDYyMGEwOGQ2IiwiY21BdWRpZW5jZUlEIjoiIiwiaXNDbGllbnRETlQiOmZhbHNlLCJ1c2VySUQiOiIiLCJsb2dMZXZlbCI6IkRFRkFVTFQiLCJ0aW1lWm9uZSI6IkV1cm9wZS9Pc2xvIiwic2VydmVyU2lkZUFkcyI6ZmFsc2UsImUyZUJlYWNvbnMiOmZhbHNlLCJmZWF0dXJlcyI6eyJtdWx0aVBvZEFkcyI6eyJjb2hvcnQiOiIiLCJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJEYXNoTmciOnsiaml0UGFjayI6InJlcGFja0ppdCxkZWNyeXB0In0sInN0aXRjaGVySGxzTmciOnsiZGVtdXhlZEF1ZGlvIjoiaml0In0sInN0aXRjaGVySGxzTmdWbGwiOnsiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVySGxzTmdWb2QiOnsiZW5hYmxlZCI6dHJ1ZX19LCJmbXNQYXJhbXMiOnsiZndWY0lEMiI6IjJjNjdjZGJkLTkwMTctNGJhZC1hOWIzLWIxYjQ2MjBhMDhkNiIsImZ3VmNJRDJDb3BwYSI6IjJjNjdjZGJkLTkwMTctNGJhZC1hOWIzLWIxYjQ2MjBhMDhkNiIsImN1c3RvbVBhcmFtcyI6eyJmbXNfbGl2ZXJhbXBfaWRsIjoiIiwiZm1zX2VtYWlsaGFzaCI6IiIsImZtc19zdWJzY3JpYmVyaWQiOiIiLCJmbXNfaWZhIjoiIiwiZm1zX2lkZnYiOiIiLCJmbXNfdXNlcmlkIjoiMmM2N2NkYmQtOTAxNy00YmFkLWE5YjMtYjFiNDYyMGEwOGQ2IiwiZm1zX3ZjaWQydHlwZSI6InVzZXJpZCIsImZtc19yYW1wX2lkIjoiIiwiZm1zX2hoX3JhbXBfaWQiOiIiLCJmbXNfYmlkaWR0eXBlIjoiIiwiX2Z3XzNQX1VJRCI6IiIsImZtc19ydWxlaWQiOiIxMDAyMiwxMDAwOSwxMDAxMywxMDAxNiwxMDAxNSwxMDAyMSwxMDAyMywxMDAyNSwxMDAwMCwxMDAxNCwxMDAyMCJ9fSwic2Vzc2lvblN0YXJ0VGltZSI6MTc5ODE2OTM4MjQ2NSwiaXNzIjoiYm9vdC5wbHV0by50diIsInN1YiI6InByaTp2MTpwbHV0bzpkZXZpY2VzOk5POk1tTTJOMk5rWW1RdE9UQXhOeTAwWW1Ga0xXRTVZak10WWpGaU5EWXlNR0V3T0dRMiIsImF1ZCI6IioucGx1dG8udHYiLCJleHAiOjE3OTgyNTU3ODIsImlhdCI6MTc5ODE2OTM4MiwianRpIjoiMjkwMzMwMTgtZWQ2ZC00ZTg0LWEyNzEtZGRlOWNiYmRkMTg3In0.vC-gAwEipIosrQtxI8R9SoZ0A811nJLtUdCrC0DAMS4&includeExtendedEvents=true",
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
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/6759eeb1bd523200083b4f29/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6IjdhNDlmMGI2LTkyYmEtNDgyYi05MDIwLTJiMmMzZjg1ODcyOCIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiI5ZDgxM2IwZS1mZmM3LTExZjEtYWI3YS1kMjcyYWY3OGFkODEiLCJjbGllbnRJUCI6IjE3Ny4xOTIuMjU1LjM4IiwiY2l0eSI6IlJpbyBEZSBKYW5laXJvIiwicG9zdGFsQ29kZSI6IjIxNTQ1LTI3MCIsImNvdW50cnkiOiJCUiIsImRtYSI6MCwiYWN0aXZlUmVnaW9uIjoiQlIiLCJkZXZpY2VMYXQiOi0yMi44NDAwMDAxNTI1ODc4OSwiZGV2aWNlTG9uIjotNDMuMzQwMDAwMTUyNTg3ODksInByZWZlcnJlZExhbmd1YWdlIjoiZW4iLCJkZXZpY2VUeXBlIjoid2ViIiwiZGV2aWNlVmVyc2lvbiI6IjEyMi4wLjAiLCJkZXZpY2VNYWtlIjoiY2hyb21lIiwiZGV2aWNlTW9kZWwiOiJ3ZWIiLCJhcHBOYW1lIjoid2ViIiwiYXBwVmVyc2lvbiI6IjkuMjAuMC04OTI1ODI5MDI2NDgzODUxNWUyNjRmNWIwNTFiN2MxNjAyYTU4NDgyIiwiY2xpZW50SUQiOiIzMjA3MGVjYi1iY2QwLTQ3YTEtODcxNS1hYjJmMWM5NjQ3Y2QiLCJjbUF1ZGllbmNlSUQiOiIiLCJpc0NsaWVudEROVCI6ZmFsc2UsInVzZXJJRCI6IiIsImxvZ0xldmVsIjoiREVGQVVMVCIsInRpbWVab25lIjoiQW1lcmljYS9TYW9fUGF1bG8iLCJzZXJ2ZXJTaWRlQWRzIjpmYWxzZSwiZTJlQmVhY29ucyI6ZmFsc2UsImZlYXR1cmVzIjp7Im11bHRpUG9kQWRzIjp7ImNvaG9ydCI6IiIsImVuYWJsZWQiOnRydWV9LCJzdGl0Y2hlckFkU2Vzc2lvbkV2ZW50Ijp7ImVuYWJsZWQiOnRydWV9LCJzdGl0Y2hlckRhc2hOZyI6eyJqaXRQYWNrIjoicmVwYWNrSml0LGRlY3J5cHQifSwic3RpdGNoZXJIbHNOZyI6eyJkZW11eGVkQXVkaW8iOiJqaXQifSwic3RpdGNoZXJIbHNOZ1ZsbCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJIbHNOZ1ZvZCI6eyJlbmFibGVkIjp0cnVlfX0sImZtc1BhcmFtcyI6eyJmd1ZjSUQyIjoiMzIwNzBlY2ItYmNkMC00N2ExLTg3MTUtYWIyZjFjOTY0N2NkIiwiZndWY0lEMkNvcHBhIjoiMzIwNzBlY2ItYmNkMC00N2ExLTg3MTUtYWIyZjFjOTY0N2NkIiwiY3VzdG9tUGFyYW1zIjp7ImZtc19saXZlcmFtcF9pZGwiOiIiLCJmbXNfZW1haWxoYXNoIjoiIiwiZm1zX3N1YnNjcmliZXJpZCI6IiIsImZtc19pZmEiOiIiLCJmbXNfaWRmdiI6IiIsImZtc191c2VyaWQiOiIzMjA3MGVjYi1iY2QwLTQ3YTEtODcxNS1hYjJmMWM5NjQ3Y2QiLCJmbXNfdmNpZDJ0eXBlIjoidXNlcmlkIiwiZm1zX3JhbXBfaWQiOiIiLCJmbXNfaGhfcmFtcF9pZCI6IiIsImZtc19iaWRpZHR5cGUiOiIiLCJfZndfM1BfVUlEIjoiIiwiZm1zX3J1bGVpZCI6IjEwMDE0LDEwMDE2LDEwMDIyLDEwMDAwLDEwMDA5LDEwMDEzLDEwMDE1LDEwMDIwLDEwMDIxLDEwMDIzIn19LCJzZXNzaW9uU3RhcnRUaW1lIjoxNzk4MTM2ODIzMTI2LCJpc3MiOiJib290LnBsdXRvLnR2Iiwic3ViIjoicHJpOnYxOnBsdXRvOmRldmljZXM6QlI6TXpJd056QmxZMkl0WW1Oa01DMDBOMkV4TFRnM01UVXRZV0l5WmpGak9UWTBOMk5rIiwiYXVkIjoiKi5wbHV0by50diIsImV4cCI6MTc5ODIyMzIyMywiaWF0IjoxNzk4MTM2ODIzLCJqdGkiOiI3OTRkZjYwYi03OWIxLTQzYWQtODA1OS05NWI1Y2Q3MTZlZGQifQ.Cb8UEwRzSzI0Tmb5C-g0orcD1EEdsmP0DFmoTwXk6v0&includeExtendedEvents=true",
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
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/6850408053d981d1fdb01696/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6IjdhNDlmMGI2LTkyYmEtNDgyYi05MDIwLTJiMmMzZjg1ODcyOCIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiJkMGRjNmI4ZS0wMDEyLTExZjItYTljYi1hZThjMWIwZmViZDIiLCJjbGllbnRJUCI6Ijg0LjE3LjUwLjE3MyIsImNpdHkiOiJMb25kb24iLCJwb3N0YWxDb2RlIjoiZWMybiAzYXIiLCJjb3VudHJ5IjoiR0IiLCJkbWEiOjAsImFjdGl2ZVJlZ2lvbiI6IkdCIiwiZGV2aWNlTGF0Ijo1MS41MDk5OTgzMjE1MzMyLCJkZXZpY2VMb24iOi0wLjA3OTk5OTk5ODIxMTg2MDY2LCJwcmVmZXJyZWRMYW5ndWFnZSI6ImVuIiwiZGV2aWNlVHlwZSI6IndlYiIsImRldmljZVZlcnNpb24iOiIxMjIuMC4wIiwiZGV2aWNlTWFrZSI6ImNocm9tZSIsImRldmljZU1vZGVsIjoid2ViIiwiYXBwTmFtZSI6IndlYiIsImFwcFZlcnNpb24iOiI5LjIwLjAtODkyNTgyOTAyNjQ4Mzg1MTVlMjY0ZjViMDUxYjdjMTYwMmE1ODQ4MiIsImNsaWVudElEIjoiOTI3N2MyOWItZGY5MS00NmI2LWIwZjAtMWZiMGYxYmQ1OWJlIiwiY21BdWRpZW5jZUlEIjoiIiwiaXNDbGllbnRETlQiOmZhbHNlLCJ1c2VySUQiOiIiLCJsb2dMZXZlbCI6IkRFRkFVTFQiLCJ0aW1lWm9uZSI6IkV1cm9wZS9Mb25kb24iLCJzZXJ2ZXJTaWRlQWRzIjpmYWxzZSwiZTJlQmVhY29ucyI6ZmFsc2UsImZlYXR1cmVzIjp7Im11bHRpUG9kQWRzIjp7ImNvaG9ydCI6IiIsImVuYWJsZWQiOnRydWV9LCJzdGl0Y2hlckFkU2Vzc2lvbkV2ZW50Ijp7ImVuYWJsZWQiOnRydWV9LCJzdGl0Y2hlckRhc2hOZyI6eyJqaXRQYWNrIjoicmVwYWNrSml0LGRlY3J5cHQifSwic3RpdGNoZXJIbHNOZyI6eyJkZW11eGVkQXVkaW8iOiJqaXQifSwic3RpdGNoZXJIbHNOZ1ZsbCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJIbHNOZ1ZvZCI6eyJlbmFibGVkIjp0cnVlfX0sImZtc1BhcmFtcyI6eyJmd1ZjSUQyIjoiOTI3N2MyOWItZGY5MS00NmI2LWIwZjAtMWZiMGYxYmQ1OWJlIiwiZndWY0lEMkNvcHBhIjoiOTI3N2MyOWItZGY5MS00NmI2LWIwZjAtMWZiMGYxYmQ1OWJlIiwiY3VzdG9tUGFyYW1zIjp7ImZtc19saXZlcmFtcF9pZGwiOiIiLCJmbXNfZW1haWxoYXNoIjoiIiwiZm1zX3N1YnNjcmliZXJpZCI6IiIsImZtc19pZmEiOiIiLCJmbXNfaWRmdiI6IiIsImZtc191c2VyaWQiOiI5Mjc3YzI5Yi1kZjkxLTQ2YjYtYjBmMC0xZmIwZjFiZDU5YmUiLCJmbXNfdmNpZDJ0eXBlIjoidXNlcmlkIiwiZm1zX3JhbXBfaWQiOiIiLCJmbXNfaGhfcmFtcF9pZCI6IiIsImZtc19iaWRpZHR5cGUiOiIiLCJfZndfM1BfVUlEIjoiIiwiZm1zX3J1bGVpZCI6IjEwMDIwLDEwMDIyLDEwMDI1LDEwMDAwLDEwMDE0LDEwMDE2LDEwMDE1LDEwMDIxLDEwMDIzLDEwMDA5LDEwMDEzIn19LCJzZXNzaW9uU3RhcnRUaW1lIjoxNzk4MTY5MTIxNTQyLCJpc3MiOiJib290LnBsdXRvLnR2Iiwic3ViIjoicHJpOnYxOnBsdXRvOmRldmljZXM6R0I6T1RJM04yTXlPV0l0WkdZNU1TMDBObUkyTFdJd1pqQXRNV1ppTUdZeFltUTFPV0psIiwiYXVkIjoiKi5wbHV0by50diIsImV4cCI6MTc5ODI1NTUyMSwiaWF0IjoxNzk4MTY5MTIxLCJqdGkiOiIyZWRmMzIzNS05YmZmLTQxMGYtOWJkMS1kMzk3MjU5YjA3ZjEifQ.MHPLt23yGt277XizBENRWVPRRhVbCVvkCU8Tc52p8kw&includeExtendedEvents=true",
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
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/686e7499e0ecf0e0cc25dbe3/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6IjdhNDlmMGI2LTkyYmEtNDgyYi05MDIwLTJiMmMzZjg1ODcyOCIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiJlODgzYzA2Yy1mZmM3LTExZjEtYWEwMC0xMmQwMzRmNjg5NDkiLCJjbGllbnRJUCI6IjE3Ni4zMS44NC4yNDkiLCJjaXR5IjoiUm91YmFpeCIsInBvc3RhbENvZGUiOiI1OTEwMCIsImNvdW50cnkiOiJGUiIsImRtYSI6MCwiYWN0aXZlUmVnaW9uIjoiRlIiLCJkZXZpY2VMYXQiOjUwLjY4OTk5ODYyNjcwODk4NCwiZGV2aWNlTG9uIjozLjE4MDAwMDA2Njc1NzIwMiwicHJlZmVycmVkTGFuZ3VhZ2UiOiJlbiIsImRldmljZVR5cGUiOiJ3ZWIiLCJkZXZpY2VWZXJzaW9uIjoiMTIyLjAuMCIsImRldmljZU1ha2UiOiJjaHJvbWUiLCJkZXZpY2VNb2RlbCI6IndlYiIsImFwcE5hbWUiOiJ3ZWIiLCJhcHBWZXJzaW9uIjoiOS4yMC4wLTg5MjU4MjkwMjY0ODM4NTE1ZTI2NGY1YjA1MWI3YzE2MDJhNTg0ODIiLCJjbGllbnRJRCI6ImJhOWM0NTM0LTk5NjctNDBlZC04YWRkLWY0YzIzOTIyNDBlMSIsImNtQXVkaWVuY2VJRCI6IiIsImlzQ2xpZW50RE5UIjpmYWxzZSwidXNlcklEIjoiIiwibG9nTGV2ZWwiOiJERUZBVUxUIiwidGltZVpvbmUiOiJFdXJvcGUvUGFyaXMiLCJzZXJ2ZXJTaWRlQWRzIjpmYWxzZSwiZTJlQmVhY29ucyI6ZmFsc2UsImZlYXR1cmVzIjp7Im11bHRpUG9kQWRzIjp7ImNvaG9ydCI6IiIsImVuYWJsZWQiOnRydWV9LCJzdGl0Y2hlckRhc2hOZyI6eyJqaXRQYWNrIjoicmVwYWNrSml0LGRlY3J5cHQifSwic3RpdGNoZXJIbHNOZyI6eyJkZW11eGVkQXVkaW8iOiJqaXQifSwic3RpdGNoZXJIbHNOZ1ZsbCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJIbHNOZ1ZvZCI6eyJlbmFibGVkIjp0cnVlfX0sImZtc1BhcmFtcyI6eyJmd1ZjSUQyIjoiYmE5YzQ1MzQtOTk2Ny00MGVkLThhZGQtZjRjMjM5MjI0MGUxIiwiZndWY0lEMkNvcHBhIjoiYmE5YzQ1MzQtOTk2Ny00MGVkLThhZGQtZjRjMjM5MjI0MGUxIiwiY3VzdG9tUGFyYW1zIjp7ImZtc19saXZlcmFtcF9pZGwiOiIiLCJmbXNfZW1haWxoYXNoIjoiIiwiZm1zX3N1YnNjcmliZXJpZCI6IiIsImZtc19pZmEiOiIiLCJmbXNfaWRmdiI6IiIsImZtc191c2VyaWQiOiJiYTljNDUzNC05OTY3LTQwZWQtOGFkZC1mNGMyMzkyMjQwZTEiLCJmbXNfdmNpZDJ0eXBlIjoidXNlcmlkIiwiZm1zX3JhbXBfaWQiOiIiLCJmbXNfaGhfcmFtcF9pZCI6IiIsImZtc19iaWRpZHR5cGUiOiIiLCJfZndfM1BfVUlEIjoiIiwiZm1zX3J1bGVpZCI6IjEwMDI1LDEwMDEzLDEwMDE0LDEwMDE2LDEwMDAwLDEwMDA5LDEwMDE1LDEwMDIwLDEwMDIxLDEwMDIyLDEwMDIzIn19LCJzZXNzaW9uU3RhcnRUaW1lIjoxNzk4MTM2OTQ4OTcxLCJpc3MiOiJib290LnBsdXRvLnR2Iiwic3ViIjoicHJpOnYxOnBsdXRvOmRldmljZXM6RlI6WW1FNVl6UTFNelF0T1RrMk55MDBNR1ZrTFRoaFpHUXRaalJqTWpNNU1qSTBNR1V4IiwiYXVkIjoiKi5wbHV0by50diIsImV4cCI6MTc5ODIyMzM0OSwiaWF0IjoxNzk4MTM2OTQ5LCJqdGkiOiJlZjRiNzRiMi01NzE5LTQzNmEtODk2My05ZTQ1MzMxYTVmZDIifQ.E3_MnAKuqPT2F84oSIbha61EgjB7nBbM-pLp2FjueUM&includeExtendedEvents=true",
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
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/68bb162bb3900870ec364cbe/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6IjdhNDlmMGI2LTkyYmEtNDgyYi05MDIwLTJiMmMzZjg1ODcyOCIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiI2MTIzNDY5OS1mZmUwLTExZjEtYWE0Yy0wNjQxODdiMjg4MDMiLCJjbGllbnRJUCI6IjE4NS4yMzYuMjAwLjE3MiIsImNpdHkiOiJMb3MgQW5nZWxlcyIsInBvc3RhbENvZGUiOiI5MDAxMSIsImNvdW50cnkiOiJVUyIsImRtYSI6ODAzLCJhY3RpdmVSZWdpb24iOiJVUyIsImRldmljZUxhdCI6MzQuMDA5OTk4MzIxNTMzMiwiZGV2aWNlTG9uIjotMTE4LjI2MDAwMjEzNjIzMDQ3LCJwcmVmZXJyZWRMYW5ndWFnZSI6ImVuIiwiZGV2aWNlVHlwZSI6IndlYiIsImRldmljZVZlcnNpb24iOiIxMjIuMC4wIiwiZGV2aWNlTWFrZSI6ImNocm9tZSIsImRldmljZU1vZGVsIjoid2ViIiwiYXBwTmFtZSI6IndlYiIsImFwcFZlcnNpb24iOiI5LjIwLjAtODkyNTgyOTAyNjQ4Mzg1MTVlMjY0ZjViMDUxYjdjMTYwMmE1ODQ4MiIsImNsaWVudElEIjoiMzgyZDczNTctMjZmYS00ZDY3LWFkNmQtMThkMWVmNzNkMjNjIiwiY21BdWRpZW5jZUlEIjoiIiwiaXNDbGllbnRETlQiOmZhbHNlLCJ1c2VySUQiOiIiLCJsb2dMZXZlbCI6IkRFRkFVTFQiLCJ0aW1lWm9uZSI6IkFtZXJpY2EvTG9zX0FuZ2VsZXMiLCJzZXJ2ZXJTaWRlQWRzIjpmYWxzZSwiZTJlQmVhY29ucyI6ZmFsc2UsImZlYXR1cmVzIjp7ImFkTG9hZCI6eyJjb2hvcnQiOiIifSwibXVsdGlBdWRpbyI6eyJlbmFibGVkIjp0cnVlfSwibXVsdGlQb2RBZHMiOnsiY29ob3J0IjoiIiwiZW5hYmxlZCI6dHJ1ZX0sInNlYXJjaEFQSSI6eyJxdWVyeVZlcnNpb24iOiJoeWJyaWQifSwic3RpdGNoZXJBZFNlc3Npb25FdmVudCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJEYXNoTmciOnsiaml0UGFjayI6InJlcGFja0ppdCxkZWNyeXB0In0sInN0aXRjaGVySGxzTmciOnsiZGVtdXhlZEF1ZGlvIjoiaml0In0sInN0aXRjaGVySGxzTmdWbGwiOnsiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVySGxzTmdWb2QiOnsiZW5hYmxlZCI6dHJ1ZX19LCJmbXNQYXJhbXMiOnsiZndWY0lEMiI6IjM4MmQ3MzU3LTI2ZmEtNGQ2Ny1hZDZkLTE4ZDFlZjczZDIzYyIsImZ3VmNJRDJDb3BwYSI6IjM4MmQ3MzU3LTI2ZmEtNGQ2Ny1hZDZkLTE4ZDFlZjczZDIzYyIsImN1c3RvbVBhcmFtcyI6eyJmbXNfbGl2ZXJhbXBfaWRsIjoiIiwiZm1zX2VtYWlsaGFzaCI6IiIsImZtc19zdWJzY3JpYmVyaWQiOiIiLCJmbXNfaWZhIjoiIiwiZm1zX2lkZnYiOiIiLCJmbXNfdXNlcmlkIjoiMzgyZDczNTctMjZmYS00ZDY3LWFkNmQtMThkMWVmNzNkMjNjIiwiZm1zX3ZjaWQydHlwZSI6InVzZXJpZCIsImZtc19yYW1wX2lkIjoiIiwiZm1zX2hoX3JhbXBfaWQiOiIiLCJmbXNfYmlkaWR0eXBlIjoiIiwiX2Z3XzNQX1VJRCI6IiIsImZtc19ydWxlaWQiOiIxMDAwMCwxMDAwOSJ9fSwic2Vzc2lvblN0YXJ0VGltZSI6MTc5ODE0NzQ1OTI2NSwiaXNzIjoiYm9vdC5wbHV0by50diIsInN1YiI6InByaTp2MTpwbHV0bzpkZXZpY2VzOlVTOk16Z3laRGN6TlRjdE1qWm1ZUzAwWkRZM0xXRmtObVF0TVRoa01XVm1Oek5rTWpOaiIsImF1ZCI6IioucGx1dG8udHYiLCJleHAiOjE3OTgyMzM4NTksImlhdCI6MTc5ODE0NzQ1OSwianRpIjoiNjc3YWM4YTEtYjcxZi00Mzg5LTg4ZjItN2I1YTBmZTBiYmFkIn0.sI0AgidqaC-ViCcY-8dSlDyaGzVYmTtiirkuHWGAHAk&includeExtendedEvents=true",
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
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/691b023a7613e09a8b209539/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6IjdhNDlmMGI2LTkyYmEtNDgyYi05MDIwLTJiMmMzZjg1ODcyOCIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiIwYmI0MmI1NC1mZmZhLTExZjEtYjMwOS00NmM0MDI3MmMzZDMiLCJjbGllbnRJUCI6IjE5Mi4yMDYuMTUxLjEzMSIsImNpdHkiOiJUb3JvbnRvIiwicG9zdGFsQ29kZSI6Im01diAwczgiLCJjb3VudHJ5IjoiQ0EiLCJkbWEiOjAsImFjdGl2ZVJlZ2lvbiI6IkNBIiwiZGV2aWNlTGF0Ijo0My42NTAwMDE1MjU4Nzg5MDYsImRldmljZUxvbiI6LTc5LjM3OTk5NzI1MzQxNzk3LCJwcmVmZXJyZWRMYW5ndWFnZSI6ImVuIiwiZGV2aWNlVHlwZSI6IndlYiIsImRldmljZVZlcnNpb24iOiIxMjIuMC4wIiwiZGV2aWNlTWFrZSI6ImNocm9tZSIsImRldmljZU1vZGVsIjoid2ViIiwiYXBwTmFtZSI6IndlYiIsImFwcFZlcnNpb24iOiI5LjIwLjAtODkyNTgyOTAyNjQ4Mzg1MTVlMjY0ZjViMDUxYjdjMTYwMmE1ODQ4MiIsImNsaWVudElEIjoiZjI4ZDVlNGMtNThhNi00YzI3LWJiMzMtYmQ0MTgyNWU0OWU5IiwiY21BdWRpZW5jZUlEIjoiIiwiaXNDbGllbnRETlQiOmZhbHNlLCJ1c2VySUQiOiIiLCJsb2dMZXZlbCI6IkRFRkFVTFQiLCJ0aW1lWm9uZSI6IkFtZXJpY2EvVG9yb250byIsInNlcnZlclNpZGVBZHMiOmZhbHNlLCJlMmVCZWFjb25zIjpmYWxzZSwiZmVhdHVyZXMiOnsibXVsdGlQb2RBZHMiOnsiY29ob3J0IjoiIiwiZW5hYmxlZCI6dHJ1ZX0sInNlYXJjaEFQSSI6eyJxdWVyeVZlcnNpb24iOiJoeWJyaWQifSwic3RpdGNoZXJBZFNlc3Npb25FdmVudCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJEYXNoTmciOnsiaml0UGFjayI6InJlcGFja0ppdCxkZWNyeXB0In0sInN0aXRjaGVySGxzTmciOnsiZGVtdXhlZEF1ZGlvIjoiaml0In0sInN0aXRjaGVySGxzTmdWbGwiOnsiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVySGxzTmdWb2QiOnsiZW5hYmxlZCI6dHJ1ZX19LCJmbXNQYXJhbXMiOnsiZndWY0lEMiI6ImYyOGQ1ZTRjLTU4YTYtNGMyNy1iYjMzLWJkNDE4MjVlNDllOSIsImZ3VmNJRDJDb3BwYSI6ImYyOGQ1ZTRjLTU4YTYtNGMyNy1iYjMzLWJkNDE4MjVlNDllOSIsImN1c3RvbVBhcmFtcyI6eyJmbXNfbGl2ZXJhbXBfaWRsIjoiIiwiZm1zX2VtYWlsaGFzaCI6IiIsImZtc19zdWJzY3JpYmVyaWQiOiIiLCJmbXNfaWZhIjoiIiwiZm1zX2lkZnYiOiIiLCJmbXNfdXNlcmlkIjoiZjI4ZDVlNGMtNThhNi00YzI3LWJiMzMtYmQ0MTgyNWU0OWU5IiwiZm1zX3ZjaWQydHlwZSI6InVzZXJpZCIsImZtc19yYW1wX2lkIjoiIiwiZm1zX2hoX3JhbXBfaWQiOiIiLCJmbXNfYmlkaWR0eXBlIjoiMTA0NSwxMDM1LDEwMTUiLCJfZndfM1BfVUlEIjoiSURMOkFub08ycjluenNieFpOWDh3QjBJZjRYVVBMVktfbzZXakR4N0N6QW1JZ1hPWjVUMjVFZERWRFEyMXJ5Xzdpck5WSDFYcnBQM1hFd2dtVm91MV9YVnJZa3pwWWZfN2xBMExLcTBIbzJ1QWxjY01Ha3hOU2I1cWF1dXNvLUhIbUdhenVoSS1GTjdfaTdaU25zbFVMMHZ0OElQeGJZMUpkSUlLRWVYTWM2V1ZMb1kyYWZzZmQzYWVaQmFNTHg1OTdYZzQ5ZWVBMUZKTmF3NzhGbVY0NnM0Q0t0QXJnSE5UUVotWnlDamhpM0RDY0xpTERKSTQxWlcwRUV4NS1NRGI4OXN6UFNCSTJadDJvYm5mMnlndEJuSThZUzRudkFwTHBLdEpNMXBmbHNqdENKQlpWaVVPTXFEalNMUG01UEl1RUgxNl9LR0VTQ0xYQUF0RlRrV2ZiUERhTkpIVFRwSVNGblRqbFVyMnJBU3pBLGNvbm5lY3RpZDpUV1pTVXphZlN3clYweVFMV2xRbnhxcHN1MlRsN0toV2JWQXdGSTlBVGpyclNzdWxmY2VERXZ6cC1jbjVzcXZKazU5d0gwanJYSHJfVExBbUw5WlNXdyxVSUQyOkE0QUFBRk0ycE95OGdaWFN0azRkZW5oSFI3U1plOUpVc3JwZGpLd29WVGo2ZVd0QkNTVUNBS1hTX25pdEliZkZ0djl6LVcyZExhMkNIRFpSQWFTdmNocXlHWHBsc0lnSGJmYmZXNWRkcXdYTVZCQWV4NERKSkU4ZFNsbGxHZmpTQk1vYzdKQXlJNHBrSGdRM09tWTRNSGhaR3hoR0E3QW83UGlVazhaNmdZQzQ1a2RIMGxRMW9XSUlMSVVURVd5bDMycXdqZjNvVHYyaTR5M2ZHTDh6aEJ0Wjd3IiwiZm1zX3J1bGVpZCI6IjEwMDAwLDEwMDA5In19LCJzZXNzaW9uU3RhcnRUaW1lIjoxNzk4MTU4NDgyODQ1LCJpc3MiOiJib290LnBsdXRvLnR2Iiwic3ViIjoicHJpOnYxOnBsdXRvOmRldmljZXM6Q0E6WmpJNFpEVmxOR010TlRoaE5pMDBZekkzTFdKaU16TXRZbVEwTVRneU5XVTBPV1U1IiwiYXVkIjoiKi5wbHV0by50diIsImV4cCI6MTc5ODI0NDg4MiwiaWF0IjoxNzk4MTU4NDgyLCJqdGkiOiI3MWQ1ZGY3MS1mMTk0LTRkNTUtOGQxYy02NTNlMDJjYTVmMTAifQ.rjUtckQv3TU0eZRMF4NAJRC-IJKGLqnS4EuDZGB_24Y&includeExtendedEvents=true",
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
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/69a164f76c0414a7ec68de54/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6IjdhNDlmMGI2LTkyYmEtNDgyYi05MDIwLTJiMmMzZjg1ODcyOCIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiJmMzZlMjk2YS1mZmUwLTExZjEtYWMzYy05ZTcyMWRiZmQyZmIiLCJjbGllbnRJUCI6IjE4NS42LjguMiIsImNpdHkiOiJTdG9ja2hvbG0iLCJwb3N0YWxDb2RlIjoiMTExIDQ0IiwiY291bnRyeSI6IlNFIiwiZG1hIjowLCJhY3RpdmVSZWdpb24iOiJTRSIsImRldmljZUxhdCI6NTkuMzMwMDAxODMxMDU0NjksImRldmljZUxvbiI6MTguMDY5OTk5Njk0ODI0MjIsInByZWZlcnJlZExhbmd1YWdlIjoiZW4iLCJkZXZpY2VUeXBlIjoid2ViIiwiZGV2aWNlVmVyc2lvbiI6IjEyMi4wLjAiLCJkZXZpY2VNYWtlIjoiY2hyb21lIiwiZGV2aWNlTW9kZWwiOiJ3ZWIiLCJhcHBOYW1lIjoid2ViIiwiYXBwVmVyc2lvbiI6IjkuMjAuMC04OTI1ODI5MDI2NDgzODUxNWUyNjRmNWIwNTFiN2MxNjAyYTU4NDgyIiwiY2xpZW50SUQiOiI1ZTk4YzFiNS03YWMzLTQ0MTgtODU4YS1lN2E0NWFlOWFmNzYiLCJjbUF1ZGllbmNlSUQiOiIiLCJpc0NsaWVudEROVCI6ZmFsc2UsInVzZXJJRCI6IiIsImxvZ0xldmVsIjoiREVGQVVMVCIsInRpbWVab25lIjoiRXVyb3BlL1N0b2NraG9sbSIsInNlcnZlclNpZGVBZHMiOmZhbHNlLCJlMmVCZWFjb25zIjpmYWxzZSwiZmVhdHVyZXMiOnsibXVsdGlQb2RBZHMiOnsiY29ob3J0IjoiIiwiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVyQWRTZXNzaW9uRXZlbnQiOnsiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVyRGFzaE5nIjp7ImppdFBhY2siOiJyZXBhY2tKaXQsZGVjcnlwdCJ9LCJzdGl0Y2hlckhsc05nIjp7ImRlbXV4ZWRBdWRpbyI6ImppdCJ9LCJzdGl0Y2hlckhsc05nVmxsIjp7ImVuYWJsZWQiOnRydWV9LCJzdGl0Y2hlckhsc05nVm9kIjp7ImVuYWJsZWQiOnRydWV9fSwiZm1zUGFyYW1zIjp7ImZ3VmNJRDIiOiI1ZTk4YzFiNS03YWMzLTQ0MTgtODU4YS1lN2E0NWFlOWFmNzYiLCJmd1ZjSUQyQ29wcGEiOiI1ZTk4YzFiNS03YWMzLTQ0MTgtODU4YS1lN2E0NWFlOWFmNzYiLCJjdXN0b21QYXJhbXMiOnsiZm1zX2xpdmVyYW1wX2lkbCI6IiIsImZtc19lbWFpbGhhc2giOiIiLCJmbXNfc3Vic2NyaWJlcmlkIjoiIiwiZm1zX2lmYSI6IiIsImZtc19pZGZ2IjoiIiwiZm1zX3VzZXJpZCI6IjVlOThjMWI1LTdhYzMtNDQxOC04NThhLWU3YTQ1YWU5YWY3NiIsImZtc192Y2lkMnR5cGUiOiJ1c2VyaWQiLCJmbXNfcmFtcF9pZCI6IiIsImZtc19oaF9yYW1wX2lkIjoiIiwiZm1zX2JpZGlkdHlwZSI6IiIsIl9md18zUF9VSUQiOiIiLCJmbXNfcnVsZWlkIjoiMTAwMjUsMTAwMDksMTAwMTMsMTAwMTUsMTAwMjEsMTAwMjIsMTAwMDAsMTAwMTQsMTAwMTYsMTAwMjAsMTAwMjMifX0sInNlc3Npb25TdGFydFRpbWUiOjE3OTgxNDc3MDQ3MDMsImlzcyI6ImJvb3QucGx1dG8udHYiLCJzdWIiOiJwcmk6djE6cGx1dG86ZGV2aWNlczpTRTpOV1U1T0dNeFlqVXROMkZqTXkwME5ERTRMVGcxT0dFdFpUZGhORFZoWlRsaFpqYzIiLCJhdWQiOiIqLnBsdXRvLnR2IiwiZXhwIjoxNzk4MjM0MTA0LCJpYXQiOjE3OTgxNDc3MDQsImp0aSI6IjY2ODJiNTZiLWRkMzktNDdiNS1hNmRkLTAxNmNkYWY5MDBjOCJ9._5qOISwxPxC4uRIIvkCr0H9N0vYxPlkqsLBJfMiLbT8&includeExtendedEvents=true",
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
        "url": "https://ipv4.pluto.tv/api/tn/video/playout/v2/stitch/hls/channel/69dd5d7bfcb9bf5e3063cb16/master.m3u8?jwt=eyJhbGciOiJIUzI1NiIsImtpZCI6IjdhNDlmMGI2LTkyYmEtNDgyYi05MDIwLTJiMmMzZjg1ODcyOCIsInR5cCI6IkpXVCJ9.eyJzZXNzaW9uSUQiOiJkMzI0MjI4NC0wMDEyLTExZjItOGQzZi01ZTQyZTUwMGRiOTMiLCJjbGllbnRJUCI6IjE5Mi4yMDYuMTUxLjEzMSIsImNpdHkiOiJUb3JvbnRvIiwicG9zdGFsQ29kZSI6Im01diAwczgiLCJjb3VudHJ5IjoiQ0EiLCJkbWEiOjAsImFjdGl2ZVJlZ2lvbiI6IkNBIiwiZGV2aWNlTGF0Ijo0My42NTAwMDE1MjU4Nzg5MDYsImRldmljZUxvbiI6LTc5LjM3OTk5NzI1MzQxNzk3LCJwcmVmZXJyZWRMYW5ndWFnZSI6ImVuIiwiZGV2aWNlVHlwZSI6IndlYiIsImRldmljZVZlcnNpb24iOiIxMjIuMC4wIiwiZGV2aWNlTWFrZSI6ImNocm9tZSIsImRldmljZU1vZGVsIjoid2ViIiwiYXBwTmFtZSI6IndlYiIsImFwcFZlcnNpb24iOiI5LjIwLjAtODkyNTgyOTAyNjQ4Mzg1MTVlMjY0ZjViMDUxYjdjMTYwMmE1ODQ4MiIsImNsaWVudElEIjoiYWE5YWI4YmItYmI1NS00NjczLWJjM2ItZmNkOWExZDE1ZmY1IiwiY21BdWRpZW5jZUlEIjoiIiwiaXNDbGllbnRETlQiOmZhbHNlLCJ1c2VySUQiOiIiLCJsb2dMZXZlbCI6IkRFRkFVTFQiLCJ0aW1lWm9uZSI6IkFtZXJpY2EvVG9yb250byIsInNlcnZlclNpZGVBZHMiOmZhbHNlLCJlMmVCZWFjb25zIjpmYWxzZSwiZmVhdHVyZXMiOnsibXVsdGlQb2RBZHMiOnsiY29ob3J0IjoiIiwiZW5hYmxlZCI6dHJ1ZX0sInNlYXJjaEFQSSI6eyJxdWVyeVZlcnNpb24iOiJoeWJyaWQifSwic3RpdGNoZXJBZFNlc3Npb25FdmVudCI6eyJlbmFibGVkIjp0cnVlfSwic3RpdGNoZXJEYXNoTmciOnsiaml0UGFjayI6InJlcGFja0ppdCxkZWNyeXB0In0sInN0aXRjaGVySGxzTmciOnsiZGVtdXhlZEF1ZGlvIjoiaml0In0sInN0aXRjaGVySGxzTmdWbGwiOnsiZW5hYmxlZCI6dHJ1ZX0sInN0aXRjaGVySGxzTmdWb2QiOnsiZW5hYmxlZCI6dHJ1ZX19LCJmbXNQYXJhbXMiOnsiZndWY0lEMiI6ImFhOWFiOGJiLWJiNTUtNDY3My1iYzNiLWZjZDlhMWQxNWZmNSIsImZ3VmNJRDJDb3BwYSI6ImFhOWFiOGJiLWJiNTUtNDY3My1iYzNiLWZjZDlhMWQxNWZmNSIsImN1c3RvbVBhcmFtcyI6eyJmbXNfbGl2ZXJhbXBfaWRsIjoiIiwiZm1zX2VtYWlsaGFzaCI6IiIsImZtc19zdWJzY3JpYmVyaWQiOiIiLCJmbXNfaWZhIjoiIiwiZm1zX2lkZnYiOiIiLCJmbXNfdXNlcmlkIjoiYWE5YWI4YmItYmI1NS00NjczLWJjM2ItZmNkOWExZDE1ZmY1IiwiZm1zX3ZjaWQydHlwZSI6InVzZXJpZCIsImZtc19yYW1wX2lkIjoiIiwiZm1zX2hoX3JhbXBfaWQiOiIiLCJmbXNfYmlkaWR0eXBlIjoiMTA0NSwxMDM1LDEwMTUiLCJfZndfM1BfVUlEIjoiSURMOkFub08ycjluenNieFpOWDh3QjBJZjRYVVBMVktfbzZXakR4N0N6QW1JZ1hPWjVUMjVFZERWRFEyMXJ5Xzdpck5WSDFYcnBQM1hFd2dtVm91MV9YVnJZa3pwWWZfN2xBMExLcTBIbzJ1QWxjY01Ha3hOU2I1cWF1dXNvLUhIbUdhenVoSS1GTjdfaTdaU25zbFVMMHZ0OElQeGJZMUpkSUlLRWVYTWM2V1ZMb1kyYWZzZmQzYWVaQmFNTHg1OTdYZzQ5ZWVBMUZKTmF3NzhGbVY0NnM0Q0t0QXJnSE5UUVotWnlDamhpM0RDY0xpTERKSTQxWlcwRUV4NS1NRGI4OXN6UFNCSTJadDJvYm5mMnlndEJuSThZUzRudkFwTHBLdEpNMXBmbHNqdENKQlpWaVVPTXFEalNMUG01UEl1RUgxNl9LR0VTQ0xYQUF0RlRrV2ZiUERhTkpIVFRwSVNGblRqbFVyMnJBU3pBLGNvbm5lY3RpZDpUV1pTVXphZlN3clYweVFMV2xRbnhxcHN1MlRsN0toV2JWQXdGSTlBVGpyclNzdWxmY2VERXZ6cC1jbjVzcXZKazU5d0gwanJYSHJfVExBbUw5WlNXdyxVSUQyOkE0QUFBRk0ycE95OGdaWFN0azRkZW5oSFI3U1plOUpVc3JwZGpLd29WVGo2ZVd0QkNTVUNBS1hTX25pdEliZkZ0djl6LVcyZExhMkNIRFpSQWFTdmNocXlHWHBsc0lnSGJmYmZXNWRkcXdYTVZCQWV4NERKSkU4ZFNsbGxHZmpTQk1vYzdKQXlJNHBrSGdRM09tWTRNSGhaR3hoR0E3QW83UGlVazhaNmdZQzQ1a2RIMGxRMW9XSUlMSVVURVd5bDMycXdqZjNvVHYyaTR5M2ZHTDh6aEJ0Wjd3IiwiZm1zX3J1bGVpZCI6IjEwMDAwLDEwMDA5In19LCJzZXNzaW9uU3RhcnRUaW1lIjoxNzk4MTY5MTI1MzY3LCJpc3MiOiJib290LnBsdXRvLnR2Iiwic3ViIjoicHJpOnYxOnBsdXRvOmRldmljZXM6Q0E6WVdFNVlXSTRZbUl0WW1JMU5TMDBOamN6TFdKak0ySXRabU5rT1dFeFpERTFabVkxIiwiYXVkIjoiKi5wbHV0by50diIsImV4cCI6MTc5ODI1NTUyNSwiaWF0IjoxNzk4MTY5MTI1LCJqdGkiOiJiYjhjMmFjYy05ODNmLTQ5NTUtYjJmZS1iZDNmYTU0ZjRiNGEifQ.MUikOaY5zlQhN2sfxWoCvCNZjaP_-wlB-XoLtJAk7IU&includeExtendedEvents=true",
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
    "score": 30.25,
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
    "score": 30.22,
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
        "url": "https://dai.google.com/linear/hls/pa/event/f4TrySe8SoiGF8Lu3EIq1g/stream/88b51d7c-98ef-4754-acd0-567da8a7a1c9:CHS/master.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://raw.githubusercontent.com/iptv-org/iptv/master/streams/bd.m3u",
    "verified_count": 2,
    "score": 53.06,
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
    "score": 83.19,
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
    "score": 33.25,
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
    "score": 33.3,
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
    "score": 27.73,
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
