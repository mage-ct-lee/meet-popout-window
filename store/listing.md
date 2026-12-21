# Store listing text

Paste these into the Chrome Web Store Developer Dashboard and Edge Partner
Center. The same zip (`tools/package.ps1`) goes to both.

## Category

Chrome: Productivity → Tools. Edge: Productivity.

## Languages

Default English; Traditional Chinese (zh_TW) listing as well.

## Name and short description (from manifest)

- en: Meeting Pop-out Window (Meet, Zoom, Teams, Webex) — Moves Google Meet,
  Zoom, Teams and Webex web meetings into a window of their own, so screen
  recorders capture only the meeting.
- zh_TW: 會議獨立視窗（Meet、Zoom、Teams、Webex）— Google Meet、Zoom、
  Microsoft Teams、Webex 網頁版會議一律移到自己的視窗（沒有分頁列），讓通話錄影只錄會議畫面。

## Detailed description — en

Opens every web meeting in a window of its own: Google Meet, Zoom (web
client), Microsoft Teams and Webex.

Whether you join from a calendar, an email, a chat app or a pasted link, the
meeting tab is moved into a separate popup window with no tab strip. Your
other tabs stay where they were.

Why:
• Screen recorders and window-capture tools can record just the meeting
  window, not your whole browser.
• Switching tabs in your main window never hides or replaces the meeting.
• The meeting window keeps its normal title, so tools that look for it by
  title still find it.

What it does not do:
• It only acts on meeting pages. Home pages, chat pages and Zoom's "open in
  the app" page are left alone.
• It reads no page content, makes no network requests and stores nothing.
  Its only permissions are access to the four meeting sites.

Open source (MIT): https://github.com/mage-ct-lee/meet-popout-window

Not made by, endorsed by, or affiliated with Google, Zoom, Microsoft or
Cisco. Google Meet, Zoom, Microsoft Teams and Webex are trademarks of their
respective owners.

## Detailed description — zh_TW

讓每場網頁會議都在自己的視窗開啟：Google Meet、Zoom（網頁版）、Microsoft
Teams、Webex。

不論從行事曆、Email、聊天軟體或貼上的連結加入，會議分頁都會移到一個沒有分頁列的
獨立視窗，其他分頁維持原位。

用途：
• 螢幕錄影或視窗擷取工具可以只錄會議視窗，不會錄到整個瀏覽器。
• 在主視窗切換分頁，不會把會議蓋掉或換掉。
• 會議視窗保留原本的標題，依標題找視窗的工具照樣找得到。

不會做的事：
• 只處理會議頁；首頁、聊天頁、Zoom「用 App 開啟」頁都不動。
• 不讀網頁內容、不連網、不儲存任何資料；權限只有四個會議網站的存取權。

開放原始碼（MIT）：https://github.com/mage-ct-lee/meet-popout-window

本擴充功能並非 Google、Zoom、Microsoft 或 Cisco 製作，亦未獲其背書或與其有關聯。
Google Meet、Zoom、Microsoft Teams、Webex 為各自所有者的商標。

## Privacy practices (Chrome "Privacy" tab)

- Single purpose: Move web meeting tabs (Google Meet, Zoom, Microsoft Teams,
  Webex) into a window of their own so the meeting can be recorded or kept
  visible on its own.
- Host permission justification (meet.google.com, *.zoom.us,
  teams.microsoft.com, teams.live.com, *.webex.com): Needed to read the
  address of tabs on these meeting sites, to tell a meeting page from a home
  or chat page and move only meeting tabs into their own window. No page
  content is read and no script is injected.
- Remote code: No, I am not using remote code.
- Data usage: no box ticked (collects no user data). Tick all three
  certifications (not sold, not used for unrelated purposes, not used for
  creditworthiness).
- Privacy policy URL: https://github.com/mage-ct-lee/meet-popout-window/blob/main/PRIVACY.md

## Edge "Notes for certification"

No account or setup needed. To test: open a Google Meet meeting link
(meet.google.com/xxx-xxxx-xxx) or a Zoom web-client link
(zoom.us/wc/<meeting id>/join) in a normal window; the tab moves into its
own popup window. Home pages (meet.google.com, zoom.us) are not moved.

## Images

- Icon 128×128: `src/icons/icon128.png`
- Edge logo 300×300: `store/logo300.png`
- Chrome small promo tile 440×280: `store/promo440x280.png`
- Screenshots 1280×800: `store/screenshot-*.png` (at least one required)
