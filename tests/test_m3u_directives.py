import auto_update


def test_parse_and_keep_vlc_request_directives():
    text = (
        "#EXTM3U\n"
        '#EXTINF:-1 tvg-name="Test Channel" group-title="Bangladesh TV",Test Channel\n'
        "#EXTVLCOPT:http-referrer=https://player.example/watch\n"
        "#EXTVLCOPT:http-user-agent=TestPlayer/2.0\n"
        "https://cdn.example/live.m3u8\n"
    )
    _, entries = auto_update.parse_m3u_to_channel_dicts(text)
    assert len(entries) == 1
    item = entries[0]
    assert item["referer"] == "https://player.example/watch"
    assert item["user_agent"] == "TestPlayer/2.0"
    assert auto_update._m3u_request_directives(item) == [
        "#EXTVLCOPT:http-referrer=https://player.example/watch",
        "#EXTVLCOPT:http-user-agent=TestPlayer/2.0",
    ]


def test_custom_request_headers_are_applied():
    headers = auto_update.get_headers_for_url(
        "https://cdn.example/live.m3u8",
        referer="https://player.example/watch",
        user_agent="TestPlayer/2.0",
    )
    assert headers["Referer"] == "https://player.example/watch"
    assert headers["User-Agent"] == "TestPlayer/2.0"


def test_accessibility_probe_receives_m3u_request_headers(monkeypatch):
    calls = {}

    def fake_http_get(url, **kwargs):
        calls.update(kwargs)
        return 200, {"content-type": "application/vnd.apple.mpegurl"}, b"#EXTM3U\n#EXTINF:-1,Test\nhttps://cdn.example/seg.ts\n", url

    monkeypatch.setattr(auto_update, "http_get", fake_http_get)
    ok, *_ = auto_update.stage_accessibility_check(
        "https://cdn.example/live.m3u8",
        referer="https://player.example/watch",
        user_agent="TestPlayer/3.0",
    )
    assert ok
    assert calls["referer"] == "https://player.example/watch"
    assert calls["user_agent"] == "TestPlayer/3.0"


def test_master_playlist_renders_m3u_request_directives(monkeypatch):
    url = "https://cdn.example/live.m3u8"
    monkeypatch.setattr(auto_update, "stage_url_validation", lambda value: (True, value, "ok"))
    monkeypatch.setattr(
        auto_update,
        "stage_channel_identification",
        lambda raw_name, final_url, **kwargs: (raw_name, "test-channel", "HD", {}),
    )
    monkeypatch.setattr(auto_update, "_resolve_final_category", lambda *args: "Bangladesh TV")
    rendered = auto_update.render_master_m3u([{
        "status": "APPROVED_CHANNEL",
        "name": "Test Channel",
        "group": "Bangladesh TV",
        "url": url,
        "referer": "https://player.example/watch",
        "user_agent": "TestPlayer/3.0",
        "rank_score": 80,
        "latency_ms": 100,
    }])
    assert "#EXTVLCOPT:http-referrer=https://player.example/watch" in rendered
    assert "#EXTVLCOPT:http-user-agent=TestPlayer/3.0" in rendered
    assert url in rendered
