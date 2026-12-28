"""
Auto-Synthesized OTT & IPTV Scraper Module
Generated automatically by script_analyzer_builder.py (V2.5)
"""
from __future__ import annotations
from typing import Any, Dict, List

SYNTHESIZED_VERIFIED_ENDPOINTS: List[str] = [
    "http://103.110.236.141:8080/hls/erodekrishnatv/index.m3u8",
    "http://103.175.73.12:8080/live/13/13_0.m3u8",
    "http://103.175.73.12:8080/live/143/143_0.m3u8",
    "http://103.175.73.12:8080/live/15/15_0.m3u8",
    "http://103.175.73.12:8080/live/151/151_0.m3u8",
    "http://103.175.73.12:8080/live/155/155_0.m3u8",
    "http://103.175.73.12:8080/live/157/157_0.m3u8",
    "http://103.175.73.12:8080/live/158/158_0.m3u8",
    "http://103.175.73.12:8080/live/159/159_0.m3u8",
    "http://103.175.73.12:8080/live/18/18_0.m3u8",
    "http://103.175.73.12:8080/live/19/19_0.m3u8",
    "http://103.175.73.12:8080/live/197/197_0.m3u8",
    "http://103.175.73.12:8080/live/198/198_0.m3u8",
    "http://103.175.73.12:8080/live/23/23_0.m3u8",
    "http://103.175.73.12:8080/live/237/237_0.m3u8",
    "http://103.175.73.12:8080/live/25/25_0.m3u8",
    "http://103.175.73.12:8080/live/256/256_0.m3u8",
    "http://103.175.73.12:8080/live/257/257_0.m3u8",
    "http://103.175.73.12:8080/live/270/270_0.m3u8",
    "http://103.175.73.12:8080/live/271/271_0.m3u8",
    "http://103.175.73.12:8080/live/274/274_0.m3u8",
    "http://103.175.73.12:8080/live/29/29_0.m3u8",
    "http://103.175.73.12:8080/live/318/318_0.m3u8",
    "http://103.175.73.12:8080/live/345/345_0.m3u8",
    "http://103.175.73.12:8080/live/378/378_0.m3u8",
    "http://103.175.73.12:8080/live/379/379_0.m3u8",
    "http://103.175.73.12:8080/live/44/44_0.m3u8",
    "http://103.175.73.12:8080/live/51/51_0.m3u8",
    "http://103.175.73.12:8080/live/52/52_0.m3u8",
    "http://103.175.73.12:8080/live/607/607_0.m3u8",
    "http://103.175.73.12:8080/live/664/664_0.m3u8",
    "http://103.182.83.246/hls/snbcinema.m3u8",
    "http://103.190.133.68:1935/news21live/live/chunklist_w54225199.m3u8",
    "http://d1msejlow1t3l4.cloudfront.net/fta/ayushtv/playlist.m3u8",
    "https://d1fodel5fjpe8b.cloudfront.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/pb-68r9vf9490xt2/master.m3u8?ads.ads_cdn=cf&ads.cdn=cf",
    "https://d1j2u714xk898n.cloudfront.net/scheduler/scheduleMaster/145.m3u8",
    "https://d1msejlow1t3l4.cloudfront.net/fta/News1st/playlist.m3u8",
    "https://d1msejlow1t3l4.cloudfront.net/fta/dishatv/playlist.m3u8",
    "https://d1msejlow1t3l4.cloudfront.net/fta/indiavoice/playlist.m3u8",
    "https://d1msejlow1t3l4.cloudfront.net/fta/jaimaharashtra/playlist.m3u8",
    "https://d1msejlow1t3l4.cloudfront.net/fta/jantv/playlist.m3u8",
    "https://d1msejlow1t3l4.cloudfront.net/fta/mantavya/playlist.m3u8",
    "https://d1msejlow1t3l4.cloudfront.net/fta/pasand/playlist.m3u8",
    "https://d1msejlow1t3l4.cloudfront.net/fta/subhartitv/playlist.m3u8",
    "https://d1msejlow1t3l4.cloudfront.net/fta/swarajexpresssmbc/playlist.m3u8",
    "https://d1qkhu31k9gfli.cloudfront.net/v1/a801314f85894ba289029d23aae579a7/airt16KSW.m3u8",
    "https://d1qqzrxc7kpb0u.cloudfront.net/v1/50e3ae620bd6496cb3ac4294c877c36a/airtTA6RA.m3u8",
    "https://d1rc86nwwc9fag.cloudfront.net/260723/smil:colorssuper1.smil/playlist.m3u8?hdnts=st=1735898689~exp=1835898688~acl=*~hmac=f5fe24724fe05481e3841f9eb5ab8efdee0a3dd83645ae9dcf45703f525bab7b",
    "https://d1rc86nwwc9fag.cloudfront.net/260723/smil:rishteycineplexukdev.smil/chunklist_b1928000.m3u8",
    "https://d1y1fq5zo7b6pt.cloudfront.net/v1/master/071c0467fcd02420cdf0d8a1ca3524b96c27a151/hkmusic/HKTV/HKMusic/playlist.m3u8",
    "https://d1z9okhs5q5o80.cloudfront.net/e8903f8e970841deb594cc7c7f11bc8a/etv6N316.m3u8",
    "https://d2dgecfolnmfcv.cloudfront.net/v1/master/9d43eacaed199f8d5883927e7aef514a8a08e108/ETV_LIFE_H264-5_cloud_in/index.m3u8",
    "https://d2dsoyvkr33m05.cloudfront.net/index_5.m3u8",
    "https://d2e1asnsl7br7b.cloudfront.net/7782e205e72f43aeb4a48ec97f66ebbe/index_5.m3u8",
    "https://d2g1vdc6ozl2o8.cloudfront.net/out/v1/0a0dc7d7911b4fddbb4dfc963fdd4b9e/index.m3u8",
    "https://d2l4ar6y3mrs4k.cloudfront.net/live-streaming/ananda-livetv/master.m3u8",
    "https://d2l4ar6y3mrs4k.cloudfront.net/live-streaming/asmita-livetv/master.m3u8",
    "https://d2l4ar6y3mrs4k.cloudfront.net/live-streaming/ganga-livetv/master.m3u8",
    "https://d2lk5u59tns74c.cloudfront.net/out/v1/29c92e0bef954a6d9b0908d1be29c1f0/index.m3u8",
    "https://d2lk5u59tns74c.cloudfront.net/out/v1/500a6b45f5ae41dda445d912b59eaa09/index.m3u8",
    "https://d2lk5u59tns74c.cloudfront.net/out/v1/8b75afc6576f450e8f554b6c877681d2/index.m3u8",
    "https://d2lk5u59tns74c.cloudfront.net/out/v1/bc57af15b4df4200af5fa4c1d6ab0a72/index.m3u8",
    "https://d2lk5u59tns74c.cloudfront.net/out/v1/d4435039c7d1433d9b9d0b6cdc9dd4ff/index.m3u8",
    "https://d2lk5u59tns74c.cloudfront.net/out/v1/e4182054dce340da9e0ff38b6b3658a4/index.m3u8",
    "https://d2lk5u59tns74c.cloudfront.net/out/v1/f913cf893c594f73b114216e74a2efbc/index.m3u8",
    "https://d2lk5u59tns74c.cloudfront.net/out/v1/ffc601b3dc8d41c5b09115702538d75a/index.m3u8",
    "https://d2lk5u59tns74c.cloudfront.net/out/v1/fff8f20221d5456e8922e689d71dedc3/index.m3u8",
    "https://d2o3r1shda7xvv.cloudfront.net/index_5.m3u8",
    "https://d34z4embz0hjf6.cloudfront.net/out/v1/d55b3323a9f142638f897378f0b526fe/index.m3u8",
    "https://d393sxaxig6bax.cloudfront.net/out/v1/589cf2cf44bf42bb941e817a2240d62e/index.m3u8",
    "https://d3arbp6l7f096k.cloudfront.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/pb-gv6wgpbb4mgwk/playlist.m3u8?ads.ads_cdn=cf&ads.app_domain=APP_DOMAIN&ads.cdn=cf",
    "https://d3c7vdfq3tyeyw.cloudfront.net/v1/master/071c0467fcd02420cdf0d8a1ca3524b96c27a151/rusk_media/v1/channel/ruskmedia/germane.m3u8",
    "https://d3gnyty2vddhsg.cloudfront.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/pb-ytipwjqub3kf8/TMC2_IN.m3u8?ads.ads_cdn=cf&ads.cdn=cf",
    "https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/3e22a9c278db4e3eb779afd42e41b0a6/index.m3u8",
    "https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/4f81bc8d13dd49b484da35988abb8729/index.m3u8",
    "https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/52b998e9510d41c29ad2ceca8ea3d849/index.m3u8",
    "https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/6cd2f649739a45ca9de1daf81cc7d0f2/index.m3u8",
    "https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/6e14bac6d0384e129521a4d005188bfb/index.m3u8",
    "https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/7ff57cc9046b4c188b51a0d506f36e7f/index_3.m3u8",
    "https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/afd2e335b0ba40eb9bdf1096118c6ede/index.m3u8",
    "https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/b17adfe543354fdd8d189b110617cddd/index.m3u8",
    "https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/da821c24a59d4e57960497aeaca8fb33/index.m3u8",
    "https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/e8c3741f8c154d3185831f4e31777fb2/index.m3u8",
    "https://d4ddgdmj1cvnm.cloudfront.net/scheduler/scheduleMaster/409.m3u8",
    "https://d7x8z4yuq42qn.cloudfront.net/index_7.m3u8",
    "https://da86m1sqpm3o0.cloudfront.net/28072023/smil:asianetmovies.smil/chunklist_b1928000.m3u8",
    "https://da86m1sqpm3o0.cloudfront.net/28072023/smil:colorskannadahd1.smil/playlist.m3u8",
    "https://da86m1sqpm3o0.cloudfront.net/28072023/smil:colorsmarathihd.smil/playlist.m3u8",
    "https://da86m1sqpm3o0.cloudfront.net/28072023/smil:colorstamilhd11.smil/playlist.m3u8",
    "https://da86m1sqpm3o0.cloudfront.net/28072023/smil:maamovies.smil/chunklist_b2628000.m3u8",
    "https://da86m1sqpm3o0.cloudfront.net/28072023/smil:starasianet.smil/chunklist_b1928000.m3u8",
    "https://da86m1sqpm3o0.cloudfront.net/28072023/smil:starjalsha.smil/chunklist_b1928000.m3u8",
    "https://da86m1sqpm3o0.cloudfront.net/28072023/smil:starmaa1.smil/chunklist_b2628000.m3u8",
    "https://da86m1sqpm3o0.cloudfront.net/28072023/smil:starpravah.smil/chunklist_b1928000.m3u8",
    "https://ddash74r36xqp.cloudfront.net/master.m3u8",
    "https://dfhsahpa45kk2.cloudfront.net/scheduler/scheduleMaster/476.m3u8",
    "https://dt4psgz92awc5.cloudfront.net/v1/master/071c0467fcd02420cdf0d8a1ca3524b96c27a151/naazara_tv/master.m3u8",
    "https://dyjmyiv3bp2ez.cloudfront.net/pub-iotv9banaen8yq/liveabr/playlist.m3u8",
    "https://iptv-org.github.io/iptv/categories/kids.m3u",
    "https://iptv-org.github.io/iptv/categories/movies.m3u",
    "https://iptv-org.github.io/iptv/categories/news.m3u",
    "https://iptv-org.github.io/iptv/categories/sports.m3u",
    "https://iptv-org.github.io/iptv/countries/bd.m3u",
    "https://iptv-org.github.io/iptv/countries/in.m3u",
    "https://iptv-org.github.io/iptv/index.m3u",
    "https://iptv-org.github.io/iptv/languages/ben.m3u",
    "https://iptv-org.github.io/iptv/languages/eng.m3u",
    "https://iptv-org.github.io/iptv/languages/hin.m3u",
    "https://raw.githubusercontent.com/Free-TV/IPTV/master/playlist.m3u8",
    "https://raw.githubusercontent.com/iptv-org/iptv/master/streams/bd.m3u",
    "https://raw.githubusercontent.com/iptv-org/iptv/master/streams/in.m3u",
]

SYNTHESIZED_ENDPOINT_DETAILS: List[Dict[str, Any]] = [
  {
    "url": "http://103.110.236.141:8080/hls/erodekrishnatv/index.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "http://103.110.236.141:8080/hls/erodekrishnatv/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "http://103.175.73.12:8080/live/13/13_0.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "http://103.175.73.12:8080/live/13/13_0.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "http://103.175.73.12:8080/live/143/143_0.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "http://103.175.73.12:8080/live/143/143_0.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "http://103.175.73.12:8080/live/15/15_0.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "http://103.175.73.12:8080/live/15/15_0.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "http://103.175.73.12:8080/live/151/151_0.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "http://103.175.73.12:8080/live/151/151_0.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "http://103.175.73.12:8080/live/155/155_0.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "http://103.175.73.12:8080/live/155/155_0.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "http://103.175.73.12:8080/live/157/157_0.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "http://103.175.73.12:8080/live/157/157_0.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "http://103.175.73.12:8080/live/158/158_0.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "http://103.175.73.12:8080/live/158/158_0.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "http://103.175.73.12:8080/live/159/159_0.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "http://103.175.73.12:8080/live/159/159_0.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "http://103.175.73.12:8080/live/18/18_0.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "http://103.175.73.12:8080/live/18/18_0.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "http://103.175.73.12:8080/live/19/19_0.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "http://103.175.73.12:8080/live/19/19_0.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "http://103.175.73.12:8080/live/197/197_0.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "http://103.175.73.12:8080/live/197/197_0.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "http://103.175.73.12:8080/live/198/198_0.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "http://103.175.73.12:8080/live/198/198_0.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "http://103.175.73.12:8080/live/23/23_0.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "http://103.175.73.12:8080/live/23/23_0.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "http://103.175.73.12:8080/live/237/237_0.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "http://103.175.73.12:8080/live/237/237_0.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "http://103.175.73.12:8080/live/25/25_0.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "http://103.175.73.12:8080/live/25/25_0.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "http://103.175.73.12:8080/live/256/256_0.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "http://103.175.73.12:8080/live/256/256_0.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "http://103.175.73.12:8080/live/257/257_0.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "http://103.175.73.12:8080/live/257/257_0.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "http://103.175.73.12:8080/live/270/270_0.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "http://103.175.73.12:8080/live/270/270_0.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "http://103.175.73.12:8080/live/271/271_0.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "http://103.175.73.12:8080/live/271/271_0.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "http://103.175.73.12:8080/live/274/274_0.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "http://103.175.73.12:8080/live/274/274_0.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "http://103.175.73.12:8080/live/29/29_0.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "http://103.175.73.12:8080/live/29/29_0.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "http://103.175.73.12:8080/live/318/318_0.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "http://103.175.73.12:8080/live/318/318_0.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "http://103.175.73.12:8080/live/345/345_0.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "http://103.175.73.12:8080/live/345/345_0.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "http://103.175.73.12:8080/live/378/378_0.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "http://103.175.73.12:8080/live/378/378_0.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "http://103.175.73.12:8080/live/379/379_0.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "http://103.175.73.12:8080/live/379/379_0.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "http://103.175.73.12:8080/live/44/44_0.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "http://103.175.73.12:8080/live/44/44_0.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "http://103.175.73.12:8080/live/51/51_0.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "http://103.175.73.12:8080/live/51/51_0.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "http://103.175.73.12:8080/live/52/52_0.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "http://103.175.73.12:8080/live/52/52_0.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "http://103.175.73.12:8080/live/607/607_0.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "http://103.175.73.12:8080/live/607/607_0.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "http://103.175.73.12:8080/live/664/664_0.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "http://103.175.73.12:8080/live/664/664_0.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "http://103.182.83.246/hls/snbcinema.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "http://103.182.83.246/hls/snbcinema.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "http://103.190.133.68:1935/news21live/live/chunklist_w54225199.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "http://103.190.133.68:1935/news21live/live/chunklist_w54225199.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "http://d1msejlow1t3l4.cloudfront.net/fta/ayushtv/playlist.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "http://d1msejlow1t3l4.cloudfront.net/fta/ayushtv/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d1fodel5fjpe8b.cloudfront.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/pb-68r9vf9490xt2/master.m3u8?ads.ads_cdn=cf&ads.cdn=cf",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://d1fodel5fjpe8b.cloudfront.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/pb-68r9vf9490xt2/master.m3u8?ads.ads_cdn=cf&ads.cdn=cf",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d1j2u714xk898n.cloudfront.net/scheduler/scheduleMaster/145.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://d1j2u714xk898n.cloudfront.net/scheduler/scheduleMaster/145.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d1msejlow1t3l4.cloudfront.net/fta/News1st/playlist.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://d1msejlow1t3l4.cloudfront.net/fta/News1st/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d1msejlow1t3l4.cloudfront.net/fta/dishatv/playlist.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://d1msejlow1t3l4.cloudfront.net/fta/dishatv/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d1msejlow1t3l4.cloudfront.net/fta/indiavoice/playlist.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://d1msejlow1t3l4.cloudfront.net/fta/indiavoice/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d1msejlow1t3l4.cloudfront.net/fta/jaimaharashtra/playlist.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://d1msejlow1t3l4.cloudfront.net/fta/jaimaharashtra/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d1msejlow1t3l4.cloudfront.net/fta/jantv/playlist.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://d1msejlow1t3l4.cloudfront.net/fta/jantv/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d1msejlow1t3l4.cloudfront.net/fta/mantavya/playlist.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://d1msejlow1t3l4.cloudfront.net/fta/mantavya/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d1msejlow1t3l4.cloudfront.net/fta/pasand/playlist.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://d1msejlow1t3l4.cloudfront.net/fta/pasand/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d1msejlow1t3l4.cloudfront.net/fta/subhartitv/playlist.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://d1msejlow1t3l4.cloudfront.net/fta/subhartitv/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d1msejlow1t3l4.cloudfront.net/fta/swarajexpresssmbc/playlist.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://d1msejlow1t3l4.cloudfront.net/fta/swarajexpresssmbc/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d1qkhu31k9gfli.cloudfront.net/v1/a801314f85894ba289029d23aae579a7/airt16KSW.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://d1qkhu31k9gfli.cloudfront.net/v1/a801314f85894ba289029d23aae579a7/airt16KSW.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d1qqzrxc7kpb0u.cloudfront.net/v1/50e3ae620bd6496cb3ac4294c877c36a/airtTA6RA.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://d1qqzrxc7kpb0u.cloudfront.net/v1/50e3ae620bd6496cb3ac4294c877c36a/airtTA6RA.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d1rc86nwwc9fag.cloudfront.net/260723/smil:colorssuper1.smil/playlist.m3u8?hdnts=st=1735898689~exp=1835898688~acl=*~hmac=f5fe24724fe05481e3841f9eb5ab8efdee0a3dd83645ae9dcf45703f525bab7b",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://d1rc86nwwc9fag.cloudfront.net/260723/smil:colorssuper1.smil/playlist.m3u8?hdnts=st=1735898689~exp=1835898688~acl=*~hmac=f5fe24724fe05481e3841f9eb5ab8efdee0a3dd83645ae9dcf45703f525bab7b",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d1rc86nwwc9fag.cloudfront.net/260723/smil:rishteycineplexukdev.smil/chunklist_b1928000.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://d1rc86nwwc9fag.cloudfront.net/260723/smil:rishteycineplexukdev.smil/chunklist_b1928000.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d1y1fq5zo7b6pt.cloudfront.net/v1/master/071c0467fcd02420cdf0d8a1ca3524b96c27a151/hkmusic/HKTV/HKMusic/playlist.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://d1y1fq5zo7b6pt.cloudfront.net/v1/master/071c0467fcd02420cdf0d8a1ca3524b96c27a151/hkmusic/HKTV/HKMusic/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d1z9okhs5q5o80.cloudfront.net/e8903f8e970841deb594cc7c7f11bc8a/etv6N316.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://d1z9okhs5q5o80.cloudfront.net/e8903f8e970841deb594cc7c7f11bc8a/etv6N316.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d2dgecfolnmfcv.cloudfront.net/v1/master/9d43eacaed199f8d5883927e7aef514a8a08e108/ETV_LIFE_H264-5_cloud_in/index.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://d2dgecfolnmfcv.cloudfront.net/v1/master/9d43eacaed199f8d5883927e7aef514a8a08e108/ETV_LIFE_H264-5_cloud_in/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d2dsoyvkr33m05.cloudfront.net/index_5.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://d2dsoyvkr33m05.cloudfront.net/index_5.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d2e1asnsl7br7b.cloudfront.net/7782e205e72f43aeb4a48ec97f66ebbe/index_5.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://d2e1asnsl7br7b.cloudfront.net/7782e205e72f43aeb4a48ec97f66ebbe/index_5.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d2g1vdc6ozl2o8.cloudfront.net/out/v1/0a0dc7d7911b4fddbb4dfc963fdd4b9e/index.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://d2g1vdc6ozl2o8.cloudfront.net/out/v1/0a0dc7d7911b4fddbb4dfc963fdd4b9e/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d2l4ar6y3mrs4k.cloudfront.net/live-streaming/ananda-livetv/master.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://d2l4ar6y3mrs4k.cloudfront.net/live-streaming/ananda-livetv/master.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d2l4ar6y3mrs4k.cloudfront.net/live-streaming/asmita-livetv/master.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://d2l4ar6y3mrs4k.cloudfront.net/live-streaming/asmita-livetv/master.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d2l4ar6y3mrs4k.cloudfront.net/live-streaming/ganga-livetv/master.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://d2l4ar6y3mrs4k.cloudfront.net/live-streaming/ganga-livetv/master.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d2lk5u59tns74c.cloudfront.net/out/v1/29c92e0bef954a6d9b0908d1be29c1f0/index.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://d2lk5u59tns74c.cloudfront.net/out/v1/29c92e0bef954a6d9b0908d1be29c1f0/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d2lk5u59tns74c.cloudfront.net/out/v1/500a6b45f5ae41dda445d912b59eaa09/index.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://d2lk5u59tns74c.cloudfront.net/out/v1/500a6b45f5ae41dda445d912b59eaa09/index.m3u8",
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
    "url": "https://d2lk5u59tns74c.cloudfront.net/out/v1/bc57af15b4df4200af5fa4c1d6ab0a72/index.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://d2lk5u59tns74c.cloudfront.net/out/v1/bc57af15b4df4200af5fa4c1d6ab0a72/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d2lk5u59tns74c.cloudfront.net/out/v1/d4435039c7d1433d9b9d0b6cdc9dd4ff/index.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://d2lk5u59tns74c.cloudfront.net/out/v1/d4435039c7d1433d9b9d0b6cdc9dd4ff/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d2lk5u59tns74c.cloudfront.net/out/v1/e4182054dce340da9e0ff38b6b3658a4/index.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://d2lk5u59tns74c.cloudfront.net/out/v1/e4182054dce340da9e0ff38b6b3658a4/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d2lk5u59tns74c.cloudfront.net/out/v1/f913cf893c594f73b114216e74a2efbc/index.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://d2lk5u59tns74c.cloudfront.net/out/v1/f913cf893c594f73b114216e74a2efbc/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d2lk5u59tns74c.cloudfront.net/out/v1/ffc601b3dc8d41c5b09115702538d75a/index.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://d2lk5u59tns74c.cloudfront.net/out/v1/ffc601b3dc8d41c5b09115702538d75a/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d2lk5u59tns74c.cloudfront.net/out/v1/fff8f20221d5456e8922e689d71dedc3/index.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://d2lk5u59tns74c.cloudfront.net/out/v1/fff8f20221d5456e8922e689d71dedc3/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d2o3r1shda7xvv.cloudfront.net/index_5.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://d2o3r1shda7xvv.cloudfront.net/index_5.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d34z4embz0hjf6.cloudfront.net/out/v1/d55b3323a9f142638f897378f0b526fe/index.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://d34z4embz0hjf6.cloudfront.net/out/v1/d55b3323a9f142638f897378f0b526fe/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d393sxaxig6bax.cloudfront.net/out/v1/589cf2cf44bf42bb941e817a2240d62e/index.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://d393sxaxig6bax.cloudfront.net/out/v1/589cf2cf44bf42bb941e817a2240d62e/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d3arbp6l7f096k.cloudfront.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/pb-gv6wgpbb4mgwk/playlist.m3u8?ads.ads_cdn=cf&ads.app_domain=APP_DOMAIN&ads.cdn=cf",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://d3arbp6l7f096k.cloudfront.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/pb-gv6wgpbb4mgwk/playlist.m3u8?ads.ads_cdn=cf&ads.app_domain=APP_DOMAIN&ads.cdn=cf",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d3c7vdfq3tyeyw.cloudfront.net/v1/master/071c0467fcd02420cdf0d8a1ca3524b96c27a151/rusk_media/v1/channel/ruskmedia/germane.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://d3c7vdfq3tyeyw.cloudfront.net/v1/master/071c0467fcd02420cdf0d8a1ca3524b96c27a151/rusk_media/v1/channel/ruskmedia/germane.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d3gnyty2vddhsg.cloudfront.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/pb-ytipwjqub3kf8/TMC2_IN.m3u8?ads.ads_cdn=cf&ads.cdn=cf",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://d3gnyty2vddhsg.cloudfront.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/pb-ytipwjqub3kf8/TMC2_IN.m3u8?ads.ads_cdn=cf&ads.cdn=cf",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/3e22a9c278db4e3eb779afd42e41b0a6/index.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/3e22a9c278db4e3eb779afd42e41b0a6/index.m3u8",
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
    "url": "https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/52b998e9510d41c29ad2ceca8ea3d849/index.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/52b998e9510d41c29ad2ceca8ea3d849/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/6cd2f649739a45ca9de1daf81cc7d0f2/index.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/6cd2f649739a45ca9de1daf81cc7d0f2/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/6e14bac6d0384e129521a4d005188bfb/index.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/6e14bac6d0384e129521a4d005188bfb/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/7ff57cc9046b4c188b51a0d506f36e7f/index_3.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/7ff57cc9046b4c188b51a0d506f36e7f/index_3.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/afd2e335b0ba40eb9bdf1096118c6ede/index.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/afd2e335b0ba40eb9bdf1096118c6ede/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/b17adfe543354fdd8d189b110617cddd/index.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/b17adfe543354fdd8d189b110617cddd/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/da821c24a59d4e57960497aeaca8fb33/index.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/da821c24a59d4e57960497aeaca8fb33/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/e8c3741f8c154d3185831f4e31777fb2/index.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://d3qs3d2rkhfqrt.cloudfront.net/out/v1/e8c3741f8c154d3185831f4e31777fb2/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d4ddgdmj1cvnm.cloudfront.net/scheduler/scheduleMaster/409.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://d4ddgdmj1cvnm.cloudfront.net/scheduler/scheduleMaster/409.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://d7x8z4yuq42qn.cloudfront.net/index_7.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://d7x8z4yuq42qn.cloudfront.net/index_7.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://da86m1sqpm3o0.cloudfront.net/28072023/smil:asianetmovies.smil/chunklist_b1928000.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://da86m1sqpm3o0.cloudfront.net/28072023/smil:asianetmovies.smil/chunklist_b1928000.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://da86m1sqpm3o0.cloudfront.net/28072023/smil:colorskannadahd1.smil/playlist.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://da86m1sqpm3o0.cloudfront.net/28072023/smil:colorskannadahd1.smil/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://da86m1sqpm3o0.cloudfront.net/28072023/smil:colorsmarathihd.smil/playlist.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://da86m1sqpm3o0.cloudfront.net/28072023/smil:colorsmarathihd.smil/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://da86m1sqpm3o0.cloudfront.net/28072023/smil:colorstamilhd11.smil/playlist.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://da86m1sqpm3o0.cloudfront.net/28072023/smil:colorstamilhd11.smil/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://da86m1sqpm3o0.cloudfront.net/28072023/smil:maamovies.smil/chunklist_b2628000.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://da86m1sqpm3o0.cloudfront.net/28072023/smil:maamovies.smil/chunklist_b2628000.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://da86m1sqpm3o0.cloudfront.net/28072023/smil:starasianet.smil/chunklist_b1928000.m3u8",
    "verified_count": 1,
    "score": 10.0,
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
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://da86m1sqpm3o0.cloudfront.net/28072023/smil:starjalsha.smil/chunklist_b1928000.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://da86m1sqpm3o0.cloudfront.net/28072023/smil:starmaa1.smil/chunklist_b2628000.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://da86m1sqpm3o0.cloudfront.net/28072023/smil:starmaa1.smil/chunklist_b2628000.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://da86m1sqpm3o0.cloudfront.net/28072023/smil:starpravah.smil/chunklist_b1928000.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://da86m1sqpm3o0.cloudfront.net/28072023/smil:starpravah.smil/chunklist_b1928000.m3u8",
        "kind": "hls",
        "reason": "verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://ddash74r36xqp.cloudfront.net/master.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://ddash74r36xqp.cloudfront.net/master.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://dfhsahpa45kk2.cloudfront.net/scheduler/scheduleMaster/476.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://dfhsahpa45kk2.cloudfront.net/scheduler/scheduleMaster/476.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://dt4psgz92awc5.cloudfront.net/v1/master/071c0467fcd02420cdf0d8a1ca3524b96c27a151/naazara_tv/master.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://dt4psgz92awc5.cloudfront.net/v1/master/071c0467fcd02420cdf0d8a1ca3524b96c27a151/naazara_tv/master.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://dyjmyiv3bp2ez.cloudfront.net/pub-iotv9banaen8yq/liveabr/playlist.m3u8",
    "verified_count": 1,
    "score": 10.0,
    "verified_streams": [
      {
        "url": "https://dyjmyiv3bp2ez.cloudfront.net/pub-iotv9banaen8yq/liveabr/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://iptv-org.github.io/iptv/categories/kids.m3u",
    "verified_count": 5,
    "score": 30.0,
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
    "score": 30.0,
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
    "url": "https://iptv-org.github.io/iptv/categories/news.m3u",
    "verified_count": 3,
    "score": 30.0,
    "verified_streams": [
      {
        "url": "https://directes-tv-int.3catdirectes.cat/live-content/canal324-hls/master.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      },
      {
        "url": "https://rds3.desdeparaguay.net/4dmasnoticiastv/4dmasnoticiastv/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      },
      {
        "url": "https://cdn.pishow.tv/ott/live/1007/master.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://iptv-org.github.io/iptv/categories/sports.m3u",
    "verified_count": 6,
    "score": 30.0,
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
    "score": 30.0,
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
    "score": 30.0,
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
    "score": 30.0,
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
    "score": 30.0,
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
    "url": "https://iptv-org.github.io/iptv/languages/eng.m3u",
    "verified_count": 6,
    "score": 30.0,
    "verified_streams": [
      {
        "url": "https://jmp2.uk/plu-62ba60f059624e000781c436.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      },
      {
        "url": "https://cdn.freevisiontv.co.za/sttv/smil:1kzn.stream.smil/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      },
      {
        "url": "https://3abn.bozztv.com/3abncanada/3ABN/master.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      },
      {
        "url": "https://3abn.bozztv.com/3abn2/3abn_live/smil:3abn_live.smil/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      },
      {
        "url": "https://3abn.bozztv.com/3abn2/Int_live/smil:Int_live.smil/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      },
      {
        "url": "https://3abn.bozztv.com/3abn2/Kids_live/smil:Kids_live.smil/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://iptv-org.github.io/iptv/languages/hin.m3u",
    "verified_count": 6,
    "score": 30.0,
    "verified_streams": [
      {
        "url": "https://7xshreeshyam.akamaized.net/7XPunjabi/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      },
      {
        "url": "https://wiselp.wiseplayout.com/9X_Jalwa/master.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      },
      {
        "url": "https://wiselp.wiseplayout.com/9XM/master.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      },
      {
        "url": "https://3f56f997.wurl.com/master/f36d25e7e52f1ba8d7e56eb859c636563214f541/U2Ftc3VuZy1nYl9BbmRUVl9ITFM/playlist.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      },
      {
        "url": "https://cdn.pishow.tv/ott/live/252/master.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      },
      {
        "url": "https://stream.ottlive.co.in/aajkikhabar/index.m3u8",
        "kind": "hls",
        "reason": "verified_hls_variant:verified_hls_segment"
      }
    ]
  },
  {
    "url": "https://raw.githubusercontent.com/Free-TV/IPTV/master/playlist.m3u8",
    "verified_count": 2,
    "score": 20.0,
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
    "score": 20.0,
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
    "score": 30.0,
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
