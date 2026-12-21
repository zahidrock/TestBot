import configparser

from universal_cdn_discovery import Discovery


def test_existing_playlist_is_seeded_into_persistent_database(tmp_path):
    (tmp_path / "discovered_imported.m3u").write_text(
        "#EXTM3U\n"
        '#EXTINF:-1 group-title="News",Example News\n'
        "https://cdn.example/live/index.m3u8\n",
        encoding="utf-8",
    )
    cfg = configparser.ConfigParser()
    cfg.add_section("Discovery")
    cfg.set("Discovery", "output_dir", "cloudfront_discovery")
    cfg.set("Discovery", "verify_ssl", "false")
    cfg.set("Discovery", "max_checks_per_run", "300")

    discovery = Discovery(cfg, tmp_path, no_verify=True)
    try:
        assert discovery.seed_existing_playlist() == 1
        history = discovery.load_history()
        url = "https://cdn.example/live/index.m3u8"
        assert url in history
        assert history[url]["source"] == "existing_playlist_import"
        assert history[url]["group_name"] == "News"
        assert discovery.db.execute("SELECT COUNT(*) FROM discoveries").fetchone()[0] == 1
    finally:
        discovery.db.close()
        discovery.s.close()
