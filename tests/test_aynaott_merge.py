from pathlib import Path

import merge_aynaott_into_imported as merger


def test_merge_preserves_directives_deduplicates_and_backups(tmp_path, monkeypatch):
    monkeypatch.setattr(merger, "ROOT", tmp_path)
    (tmp_path / "config.ini").write_text(
        "[Output]\ndirectory = output\nm3u_file = aynaott_live.m3u\n",
        encoding="utf-8",
    )
    output_dir = tmp_path / "output"
    output_dir.mkdir()
    (output_dir / "aynaott_live.m3u").write_text(
        "#EXTM3U\n"
        '#EXTINF:-1 group-title="Bangladesh TV",Existing Channel\n'
        "#EXTVLCOPT:http-referrer=https://ref.example/\n"
        "https://cdn.example/existing.m3u8\n"
        '#EXTINF:-1 group-title="Bangladesh TV",New AynaOTT Channel\n'
        "#EXTVLCOPT:http-user-agent=TestPlayer/1.0\n"
        "https://cdn.example/new.m3u8\n",
        encoding="utf-8",
    )
    imported = tmp_path / "discovered_imported.m3u"
    imported.write_text(
        "#EXTM3U url-tvg=\"\"\n"
        '#EXTINF:-1 group-title="News",Existing Channel\n'
        "#EXTVLCOPT:http-referrer=https://keep.example/\n"
        "https://cdn.example/existing.m3u8\n",
        encoding="utf-8",
    )

    assert merger.main() == 0
    result = imported.read_text(encoding="utf-8")
    assert result.count("#EXTINF") == 2
    assert "https://keep.example/" in result
    assert "TestPlayer/1.0" in result
    assert "https://cdn.example/new.m3u8" in result
    assert len(list(tmp_path.glob("discovered_imported.before_aynaott_*.m3u"))) == 1
    assert merger.main() == 0  # second run is idempotent
    assert len(list(tmp_path.glob("discovered_imported.before_aynaott_*.m3u"))) == 1


def test_empty_aynaott_source_does_not_modify_imported(tmp_path, monkeypatch):
    monkeypatch.setattr(merger, "ROOT", tmp_path)
    (tmp_path / "config.ini").write_text(
        "[Output]\ndirectory = output\nm3u_file = aynaott_live.m3u\n",
        encoding="utf-8",
    )
    (tmp_path / "output").mkdir()
    (tmp_path / "output" / "aynaott_live.m3u").write_text("", encoding="utf-8")
    imported = tmp_path / "discovered_imported.m3u"
    original = "#EXTM3U\n#EXTINF:-1,Keep\nhttps://cdn.example/keep.m3u8\n"
    imported.write_text(original, encoding="utf-8")

    assert merger.main() == 0
    assert imported.read_text(encoding="utf-8") == original


def test_aynaott_scraper_extracts_player_headers_and_resolves_relative_url():
    import aynaott_scraper

    cfg = aynaott_scraper.load_config()
    scraper = aynaott_scraper.AynaOTTScraper(cfg)
    scraper.fetch_json = lambda url: {
        "record": {
            "stream": {
                "url": "/streams/test.m3u8",
                "headers": {
                    "Referer": "https://web.aynaott.com/watch/test",
                    "User-Agent": "AynaOTT-Test-Player/1.0",
                },
            },
            "taxonomies": {"category": [{"title": "Bangladesh"}]},
        }
    }
    result = scraper.fetch_channel_stream({
        "order": 0,
        "slug": "test-channel",
        "data": {
            "id": 123,
            "title": "Test Channel",
            "images": {},
            "access": {"level": "free"},
        },
    })
    assert result is not None
    assert result["stream_url"] == cfg["base_url"] + "/streams/test.m3u8"
    assert result["referer"] == "https://web.aynaott.com/watch/test"
    assert result["user_agent"] == "AynaOTT-Test-Player/1.0"
    result["channel_number"] = 1
    playlist = aynaott_scraper.generate_m3u([result], cfg)
    assert "#EXTVLCOPT:http-referrer=https://web.aynaott.com/watch/test" in playlist
    assert "#EXTVLCOPT:http-user-agent=AynaOTT-Test-Player/1.0" in playlist
