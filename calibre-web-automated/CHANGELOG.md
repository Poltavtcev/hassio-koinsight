# Changelog

## [1.0.11] - 2026-11-25

- Automated update to upstream release v4.0.8 (Version 4.0.8 - Kobo First Sync Fixed 📲, Books Waiting in Ingest Now Imported at Startup 📥, Correct "Date Added" Times 🕒, No More Root-Owned Files 🔐, Less Background Load ⚡ and more!).


## [1.0.10] - 2026-10-26

- Bump version to trigger Home Assistant update and refresh upstream image.

## [1.0.3] - 2026-05-16

- Fix restart loop: stop using rm on `/config` and `/calibre-library` Docker volume mount points.
- Use symlink or `mount --bind` instead; add `SYS_ADMIN` for bind mounts on HA OS.

## [1.0.2] - 2026-05-16

- Fix run.sh: do not `rm -rf` through symlinks into `/share` or `/media`.
- Log resolved `library_path` / `ingest_path` and detect existing `metadata.db` at startup.

## [1.0.1] - 2026-05-16

- Add `icon.png` and `logo.png` for the Supervisor add-on store.

## [1.0.0] - 2026-05-16

- Initial Home Assistant add-on wrapping `crocodilestick/calibre-web-automated:latest`.
- Configurable library and ingest paths (`share` / `media` maps).
- Persistent CWA config under add-on `/data/config`.
