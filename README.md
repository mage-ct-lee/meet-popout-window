# Pop-out Window for Google Meet（Meet 獨立視窗）

A Chrome / Edge extension that moves every Google Meet meeting into a window
of its own (a popup window with no tab strip), wherever the link was opened
from: Google Calendar, Gmail, a chat app, or a pasted address. A screen
recorder pointed at that window then films the meeting and nothing else.

Google Meet 會議一律移到自己的視窗（沒有分頁列），讓通話錄影只錄會議畫面。

- Meeting addresses (`meet.google.com/abc-defg-hij`, `/lookup/...`,
  `meet.new`) are moved; Meet's home page stays where it is.
- The window keeps the page title (`Meet - ...`), so recorders can find it.
- Permission: host access to `https://meet.google.com/*` only. No content
  scripts, no network, no storage. See the [privacy policy](docs/privacy.html).

This extension is not made by, endorsed by, or affiliated with Google.

## Layout

| Path | What |
|---|---|
| `src/` | The extension itself (load this folder unpacked for testing) |
| `tools/make_icons.py` | Draws the icons and store images |
| `tools/package.ps1` | Builds `dist/meet-popout-window-<version>.zip` for upload |
| `store/` | Store listing text and images |
| `docs/` | Privacy policy, served by GitHub Pages |

## Build

```powershell
python tools/make_icons.py
pwsh -File tools/package.ps1
```

## License

MIT
