# M3U Producers & Workflow Map

## 1. Existing M3U Files in Repo
| File | #EXTINF Count | Bytes |
|---|---:|---:|
| `custom_playlist.m3u` | 4689 | 1795521 |
| `discovered_imported.m3u` | 19407 | 2831635 |
| `discovered_playlist.m3u` | 62 | 11500 |
| `playlist.last_good.m3u` | 4958 | 2005213 |
| `playlist.m3u` | 5105 | 2063815 |
| `cloudfront_discovery/cloudfront_channels.m3u` | 963 | 189592 |

## 2. Python Scripts -> M3U References

### `auto_update.py`
- Line 63 (`reference`): `discovered_imported.m3u` — `DISCOVERED_IMPORTED_M3U = Path(os.getenv("DISCOVERED_IMPORTED_M3U", "discovered_imported.m3u"))`
- Line 78 (`reference`): `playlist.m3u` — `MASTER_PLAYLIST_M3U = Path(os.getenv("MASTER_PLAYLIST_M3U", "playlist.m3u"))`
- Line 79 (`reference`): `playlist.last_good.m3u` — `LAST_GOOD_PLAYLIST_M3U = Path(os.getenv("LAST_GOOD_PLAYLIST_M3U", "playlist.last_good.m3u"))`
- Line 80 (`reference`): `custom_playlist.m3u` — `CUSTOM_PLAYLIST_M3U = Path(os.getenv("CUSTOM_PLAYLIST_M3U", "custom_playlist.m3u"))`
- Line 185 (`reference`): `//iptv-org.github.io/iptv/index.m3u` — `"https://iptv-org.github.io/iptv/index.m3u",`
- Line 186 (`reference`): `//iptv-org.github.io/iptv/countries/bd.m3u` — `"https://iptv-org.github.io/iptv/countries/bd.m3u",`
- Line 187 (`reference`): `//iptv-org.github.io/iptv/countries/in.m3u` — `"https://iptv-org.github.io/iptv/countries/in.m3u",`
- Line 188 (`reference`): `//raw.githubusercontent.com/Free-TV/IPTV/master/playlist.m3u8` — `"https://raw.githubusercontent.com/Free-TV/IPTV/master/playlist.m3u8",`
- Line 1529 (`reference`): `.m3u` — `if dom and not dom.endswith(".m3u") and not dom.endswith(".json"):`
- Line 1814 (`reference`): `.m3u8` — `"kind": "hls" if ".m3u8" in act_u.lower() else "media",`
- Line 1834 (`reference`): `.m3u8` — `"kind": "hls" if ".m3u8" in bu_clean.lower() else "media",`
- Line 2669 (`reference`): `.m3u8` — `if "#extm3u" in low or path_low.endswith(".m3u8") or "mpegurl" in ctype_low:`
- Line 2782 (`reference`): `.m3u8` — `if next_is_variant or (parsed_u and parsed_u.path.lower().endswith(".m3u8")):`
- Line 3074 (`reference`): `.m3u8` — `if u and any(ext in u.lower() for ext in (".m3u8", ".mpd", ".ts")):`
- Line 3776 (`reference`): `.m3u8` — `"kind": "hls" if ".m3u8" in valid_u.lower() else ("dash" if ".mpd" in valid_u.lower() else "media"),`
- Line 3857 (`reference`): `.m3u8` — `"kind": item.get("kind") or ("hls" if ".m3u8" in valid_u.lower() else ("dash" if ".mpd" in valid_u.lower() else "media")),`
- Line 4533 (`reference`): `//example.com/a.m3u8` — `] if auto_correct_channel_category(ch[0], ch[1], "https://example.com/a.m3u8")[0] == ch[2])`
- Line 4539 (`reference`): `//cdn1.example.com/a.m3u8` — `id_a = build_advanced_channel_identity("Star Jalsha HD", "https://cdn1.example.com/a.m3u8", {"tvg_id": "StarJalsha.in"})`
- Line 4540 (`reference`): `//cdn2.example.com/b.m3u8` — `id_b = build_advanced_channel_identity("Jalsha Bangla", "https://cdn2.example.com/b.m3u8", {"tvg_name": "Star Jalsha", "tvg_country": "IN"})`
- Line 4549 (`reference`): `//cdn1.test/sj.m3u8` — `"#EXTM3U\n"`
- Line 4549 (`reference`): `//cdn2.test/jamuna.m3u8` — `"#EXTM3U\n"`
- Line 4549 (`reference`): `//cdn3.test/hbo.m3u8` — `"#EXTM3U\n"`
- Line 4554 (`reference`): `.tmp_regression_custom.m3u` — `tmp_custom = Path(".tmp_regression_custom.m3u")`

### `discover_sources.py`
- Line 1 (`reference`): `.m3u` — `"""`
- Line 1 (`reference`): `.m3u8` — `"""`
- Line 1 (`reference`): `discovered_imported.m3u` — `"""`
- Line 44 (`reference`): `discovered_imported.m3u` — `IMPORTED_PLAYLIST_M3U = Path(os.getenv("DISCOVERED_IMPORTED_M3U", "discovered_imported.m3u"))`
- Line 97 (`reference`): `//iptv-org.github.io/iptv/index.m3u` — `"https://iptv-org.github.io/iptv/index.m3u",`
- Line 98 (`reference`): `//iptv-org.github.io/iptv/countries/bd.m3u` — `"https://iptv-org.github.io/iptv/countries/bd.m3u",`
- Line 99 (`reference`): `//iptv-org.github.io/iptv/countries/in.m3u` — `"https://iptv-org.github.io/iptv/countries/in.m3u",`
- Line 100 (`reference`): `//iptv-org.github.io/iptv/languages/ben.m3u` — `"https://iptv-org.github.io/iptv/languages/ben.m3u",`
- Line 101 (`reference`): `//iptv-org.github.io/iptv/languages/hin.m3u` — `"https://iptv-org.github.io/iptv/languages/hin.m3u",`
- Line 102 (`reference`): `//iptv-org.github.io/iptv/languages/eng.m3u` — `"https://iptv-org.github.io/iptv/languages/eng.m3u",`
- Line 103 (`reference`): `//iptv-org.github.io/iptv/categories/news.m3u` — `"https://iptv-org.github.io/iptv/categories/news.m3u",`
- Line 104 (`reference`): `//iptv-org.github.io/iptv/categories/sports.m3u` — `"https://iptv-org.github.io/iptv/categories/sports.m3u",`
- Line 105 (`reference`): `//iptv-org.github.io/iptv/categories/movies.m3u` — `"https://iptv-org.github.io/iptv/categories/movies.m3u",`
- Line 106 (`reference`): `//iptv-org.github.io/iptv/categories/kids.m3u` — `"https://iptv-org.github.io/iptv/categories/kids.m3u",`
- Line 107 (`reference`): `//raw.githubusercontent.com/iptv-org/iptv/master/streams/bd.m3u` — `"https://raw.githubusercontent.com/iptv-org/iptv/master/streams/bd.m3u",`
- Line 108 (`reference`): `//raw.githubusercontent.com/iptv-org/iptv/master/streams/in.m3u` — `"https://raw.githubusercontent.com/iptv-org/iptv/master/streams/in.m3u",`
- Line 109 (`reference`): `//raw.githubusercontent.com/Free-TV/IPTV/master/playlist.m3u8` — `"https://raw.githubusercontent.com/Free-TV/IPTV/master/playlist.m3u8",`
- Line 137 (`reference`): `playlist.m3u` — `"playlist.m3u",`
- Line 138 (`reference`): `playlist.m3u8` — `"playlist.m3u8",`
- Line 139 (`reference`): `index.m3u` — `"index.m3u",`
- Line 140 (`reference`): `index.m3u8` — `"index.m3u8",`
- Line 141 (`reference`): `tv.m3u` — `"tv.m3u",`
- Line 142 (`reference`): `tv.m3u8` — `"tv.m3u8",`
- Line 143 (`reference`): `bd.m3u` — `"bd.m3u",`
- Line 144 (`reference`): `bd.m3u8` — `"bd.m3u8",`
- Line 145 (`reference`): `bangla.m3u` — `"bangla.m3u",`
- Line 146 (`reference`): `bangla.m3u8` — `"bangla.m3u8",`
- Line 147 (`reference`): `kolkata.m3u` — `"kolkata.m3u",`
- Line 148 (`reference`): `sports.m3u` — `"sports.m3u",`
- Line 149 (`reference`): `sports.m3u8` — `"sports.m3u8",`
- Line 150 (`reference`): `news.m3u` — `"news.m3u",`
- Line 151 (`reference`): `live.m3u` — `"live.m3u",`
- Line 152 (`reference`): `channels.m3u` — `"channels.m3u",`
- Line 174 (`reference`): `/playlist.m3u8` — `"/playlist.m3u8",`
- Line 175 (`reference`): `/playlist.m3u` — `"/playlist.m3u",`
- Line 176 (`reference`): `/index.m3u8` — `"/index.m3u8",`
- Line 177 (`reference`): `/index.m3u` — `"/index.m3u",`
- Line 178 (`reference`): `/master.m3u8` — `"/master.m3u8",`
- Line 184 (`reference`): `.m3u8` — `".m3u8",`
- Line 185 (`reference`): `.m3u` — `".m3u",`
- Line 196 (`reference`): `playlist.m3u8` — `"playlist.m3u8",`
- Line 197 (`reference`): `playlist.m3u` — `"playlist.m3u",`
- Line 198 (`reference`): `index.m3u8` — `"index.m3u8",`
- Line 199 (`reference`): `index.m3u` — `"index.m3u",`
- Line 200 (`reference`): `master.m3u8` — `"master.m3u8",`
- Line 1166 (`reference`): `.m3u` — `if low_path.endswith((".m3u", ".m3u8", ".json", ".txt")):`
- Line 1166 (`reference`): `.m3u8` — `if low_path.endswith((".m3u", ".m3u8", ".json", ".txt")):`
- Line 1517 (`reference`): `.m3u` — `if p_str.lower().endswith((".m3u", ".m3u8", ".json", ".txt", ".py")) and p_str not in tree_files:`
- Line 1517 (`reference`): `.m3u8` — `if p_str.lower().endswith((".m3u", ".m3u8", ".json", ".txt", ".py")) and p_str not in tree_files:`
- Line 1530 (`reference`): `.m3u` — `if rel_file.endswith((".m3u", ".m3u8")) and "#extm3u" in txt_f.lower():`
- Line 1530 (`reference`): `.m3u8` — `if rel_file.endswith((".m3u", ".m3u8")) and "#extm3u" in txt_f.lower():`
- Line 1599 (`reference`): `.m3u` — `if path_low.endswith((".m3u", ".m3u8")):`
- Line 1599 (`reference`): `.m3u8` — `if path_low.endswith((".m3u", ".m3u8")):`
- Line 2129 (`reference`): `discovered_imported.m3u` — `f"- **Imported M3U Entries (`discovered_imported.m3u`):** {m3u_entries_cnt}",`

### `script_analyzer_builder.py`
- Line 357 (`reference`): `.m3u8` — `if next_is_variant or urllib.parse.urlparse(resolved).path.lower().endswith(".m3u8"):`
- Line 457 (`reference`): `.m3u8` — `if "#extm3u" in low or path_low.endswith(".m3u8") or "mpegurl" in ctype_low:`

### `scripts/ci_guards.py`
- Line 145 (`reference`): `.m3u` — `snap_file = snapshot_dir / f"{playlist.stem}_pre_{stamp}.m3u"`
- Line 171 (`reference`): `.m3u` — `post_snap = snapshot_dir / f"{playlist.stem}_verified_{stamp}.m3u"`
- Line 193 (`reference`): `playlist.m3u` — `"playlist.m3u",`
- Line 194 (`reference`): `custom_playlist.m3u` — `"custom_playlist.m3u",`
- Line 196 (`reference`): `playlist.last_good.m3u` — `"playlist.last_good.m3u",`
- Line 197 (`reference`): `discovered_imported.m3u` — `"discovered_imported.m3u",`
- Line 202 (`reference`): `synthesized_ott_scraper.m3u` — `"synthesized_ott_scraper.m3u",`
- Line 273 (`reference`): `playlist.m3u` — `p_eb.add_argument("--playlist", type=Path, default=Path("playlist.m3u"))`
- Line 274 (`reference`): `playlist.last_good.m3u` — `p_eb.add_argument("--last-good", type=Path, default=Path("playlist.last_good.m3u"))`
- Line 278 (`reference`): `playlist.m3u` — `p_vb.add_argument("--playlist", type=Path, default=Path("playlist.m3u"))`
- Line 279 (`reference`): `playlist.last_good.m3u` — `p_vb.add_argument("--last-good", type=Path, default=Path("playlist.last_good.m3u"))`

### `synthesized_channel_scraper.py`
- Line 492 (`reference`): `.m3u8` — `elif base_url and any(ext in s.lower() for ext in (".m3u8", ".mpd", ".ts")):`
- Line 502 (`reference`): `.m3u` — `if (".m3u8" in low or ".m3u" in low or ".mpd" in low or ".ts" in low or "/live/" in low or "/hls/" in low or "stream" in low) and u not in seen:`
- Line 502 (`reference`): `.m3u8` — `if (".m3u8" in low or ".m3u" in low or ".mpd" in low or ".ts" in low or "/live/" in low or "/hls/" in low or "stream" in low) and u not in seen:`

### `synthesized_ott_scraper.py`
- Line 9 (`reference`): `//173.225.32.123/Cozi-2358/index.m3u8` — `"http://173.225.32.123/Cozi-2358/index.m3u8",`
- Line 10 (`reference`): `1935/euroindiemusic/euroindiemusic/playlist.m3u8` — `"http://178.33.224.197:1935/euroindiemusic/euroindiemusic/playlist.m3u8",`
- Line 11 (`reference`): `16123/play/ch55/index.m3u8` — `"http://181.78.12.119:16123/play/ch55/index.m3u8",`
- Line 12 (`reference`): `8080/USA_NAT_GEO/index.m3u8` — `"http://23.237.104.106:8080/USA_NAT_GEO/index.m3u8",`
- Line 13 (`reference`): `8080/USA_DISCOVERY/index.m3u8` — `"http://23.237.104.27:8080/USA_DISCOVERY/index.m3u8",`
- Line 14 (`reference`): `//27.124.71.27/Movies_Now/index.m3u8` — `"http://27.124.71.27/Movies_Now/index.m3u8",`
- Line 15 (`reference`): `//27.124.71.27/beIN_Sports_1/index.m3u8` — `"http://27.124.71.27/beIN_Sports_1/index.m3u8",`
- Line 17 (`reference`): `16000/play/a00y/index.m3u8` — `"http://45.228.234.30:16000/play/a00y/index.m3u8",`
- Line 18 (`reference`): `9590/usa-s/ESPN-HD/index.m3u8` — `"http://85.237.89.160:9590/usa-s/ESPN-HD/index.m3u8",`
- Line 19 (`reference`): `9590/usa-s/FOX-SPORTS-1/index.m3u8` — `"http://85.237.89.160:9590/usa-s/FOX-SPORTS-1/index.m3u8#fb:M3U_World_4K",`
- Line 20 (`reference`): `//88.212.15.50/live/test_black/playlist.m3u8` — `"http://88.212.15.50/live/test_black/playlist.m3u8",`
- Line 21 (`reference`): `//88.212.7.14/live/travel_xp/index.m3u8` — `"http://88.212.7.14/live/travel_xp/index.m3u8",`
- Line 22 (`reference`): `//amg00627-banijaygroup-surviour-uk-samsunguk-uyz22.amagi.tv/ts-eu-w1-n2/playlist/amg00627-banijaygroup-survivor-samsunguk/playlist.m3u8` — `"http://amg00627-banijaygroup-surviour-uk-samsunguk-uyz22.amagi.tv/ts-eu-w1-n2/playlist/amg00627-banijaygroup-survivor-samsunguk/playlist.m3u8",`
- Line 23 (`reference`): `//app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/rtv-sg.stream/index.m3u8` — `"http://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/rtv-sg.stream/inde`
- Line 24 (`reference`): `//cdn.live247stream.com/atvusa/tv/playlist.m3u8` — `"http://cdn.live247stream.com/atvusa/tv/playlist.m3u8",`
- Line 26 (`reference`): `//live.playmax.live/matribhumi/index.m3u8` — `"http://live.playmax.live/matribhumi/index.m3u8",`
- Line 32 (`reference`): `//stream.mediawork.cz/retrotv//retrotvHQ1/playlist.m3u8` — `"http://stream.mediawork.cz/retrotv//retrotvHQ1/playlist.m3u8",`
- Line 33 (`reference`): `81/milan/index.m3u8` — `"http://team-tv.co:81/milan/index.m3u8",`
- Line 34 (`reference`): `//183.giatvcdn.com/giatvplayout7/giatv-212178/playlist.m3u8` — `"https://183.giatvcdn.com/giatvplayout7/giatv-212178/playlist.m3u8",`
- Line 35 (`reference`): `//183.giatvcdn.com/giatvplayout7/giatv-212241/playlist.m3u8` — `"https://183.giatvcdn.com/giatvplayout7/giatv-212241/playlist.m3u8",`
- Line 36 (`reference`): `//37ed58e7.wurl.com/master/f36d25e7e52f1ba8d7e56eb859c636563214f541/Vml6aW9fTVNHU3BvcnRzWm9uZV9ITFM/playlist.m3u8` — `"https://37ed58e7.wurl.com/master/f36d25e7e52f1ba8d7e56eb859c636563214f541/Vml6aW9fTVNHU3BvcnRzWm9uZV9ITFM/playlist.m3u8",`
- Line 37 (`reference`): `//5dd3981940faa.streamlock.net/thikanatv/thikanatv/playlist.m3u8` — `"https://5dd3981940faa.streamlock.net/thikanatv/thikanatv/playlist.m3u8",`
- Line 38 (`reference`): `//a-cdn.herringnetwork.com/affiliate/awee/playlist.m3u8` — `"https://a-cdn.herringnetwork.com/affiliate/awee/playlist.m3u8",`
- Line 39 (`reference`): `//a-cdn.klowdtv.com/live2/gsn_720p/playlist.m3u8` — `"https://a-cdn.klowdtv.com/live2/gsn_720p/playlist.m3u8",`
- Line 40 (`reference`): `aasthausa.smil/playlist.m3u8` — `"https://aasthaott.akamaized.net/110923/smil:aasthausa.smil/playlist.m3u8",`
- Line 41 (`reference`): `//abpmitv.akamaized.net/hls/live/2042842/abpnews/master.m3u8` — `"https://abpmitv.akamaized.net/hls/live/2042842/abpnews/master.m3u8",`
- Line 42 (`reference`): `//ads.its-newid.net/api/manifest.m3u8` — `"https://ads.its-newid.net/api/manifest.m3u8?ads.service_id=GB1700007PK&channel_id=newid_343&tp=samsung_tvplus",`
- Line 43 (`reference`): `//amg00056-amg00056c13-rakuten-es-3246.playouts.now.amagi.tv/playlist.m3u8` — `"https://amg00056-amg00056c13-rakuten-es-3246.playouts.now.amagi.tv/playlist.m3u8",`
- Line 44 (`reference`): `//amg00312-amg00312c30-amgplt0022.playout.now3.amagi.tv/ts-us-e2-n2/playlist/amg00312-amg00312c30-amgplt0022/playlist.m3u8` — `"https://amg00312-amg00312c30-amgplt0022.playout.now3.amagi.tv/ts-us-e2-n2/playlist/amg00312-amg00312c30-amgplt0022/playlist.m3u8",`
- Line 45 (`reference`): `//amg00841-aenetworksukane-mysterytv-samsunguk-mggb7.amagi.tv/ts-eu-w1-n2/playlist/amg00841-aenetworksukane-mysterytv-samsunguk/playlist.m3u8` — `"https://amg00841-aenetworksukane-mysterytv-samsunguk-mggb7.amagi.tv/ts-eu-w1-n2/playlist/amg00841-aenetworksukane-mysterytv-samsunguk/playlist.m3u8",`
- Line 46 (`reference`): `//amg00841-aenetworksukane-worldwartv-samsunguk-fiod1.amagi.tv/ts-eu-w1-n2/playlist/amg00841-aenetworksukane-worldwartv-samsunguk/playlist.m3u8` — `"https://amg00841-aenetworksukane-worldwartv-samsunguk-fiod1.amagi.tv/ts-eu-w1-n2/playlist/amg00841-aenetworksukane-worldwartv-samsunguk/playlist.m3u8",`
- Line 47 (`reference`): `//amg00841-amg00841c7-rakuten-uk-2820.playouts.now.amagi.tv/playlist/amg00841-aeemeafast-historyhuntersrakuten-rakutenuk/playlist.m3u8` — `"https://amg00841-amg00841c7-rakuten-uk-2820.playouts.now.amagi.tv/playlist/amg00841-aeemeafast-historyhuntersrakuten-rakutenuk/playlist.m3u8",`
- Line 48 (`reference`): `//amg00861-terninternation-inwild-samsunguk-w5wic.amagi.tv/playlist/amg00861-terninternation-inwild-samsunguk/playlist.m3u8` — `"https://amg00861-terninternation-inwild-samsunguk-w5wic.amagi.tv/playlist/amg00861-terninternation-inwild-samsunguk/playlist.m3u8",`
- Line 49 (`reference`): `//amg00966-amg00966c1-freelivesports-emea-7712.playouts.now.amagi.tv/ts-eu-w1-n2/playlist/amg00966-anthem-tnawrestling-freelivesportsemea/playlist.m3u8` — `"https://amg00966-amg00966c1-freelivesports-emea-7712.playouts.now.amagi.tv/ts-eu-w1-n2/playlist/amg00966-anthem-tnawrestling-freelivesportsemea/playlist.m3u8",`
- Line 50 (`reference`): `//amg01074-fueltv-fueltvau-samsungau-g09kq.amagi.tv/playlist/amg01074-fueltv-fueltvau-samsungau/playlist.m3u8` — `"https://amg01074-fueltv-fueltvau-samsungau-g09kq.amagi.tv/playlist/amg01074-fueltv-fueltvau-samsungau/playlist.m3u8",`
- Line 51 (`reference`): `//amg01076-lightningintern-actionhollywood-samsungnz-82rry.amagi.tv/playlist/amg01076-lightningintern-actionhollywood-samsungnz/playlist.m3u8` — `"https://amg01076-lightningintern-actionhollywood-samsungnz-82rry.amagi.tv/playlist/amg01076-lightningintern-actionhollywood-samsungnz/playlist.m3u8",`
- Line 52 (`reference`): `//amg01131-tracetv-tracelatina-klowdtv-v10em.amagi.tv/playlist/amg01131-tracetv-tracelatina-klowdtv/playlist.m3u8` — `"https://amg01131-tracetv-tracelatina-klowdtv-v10em.amagi.tv/playlist/amg01131-tracetv-tracelatina-klowdtv/playlist.m3u8",`
- Line 53 (`reference`): `//amg01269-amg01269c1-distrotv-us-5379.playouts.now.amagi.tv/playlist/amg01269-willowtvfast-willowplus-distrotvus/playlist.m3u8` — `"https://amg01269-amg01269c1-distrotv-us-5379.playouts.now.amagi.tv/playlist/amg01269-willowtvfast-willowplus-distrotvus/playlist.m3u8",`
- Line 54 (`reference`): `//amg01329-otterainc-toongoggles-samsungau-ad-4c.amagi.tv/playlist/amg01329-otterainc-toongoggles-samsungau/playlist.m3u8` — `"https://amg01329-otterainc-toongoggles-samsungau-ad-4c.amagi.tv/playlist/amg01329-otterainc-toongoggles-samsungau/playlist.m3u8",`
- Line 55 (`reference`): `//amg01334-beinsportsllc-beinxtraesp-localnow-aekzc.amagi.tv/playlist.m3u8` — `"https://amg01334-beinsportsllc-beinxtraesp-localnow-aekzc.amagi.tv/playlist.m3u8",`
- Line 56 (`reference`): `//amg01412-xiaomiasia-abpananda-xiaomi-lzyzw.amagi.tv/ts-ap-s1-n1/playlist/amg01412-xiaomiasia-abpananda-xiaomi/playlist.m3u8` — `"https://amg01412-xiaomiasia-abpananda-xiaomi-lzyzw.amagi.tv/ts-ap-s1-n1/playlist/amg01412-xiaomiasia-abpananda-xiaomi/playlist.m3u8",`
- Line 57 (`reference`): `//amg01412-xiaomiasia-abpnews-xiaomi-szg3x.amagi.tv/ts-eu-w1-n2/playlist/amg01412-xiaomiasia-abpnews-xiaomi/playlist.m3u8` — `"https://amg01412-xiaomiasia-abpnews-xiaomi-szg3x.amagi.tv/ts-eu-w1-n2/playlist/amg01412-xiaomiasia-abpnews-xiaomi/playlist.m3u8",`
- Line 58 (`reference`): `//amg01412-xiaomiasia-sagamusicharyanvi-xiaomi-0v34j.amagi.tv/playlist/amg01412-xiaomiasia-sagamusicharyanvi-xiaomi/playlist.m3u8` — `"https://amg01412-xiaomiasia-sagamusicharyanvi-xiaomi-0v34j.amagi.tv/playlist/amg01412-xiaomiasia-sagamusicharyanvi-xiaomi/playlist.m3u8",`
- Line 59 (`reference`): `//amg01412-xiaomiasia-yrfmusic-xiaomi-1rmk2.amagi.tv/playlist/amg01412-xiaomiasia-yrfmusic-xiaomi/playlist.m3u8` — `"https://amg01412-xiaomiasia-yrfmusic-xiaomi-1rmk2.amagi.tv/playlist/amg01412-xiaomiasia-yrfmusic-xiaomi/playlist.m3u8",`
- Line 60 (`reference`): `//amg01412-xiaomiasia-zeebusiness-xiaomi-ywrtm.amagi.tv/playlist/amg01412-xiaomiasia-zeebusiness-xiaomi/playlist.m3u8` — `"https://amg01412-xiaomiasia-zeebusiness-xiaomi-ywrtm.amagi.tv/playlist/amg01412-xiaomiasia-zeebusiness-xiaomi/playlist.m3u8",`
- Line 61 (`reference`): `//amg01412-xiaomiasia-zeenews-xiaomi-nkeug.amagi.tv/ts-ap-s1-n1/playlist/amg01412-xiaomiasia-zeenews-xiaomi/playlist.m3u8` — `"https://amg01412-xiaomiasia-zeenews-xiaomi-nkeug.amagi.tv/ts-ap-s1-n1/playlist/amg01412-xiaomiasia-zeenews-xiaomi/playlist.m3u8",`
- Line 62 (`reference`): `//amg01438-amg01438c29-vizio-us-10903.playouts.now.amagi.tv/playlist.m3u8` — `"https://amg01438-amg01438c29-vizio-us-10903.playouts.now.amagi.tv/playlist.m3u8",`
- Line 63 (`reference`): `//amg01438-ewscrippscompan-courttv-tablo-nbcc7.amagi.tv/playlist/amg01438-ewscrippscompan-courttv-tablo/playlist.m3u8` — `"https://amg01438-ewscrippscompan-courttv-tablo-nbcc7.amagi.tv/playlist/amg01438-ewscrippscompan-courttv-tablo/playlist.m3u8",`
- Line 64 (`reference`): `//amg01444-tennischannelth-tennischannelnl-samsungnl-x3dq1.amagi.tv/playlist/amg01444-tennischannelth-tennischannelnl-samsungnl/playlist.m3u8` — `"https://amg01444-tennischannelth-tennischannelnl-samsungnl-x3dq1.amagi.tv/playlist/amg01444-tennischannelth-tennischannelnl-samsungnl/playlist.m3u8",`
- Line 65 (`reference`): `//amg01448-samsungin-tv9bangla-samsungin-9lgnh.amagi.tv/playlist/amg01448-samsungin-tv9bangla-samsungin/playlist.m3u8` — `"https://amg01448-samsungin-tv9bangla-samsungin-9lgnh.amagi.tv/playlist/amg01448-samsungin-tv9bangla-samsungin/playlist.m3u8",`
- Line 92 (`reference`): `//cc-3cyxq80qusspd.akamaized.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-3cyxq80qusspd/playlist.m3u8` — `"https://cc-3cyxq80qusspd.akamaized.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-3cyxq80qusspd/playlist.m3u8",`
- Line 93 (`reference`): `//cc-szrmqvu8zkg16.akamaized.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-szrmqvu8zkg16/greengold/stream/grngld/playlist.m3u8` — `"https://cc-szrmqvu8zkg16.akamaized.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-szrmqvu8zkg16/greengold/stream/grngld/playlist.m3u8",`
- Line 94 (`reference`): `//cc-wsuyg2uxeak04.akamaized.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-wsuyg2uxeak04/master.m3u8` — `"https://cc-wsuyg2uxeak04.akamaized.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-wsuyg2uxeak04/master.m3u8",`
- Line 95 (`reference`): `//cdn-euronews.akamaized.net/live/eds/africanews-fr/25050/index.m3u8` — `"https://cdn-euronews.akamaized.net/live/eds/africanews-fr/25050/index.m3u8",`
- Line 96 (`reference`): `//cdn-ue1-prod.tsv2.amagi.tv/linear/amg01415-waterbearnetwor-waterbear-samsungnl/playlist.m3u8` — `"https://cdn-ue1-prod.tsv2.amagi.tv/linear/amg01415-waterbearnetwor-waterbear-samsungnl/playlist.m3u8",`
- Line 97 (`reference`): `//cdn.pishow.tv/ott/live/14/master.m3u8` — `"https://cdn.pishow.tv/ott/live/14/master.m3u8",`
- Line 98 (`reference`): `//cdn.pishow.tv/ott/live/1473/master.m3u8` — `"https://cdn.pishow.tv/ott/live/1473/master.m3u8",`
- Line 99 (`reference`): `//cdn.pishow.tv/ott/live/227/master.m3u8` — `"https://cdn.pishow.tv/ott/live/227/master.m3u8",`
- Line 100 (`reference`): `//cdn.pishow.tv/ott/live/234/master.m3u8` — `"https://cdn.pishow.tv/ott/live/234/master.m3u8",`
- Line 101 (`reference`): `//cdn.pishow.tv/ott/live/969/master.m3u8` — `"https://cdn.pishow.tv/ott/live/969/master.m3u8",`
- Line 102 (`reference`): `//cdn.pishow.tv/ott/live/993/master.m3u8` — `"https://cdn.pishow.tv/ott/live/993/master.m3u8",`
- Line 103 (`reference`): `//d1dclv062w81ra.cloudfront.net/playlist.m3u8` — `"https://d1dclv062w81ra.cloudfront.net/playlist.m3u8",`
- Line 104 (`reference`): `//d1y1fq5zo7b6pt.cloudfront.net/v1/master/071c0467fcd02420cdf0d8a1ca3524b96c27a151/hkmusic/HKTV/HKMusic/playlist.m3u8` — `"https://d1y1fq5zo7b6pt.cloudfront.net/v1/master/071c0467fcd02420cdf0d8a1ca3524b96c27a151/hkmusic/HKTV/HKMusic/playlist.m3u8",`
- Line 105 (`reference`): `//d2gvyg6lvauoko.cloudfront.net/230226/studiooneplus/playlist.m3u8` — `"https://d2gvyg6lvauoko.cloudfront.net/230226/studiooneplus/playlist.m3u8?hdnts=st=1735898689~exp=1835898688~acl=*~hmac=f5fe24724fe05481e3841f9eb5ab8efdee0a3dd8`
- Line 106 (`reference`): `//d2lk5u59tns74c.cloudfront.net/out/v1/60ab07b02a2942498cdd81f045a625a1/index.m3u8` — `"https://d2lk5u59tns74c.cloudfront.net/out/v1/60ab07b02a2942498cdd81f045a625a1/index.m3u8",`
- Line 107 (`reference`): `//d2lk5u59tns74c.cloudfront.net/out/v1/75f3183e143240a29fbddd502a6a3f8d/index.m3u8` — `"https://d2lk5u59tns74c.cloudfront.net/out/v1/75f3183e143240a29fbddd502a6a3f8d/index.m3u8",`
- Line 108 (`reference`): `//d2lk5u59tns74c.cloudfront.net/out/v1/aed713462c734923aac946a547265288/index.m3u8` — `"https://d2lk5u59tns74c.cloudfront.net/out/v1/aed713462c734923aac946a547265288/index.m3u8",`
- Line 109 (`reference`): `//d2lk5u59tns74c.cloudfront.net/out/v1/ffc601b3dc8d41c5b09115702538d75a/index.m3u8` — `"https://d2lk5u59tns74c.cloudfront.net/out/v1/ffc601b3dc8d41c5b09115702538d75a/index.m3u8",`
- Line 110 (`reference`): `//d3f088nnrrvkwf.cloudfront.net/v1/amc_anime_x_hidive_1/samsungheadend_us/latest/main/hls/playlist.m3u8` — `"https://d3f088nnrrvkwf.cloudfront.net/v1/amc_anime_x_hidive_1/samsungheadend_us/latest/main/hls/playlist.m3u8",`
- Line 111 (`reference`): `//dash2.antik.sk/live/1plus1_marathon/playlist.m3u8` — `"https://dash2.antik.sk/live/1plus1_marathon/playlist.m3u8",`
- Line 112 (`reference`): `//edge15.vedge.infomaniak.com/livecast/tvm3/playlist.m3u8` — `"https://edge15.vedge.infomaniak.com/livecast/tvm3/playlist.m3u8",`
- Line 113 (`reference`): `//freem3u.xyz/api/live/play.m3u8` — `"https://freem3u.xyz/api/live/play.m3u8?vid=178",`
- Line 114 (`reference`): `//freem3u.xyz/api/live/play.m3u8` — `"https://freem3u.xyz/api/live/play.m3u8?vid=179",`
- Line 115 (`reference`): `//freem3u.xyz/api/live/play.m3u8` — `"https://freem3u.xyz/api/live/play.m3u8?vid=181",`
- Line 116 (`reference`): `//freem3u.xyz/api/live/play.m3u8` — `"https://freem3u.xyz/api/live/play.m3u8?vid=194",`
- Line 117 (`reference`): `//freem3u.xyz/api/live/play.m3u8` — `"https://freem3u.xyz/api/live/play.m3u8?vid=216",`
- Line 118 (`reference`): `//freem3u.xyz/api/live/play.m3u8` — `"https://freem3u.xyz/api/live/play.m3u8?vid=91",`
- Line 119 (`reference`): `//freem3u.xyz/api/live/play.m3u8` — `"https://freem3u.xyz/api/live/play.m3u8?vid=9901",`
- Line 120 (`reference`): `//fta.ektv.in/live/15/master.m3u8` — `"https://fta.ektv.in/live/15/master.m3u8",`
- Line 121 (`reference`): `//fta.ektv.in/live/469/master.m3u8` — `"https://fta.ektv.in/live/469/master.m3u8",`
- Line 122 (`reference`): `//fta.ektv.in/live/577/master.m3u8` — `"https://fta.ektv.in/live/577/master.m3u8",`
- Line 123 (`reference`): `//fta.ektv.in/live/584/master.m3u8` — `"https://fta.ektv.in/live/584/master.m3u8",`
- Line 124 (`reference`): `//fta.ektv.in/live/592/master.m3u8` — `"https://fta.ektv.in/live/592/master.m3u8",`
- Line 125 (`reference`): `//fta.ektv.in/live/700/master.m3u8` — `"https://fta.ektv.in/live/700/master.m3u8",`
- Line 126 (`reference`): `angelspanish_all/playlist.m3u8` — `"https://janya-digimix.akamaized.net/vglive-sk-351398/spanish/ngrp:angelspanish_all/playlist.m3u8",`
- Line 127 (`reference`): `//jmp2.uk/plu-5dbfedccc563080009b60f4a.m3u8` — `"https://jmp2.uk/plu-5dbfedccc563080009b60f4a.m3u8",`
- Line 128 (`reference`): `//jmp2.uk/plu-60dafb9a0df1ba000758d37b.m3u8` — `"https://jmp2.uk/plu-60dafb9a0df1ba000758d37b.m3u8",`
- Line 129 (`reference`): `//jmp2.uk/plu-642abea1283aa4000805bb5b.m3u8` — `"https://jmp2.uk/plu-642abea1283aa4000805bb5b.m3u8",`
- Line 130 (`reference`): `//jmp2.uk/plu-6514346fa76507000887d441.m3u8` — `"https://jmp2.uk/plu-6514346fa76507000887d441.m3u8",`
- Line 131 (`reference`): `//jmp2.uk/plu-654a4ab92c1d330008657ae5.m3u8` — `"https://jmp2.uk/plu-654a4ab92c1d330008657ae5.m3u8",`
- Line 132 (`reference`): `//jmp2.uk/plu-655ca7405812e80008883d4e.m3u8` — `"https://jmp2.uk/plu-655ca7405812e80008883d4e.m3u8",`
- Line 133 (`reference`): `//jmp2.uk/plu-6578843432c1b300089a9a98.m3u8` — `"https://jmp2.uk/plu-6578843432c1b300089a9a98.m3u8",`
- Line 134 (`reference`): `//jmp2.uk/plu-65790cda6e4f6a0008768764.m3u8` — `"https://jmp2.uk/plu-65790cda6e4f6a0008768764.m3u8",`
- Line 135 (`reference`): `//jmp2.uk/plu-65d87a908145cb0008265c6d.m3u8` — `"https://jmp2.uk/plu-65d87a908145cb0008265c6d.m3u8",`
- Line 136 (`reference`): `//jmp2.uk/plu-65d87fa0f7f0af0008b2358b.m3u8` — `"https://jmp2.uk/plu-65d87fa0f7f0af0008b2358b.m3u8",`
- Line 137 (`reference`): `//jmp2.uk/plu-6759eeb1bd523200083b4f29.m3u8` — `"https://jmp2.uk/plu-6759eeb1bd523200083b4f29.m3u8",`
- Line 138 (`reference`): `//jmp2.uk/plu-6850408053d981d1fdb01696.m3u8` — `"https://jmp2.uk/plu-6850408053d981d1fdb01696.m3u8",`
- Line 139 (`reference`): `//jmp2.uk/plu-686e7499e0ecf0e0cc25dbe3.m3u8` — `"https://jmp2.uk/plu-686e7499e0ecf0e0cc25dbe3.m3u8",`
- Line 140 (`reference`): `//jmp2.uk/plu-68bb162bb3900870ec364cbe.m3u8` — `"https://jmp2.uk/plu-68bb162bb3900870ec364cbe.m3u8",`
- Line 141 (`reference`): `//jmp2.uk/plu-691b023a7613e09a8b209539.m3u8` — `"https://jmp2.uk/plu-691b023a7613e09a8b209539.m3u8",`
- Line 142 (`reference`): `//jmp2.uk/plu-69a164f76c0414a7ec68de54.m3u8` — `"https://jmp2.uk/plu-69a164f76c0414a7ec68de54.m3u8",`
- Line 143 (`reference`): `//jmp2.uk/plu-69dd5d7bfcb9bf5e3063cb16.m3u8` — `"https://jmp2.uk/plu-69dd5d7bfcb9bf5e3063cb16.m3u8",`
- Line 144 (`reference`): `//linear-888.frequency.stream/dist/xumo/888/hls/master/playlist.m3u8` — `"https://linear-888.frequency.stream/dist/xumo/888/hls/master/playlist.m3u8",`
- Line 145 (`reference`): `//live.skystream.in/live/vbcthdpza/index.m3u8` — `"https://live.skystream.in/live/vbcthdpza/index.m3u8",`
- Line 146 (`reference`): `//live.we2live.in/dheerantv/dheerantv/playlist.m3u8` — `"https://live.we2live.in/dheerantv/dheerantv/playlist.m3u8",`
- Line 147 (`reference`): `//livelegitpro.in/hls2/newstime/index.m3u8` — `"https://livelegitpro.in/hls2/newstime/index.m3u8",`
- Line 148 (`reference`): `//livetv.tarangplus.in/alankar-origin/live/playlist.m3u8` — `"https://livetv.tarangplus.in/alankar-origin/live/playlist.m3u8",`
- Line 149 (`reference`): `//livingindiaottlive.akamaized.net/livingindia/index.m3u8` — `"https://livingindiaottlive.akamaized.net/livingindia/index.m3u8",`
- Line 150 (`reference`): `//mcncdndigital.com/WorldPunjabiTV/livestream/playlist.m3u8` — `"https://mcncdndigital.com/WorldPunjabiTV/livestream/playlist.m3u8",`
- Line 151 (`reference`): `//mediaserver.abnvideos.com/streams/abnsat.m3u8` — `"https://mediaserver.abnvideos.com/streams/abnsat.m3u8",`
- Line 152 (`reference`): `//mumbai-edge.smartplaytv.in/AdhyatmTV/index.m3u8` — `"https://mumbai-edge.smartplaytv.in/AdhyatmTV/index.m3u8",`
- Line 153 (`reference`): `//mumbai-edge.smartplaytv.in/AnjaliTV/index.m3u8` — `"https://mumbai-edge.smartplaytv.in/AnjaliTV/index.m3u8",`
- Line 154 (`reference`): `//mumt04.tangotv.in/m18aqlK4GOLDMINEMOVIES/index.m3u8` — `"https://mumt04.tangotv.in/m18aqlK4GOLDMINEMOVIES/index.m3u8",`
- Line 155 (`reference`): `//mumt04.tangotv.in/m18aqlK4SVBCTELUGU/index.m3u8` — `"https://mumt04.tangotv.in/m18aqlK4SVBCTELUGU/index.m3u8",`
- Line 156 (`reference`): `//mumt05.tangotv.in/87NeALx2GYANDARSHAN/index.m3u8` — `"https://mumt05.tangotv.in/87NeALx2GYANDARSHAN/index.m3u8",`
- Line 157 (`reference`): `//mumt06.tangotv.in/qYyB8fXVREPUBLICBHARAT/index.m3u8` — `"https://mumt06.tangotv.in/qYyB8fXVREPUBLICBHARAT/index.m3u8",`
- Line 158 (`reference`): `//origin.dpsgo.com/ssai/event/f4TrySe8SoiGF8Lu3EIq1g/master.m3u8` — `"https://origin.dpsgo.com/ssai/event/f4TrySe8SoiGF8Lu3EIq1g/master.m3u8",`
- Line 159 (`reference`): `//playout.vidiyo.com/api/v1/streams/m9a4ueygv2dtetpxmjicauwey8mn3e0c/playlist/1080p.m3u8` — `"https://playout.vidiyo.com/api/v1/streams/m9a4ueygv2dtetpxmjicauwey8mn3e0c/playlist/1080p.m3u8",`
- Line 160 (`reference`): `//restream.pdtvhd.com/memfs/c1cd2ed0-3b2b-4c25-af98-a7fb0b1eb130.m3u8` — `"https://restream.pdtvhd.com/memfs/c1cd2ed0-3b2b-4c25-af98-a7fb0b1eb130.m3u8",`
- Line 161 (`reference`): `//rtvelivestream.rtve.es/rtvesec/24h/24h_main_dvr.m3u8` — `"https://rtvelivestream.rtve.es/rtvesec/24h/24h_main_dvr.m3u8",`
- Line 162 (`reference`): `//samitaorigin.tangotv.in/APNAPUNJAB/SAMITAORIGIN/index.m3u8` — `"https://samitaorigin.tangotv.in/APNAPUNJAB/SAMITAORIGIN/index.m3u8",`
- Line 163 (`reference`): `//samitaorigin.tangotv.in/SINDHTV/SAMITAORIGIN/index.m3u8` — `"https://samitaorigin.tangotv.in/SINDHTV/SAMITAORIGIN/index.m3u8",`
- Line 164 (`reference`): `//samsungau-rialtosamsungaustralia-al2rg.amagi.tv/playlist/samsungau-rialtosamsungaustralia/playlist.m3u8` — `"https://samsungau-rialtosamsungaustralia-al2rg.amagi.tv/playlist/samsungau-rialtosamsungaustralia/playlist.m3u8",`
- Line 165 (`reference`): `//server.thelegitpro.in/kalingatv/kalingatv/index.m3u8` — `"https://server.thelegitpro.in/kalingatv/kalingatv/index.m3u8",`
- Line 166 (`reference`): `//server.zillarbarta.com/zbbhakti/index.m3u8` — `"https://server.zillarbarta.com/zbbhakti/index.m3u8",`
- Line 167 (`reference`): `//server.zillarbarta.com/zbcatun/video.m3u8` — `"https://server.zillarbarta.com/zbcatun/video.m3u8",`
- Line 168 (`reference`): `//stream.diyatvinc.com/diya.m3u8` — `"https://stream.diyatvinc.com/diya.m3u8",`
- Line 169 (`reference`): `//stream.ottlive.co.in/aajkikhabar/index.m3u8` — `"https://stream.ottlive.co.in/aajkikhabar/index.m3u8",`
- Line 170 (`reference`): `//stream.ottlive.co.in/aryatvtamil/index.m3u8` — `"https://stream.ottlive.co.in/aryatvtamil/index.m3u8",`
- Line 171 (`reference`): `//stream.ottlive.co.in/rplusgold/index.m3u8` — `"https://stream.ottlive.co.in/rplusgold/index.m3u8",`
- Line 172 (`reference`): `//streams.tangotv.in/REPUBLICBHARAT/ORIGIN/index.m3u8` — `"https://streams.tangotv.in/REPUBLICBHARAT/ORIGIN/index.m3u8",`
- Line 173 (`reference`): `//streams.tangotv.in/SHEMAROOTV/ORIGIN/index.m3u8` — `"https://streams.tangotv.in/SHEMAROOTV/ORIGIN/index.m3u8",`
- Line 174 (`reference`): `//tvsen3.aynaott.com/EuEy5mBW/index.m3u8` — `"https://tvsen3.aynaott.com/EuEy5mBW/index.m3u8",`
- Line 175 (`reference`): `//vglivessai.akamaized.net/sg/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/7c8ab820-a4ad-4c48-b326-2d7bc6639cef/index.m3u8` — `"https://vglivessai.akamaized.net/sg/v1/master/611d79b11b77e2f571934fd80ca1413453772ac7/7c8ab820-a4ad-4c48-b326-2d7bc6639cef/index.m3u8",`
- Line 176 (`reference`): `aradanatv.smil/playlist.m3u8` — `"https://yuppnimrestreammum.akamaized.net/181224/smil:aradanatv.smil/playlist.m3u8?hdnts=st=1735898689~exp=1835898688~acl=*~hmac=f5fe24724fe05481e3841f9eb5ab8ef`

### `universal_cdn_discovery.py`
- Line 3 (`reference`): `discovered_imported.m3u` — `"""`
- Line 223 (`reference`): `.m3u8` — `and any(x in low for x in (".m3u8", ".mpd", "/hls/", "/live/", "/manifest"))`
- Line 679 (`reference`): `.m3u` — `(".m3u", ".m3u8", ".txt", ".json", ".md", ".html", ".js")`
- Line 679 (`reference`): `.m3u8` — `(".m3u", ".m3u8", ".txt", ".json", ".md", ".html", ".js")`
- Line 775 (`reference`): `.m3u` — `(".m3u", ".m3u8", ".txt", ".json", ".md", ".html", ".js")`
- Line 775 (`reference`): `.m3u8` — `(".m3u", ".m3u8", ".txt", ".json", ".md", ".html", ".js")`
- Line 865 (`reference`): `.m3u` — `(".m3u", ".m3u8", ".txt", ".json", ".md", ".html", ".js")`
- Line 865 (`reference`): `.m3u8` — `(".m3u", ".m3u8", ".txt", ".json", ".md", ".html", ".js")`
- Line 1050 (`reference`): `discovered_imported.m3u` — `playlist = self.root / "discovered_imported.m3u"`
- Line 1189 (`reference`): `cloudfront_channels.m3u` — `"cloudfront_channels.m3u", "cloudfront_stats.json",`
- Line 1198 (`reference`): `discovered_imported.m3u` — `imported = self.root / "discovered_imported.m3u"`
- Line 1200 (`write/output-candidate`): `.m3u` — `target = backup_dir / f"discovered_imported_{stamp}.m3u"`
- Line 1406 (`reference`): `cloudfront_channels.m3u` — `atomic_write(self.out / "cloudfront_channels.m3u", "\n".join(playlist) + "\n")`
- Line 1447 (`write/output-candidate`): `discovered_imported.m3u` — `target = self.root / "discovered_imported.m3u"`

## 3. GitHub Actions Workflows -> M3U References

### `.github/workflows/iptv_auto_update.yml`
- Line 231: `discovered_imported.m3u` — `discovered_imported.m3u \`
- Line 232: `cloudfront_discovery/cloudfront_channels.m3u` — `cloudfront_discovery/cloudfront_channels.m3u \`
- Line 294: `playlist.last_good.m3u` — `playlist.last_good.m3u`
- Line 365: `playlist.m3u` — `playlist.m3u \`
- Line 366: `custom_playlist.m3u` — `custom_playlist.m3u \`
- Line 367: `discovered_imported.m3u` — `discovered_imported.m3u; do`
