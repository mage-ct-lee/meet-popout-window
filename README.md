# Meeting Pop-out Window（會議獨立視窗）

A Chrome / Edge extension that moves every web meeting — Google Meet, Zoom,
Microsoft Teams, Webex — into a window of its own (a popup window with no
tab strip), wherever the link was opened from: a calendar, an email, a chat
app, or a pasted address. A screen recorder pointed at that window then
films the meeting and nothing else.

Google Meet、Zoom、Microsoft Teams、Webex 網頁版會議一律移到自己的視窗（沒有
分頁列），讓通話錄影只錄會議畫面。

| Service | Moved | Left alone |
| --- | --- | --- |
| Google Meet | `meet.google.com/abc-defg-hij`, `/lookup/...` (and `meet.new`) | Meet home page |
| Zoom | web client `*.zoom.us/wc/...` | `/j/...` launcher page (hands off to the Zoom app), home page |
| Teams | `/l/meetup-join/...`, `/meet/...`, `/light-meetings/...`, the launcher page when it launches a meeting; `teams.live.com/meet/...` | `/v2/` app, chats |
| Webex | `*.webex.com/meet/...`, `/<site>/j.php?MTID=...`, `/wbxmjs/joinservice/...` | home and dashboard pages |

- Once a meeting is in its own window it stays there, even if the page
  later redirects to an address that would not match.
- The window keeps the page title (`Meet - ...`, `... | Microsoft Teams`),
  so recorders can find it.
- Permissions: host access to the four meeting sites only. No content
  scripts, no network, no storage. See the [privacy policy](PRIVACY.md).

Not made by, endorsed by, or affiliated with Google, Zoom, Microsoft or
Cisco.

## Layout

| Path | What |
| --- | --- |
| `src/` | The extension itself (load this folder unpacked for testing) |
| `tests/` | Which addresses count as meetings: `node --test tests/` |
| `tools/make_icons.py` | Draws the icons and store images |
| `tools/package.ps1` | Builds `dist/meet-popout-window-<version>.zip` for upload |
| `store/` | Store listing text and images |
| `PRIVACY.md` | Privacy policy (linked from both stores) |

## Build

```powershell
node --test tests/
python tools/make_icons.py
pwsh -File tools/package.ps1
```

## License

MIT
