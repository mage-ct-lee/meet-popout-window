# Store listing text

Paste these into the Chrome Web Store Developer Dashboard and Edge Partner
Center. The same zip (`tools/package.ps1`) goes to both.

## Category

Chrome: Productivity → Tools. Edge: Productivity.

## Languages

Default English; Traditional Chinese (zh_TW) listing as well.

## Short description (from manifest, ≤132 chars)

- en: Moves every Google Meet meeting into a window of its own, with no tab
  strip, so screen recorders capture only the meeting.
- zh_TW: Google Meet 會議一律移到自己的視窗（沒有分頁列），讓通話錄影只錄會議畫面。

## Detailed description — en

Opens every Google Meet meeting in a window of its own.

Whether you join from Google Calendar, Gmail, a chat app or a pasted link,
the meeting tab is moved into a separate popup window with no tab strip.
Your other tabs stay where they were.

Why:
• Screen recorders and window-capture tools can record just the meeting
  window, not your whole browser.
• Switching tabs in your main window never hides or replaces the meeting.
• The meeting window keeps its normal title ("Meet - …"), so tools that look
  for it by title still find it.

What it does not do:
• It only acts on meeting addresses (meet.google.com/abc-defg-hij). Meet's
  home page is left alone.
• It reads no page content, makes no network requests and stores nothing.
  Its only permission is access to meet.google.com.

Open source (MIT): https://github.com/mage-ct-lee/meet-popout-window

Not made by, endorsed by, or affiliated with Google. Google Meet is a
trademark of Google LLC.

## Detailed description — zh_TW

讓每場 Google Meet 會議都在自己的視窗開啟。

不論從 Google 日曆、Gmail、聊天軟體或貼上的連結加入，會議分頁都會移到一個沒有分頁列的
獨立視窗，其他分頁維持原位。

用途：
• 螢幕錄影或視窗擷取工具可以只錄會議視窗，不會錄到整個瀏覽器。
• 在主視窗切換分頁，不會把會議蓋掉或換掉。
• 會議視窗保留原本的標題（「Meet - …」），依標題找視窗的工具照樣找得到。

不會做的事：
• 只處理會議網址（meet.google.com/abc-defg-hij），Meet 首頁不動。
• 不讀網頁內容、不連網、不儲存任何資料；唯一權限是 meet.google.com 的存取權。

開放原始碼（MIT）：https://github.com/mage-ct-lee/meet-popout-window

本擴充功能並非 Google 製作，亦未獲 Google 背書或與其有關聯。Google Meet 是 Google LLC 的商標。

## Privacy practices (Chrome "Privacy" tab)

- Single purpose: Move Google Meet meeting tabs into a window of their own so
  the meeting can be recorded or kept visible on its own.
- Host permission justification (https://meet.google.com/*): Needed to read
  the address of Google Meet tabs, to tell a meeting address from Meet's home
  page and move only meeting tabs into their own window. No page content is
  read and no script is injected.
- Remote code: No, I am not using remote code.
- Data usage: no box ticked (collects no user data). Tick all three
  certifications (not sold, not used for unrelated purposes, not used for
  creditworthiness).
- Privacy policy URL: https://mage-ct-lee.github.io/meet-popout-window/privacy.html

## Edge "Notes for certification"

No account or setup needed. To test: open any Google Meet meeting link
(e.g. meet.google.com/xxx-xxxx-xxx from a calendar invite) in a normal
window; the tab moves into its own popup window. Meet's home page
(meet.google.com) is not moved.

## Images

- Icon 128×128: `src/icons/icon128.png`
- Edge logo 300×300: `store/logo300.png`
- Chrome small promo tile 440×280: `store/promo440x280.png`
- Screenshots 1280×800: `store/screenshot-*.png` (at least one required)
