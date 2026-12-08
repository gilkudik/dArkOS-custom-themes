# Art Book Next for dArkOS

A port of [Art Book Next](https://github.com/anthonycaccese/art-book-next-es) (by Anthony Caccese) to
**dArkOS** (EmulationStation-fcamod). Tested on the **MiniLoong Pocket 1** (960×720); designed for any
**4:3** dArkOS device.
See [NOTICE.md](NOTICE.md) for attribution and license (CC BY-NC-SA 4.0).

Two variants:

| Theme folder | System artwork |
| -- | -- |
| `es-theme-art-book-next-es` | Default |
| `es-theme-art-book-next-es-noir` | Noir |

## Screenshots

Captured on a MiniLoong Pocket 1 (960×720). The two variants differ only in the system view artwork;
the game list and menu are identical.

| Default: system view | Noir: system view |
| -- | -- |
| ![Default system view](screenshots/default-neogeo-system.jpg) | ![Noir system view](screenshots/noir-snes-system.jpg) |

| Noir: Last Played collection | Game list with media |
| -- | -- |
| ![Noir Last Played](screenshots/noir-lastplayed-system.jpg) | ![Game list](screenshots/gamelist.jpg) |

| Main menu |
| -- |
| ![Main menu](screenshots/menu.jpg) |

## Install

1. Download the zips from the Releases page (or build them, below).
2. Unzip into the `themes` folder of the device (`/roms/themes/` on dArkOS), so you get
   `/roms/themes/es-theme-art-book-next-es/theme.xml`.
3. In EmulationStation: Menu → UI Settings → Theme Set → pick the theme.

## What it includes

System view with the angled artwork carousel and centered logo, the dark game list with the system
logo on top, and the detailed view (video or image plus description). Clock and battery indicator use
the ES defaults (colored to match). Collections (All Games, Favorites, Last Played, …) have artwork.

## Differences from the original

- Fixed 4:3 layout and default colors/fonts; no theme options (the original's options need a newer ES).
- No release-date, rating or play-count row in the game list.
- The help bar is hidden, because its prompts are decided by ES, not the theme.
- English only.
- Only tested on the MiniLoong Pocket 1 running dArkOS. The layout uses screen-relative positions, so other
  4:3 screens should look the same, but they are untested. 16:9, 3:2 and square screens are not supported.
- The system list (`systems.txt`) comes from the MiniLoong's dArkOS build; a system missing from it gets
  no artwork or logo until it is added.

Tried it on another device? Please open an issue with the device, screen resolution and a screenshot.

## Build

```bash
pip install fonttools
python3 build.py        # clones the original repo to ./upstream, writes ./dist/*.zip
```

`theme.xml` is the single hand-written layout shared by both variants. `systems.txt` lists the dArkOS
system theme names that get artwork and logos; `fullnames.txt` names the systems whose logo has to be
generated.
