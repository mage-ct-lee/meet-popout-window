// Move every Google Meet meeting tab into a window of its own (a popup
// window: no tab strip), wherever the link came from: Google Calendar,
// Gmail, a chat app, a pasted address, so a screen recorder pointed at that
// window films the meeting and nothing else. The tab keeps its own title
// ("Meet - ..."), which recorders use to find the window.
//
// Needs only host access to meet.google.com: that is enough to see the
// address of Meet tabs and to query them; other tabs are never read.
//
// A meeting address is meet.google.com/abc-defg-hij (also /lookup/... and
// meet.new, which redirect to one); Meet's home page stays where it is.

const MEETING = /^https:\/\/meet\.google\.com\/(lookup\/|[a-z]{3}-[a-z]{4}-[a-z]{3}\b)/;
const moving = new Set();

async function popOut(tab) {
  if (!tab || !tab.url || !MEETING.test(tab.url) || moving.has(tab.id)) return;
  const win = await chrome.windows.get(tab.windowId, { populate: true });
  if (win.type === "popup" && win.tabs.length === 1) return;  // already alone
  moving.add(tab.id);
  try {
    const width = Math.max(1280, Math.round((win.width || 1600) * 0.8));
    const height = Math.max(800, Math.round((win.height || 1000) * 0.85));
    await chrome.windows.create({
      tabId: tab.id, type: "popup", focused: true,
      width, height,
      left: (win.left || 0) + 40, top: (win.top || 0) + 40,
    });
  } catch (e) {
    console.warn("Meet pop-out failed", e);
  } finally {
    moving.delete(tab.id);
  }
}

chrome.tabs.onUpdated.addListener((tabId, info, tab) => {
  if (info.url || info.status === "complete") popOut(tab);
});

// Meetings already open when the browser or the extension starts.
async function sweep() {
  for (const tab of await chrome.tabs.query({ url: "https://meet.google.com/*" })) {
    popOut(tab);
  }
}
chrome.runtime.onStartup.addListener(sweep);
chrome.runtime.onInstalled.addListener(sweep);
