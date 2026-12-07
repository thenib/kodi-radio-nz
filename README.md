# Radio X NZ Kodi add-on

A standalone Kodi audio add-on for Radio X New Zealand. This repository
contains only Radio X.

The add-on reads its stream URL from a small remote JSON file each time
playback starts. If the station changes mounts again, updating
`stream-overrides.json` fixes playback without an add-on update. A bundled URL
is used when the remote file is unavailable.

## Requirements

- Kodi 19 or newer
- Python 3.8 or newer for local testing and packaging

The add-on has no external add-on or repository dependencies. It uses only
Kodi's built-in Python runtime and Python standard-library modules.

## Install on Kodi

1. In Kodi File Manager, add this source:
   `https://thenib.github.io/kodi-radio-nz/`
2. Open **Settings > Add-ons > Install from zip file** and select that source.
3. Install `repository.thenib.kodi.radio.nz.zip`.
4. Choose **Install from repository > Radio X NZ Repository > Music
   add-ons > Radio X NZ**. No other repository or add-on is required.

## Test and build

```sh
python3 -m unittest discover -s tests -v
./scripts/build.sh
./scripts/build_repository.sh
```

The standalone add-on ZIP is written to `dist/`. Public Kodi repository files
are assembled under `site/`.

## Deployment

The add-on source is under `plugin.audio.radio.x.nz/`. Repository add-on source
is under `repository.thenib.kodi.radio.nz/`. Deploy the generated `site/` directory
to the public repository's `docs/` directory. No credentials or private
configuration belong in either repository.
