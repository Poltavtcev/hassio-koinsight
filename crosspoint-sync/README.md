# Home Assistant Add-on: CrossPoint Sync

Self-hosted reading progress sync, stats and highlights for any KOSync-compatible e-reader (**CrossPoint**, **KOReader**), with a companion web app and 3rd party connectors.

Based on [crosspoint-reader/crosspoint-sync](https://github.com/crosspoint-reader/crosspoint-sync).

## Features

- 📖 **KOSync Protocol**: Drop-in sync server for KOReader and CrossPoint reader devices.
- 📊 **Reading Stats & Highlights**: View your reading progress and statistics directly in the web UI.
- 🔗 **3rd Party Connectors**: Syncs with Hardcover, Spotify, Audiobookshelf, BookOrbit, BookFusion, Readest, and Readwise.
- 💾 **Persistent SQLite**: Automatically stored on Home Assistant `/data/crosspoint.db`.

## Configuration

- **registration_disabled**: Set to `true` to prevent public sign-ups once your accounts are registered.
- **token_enc_key**: Optional 64-hex-character key to encrypt connector tokens at rest (generate via `openssl rand -hex 32`).
- **webui**: Accessible on `http://<your-ha-ip>:8080`.
