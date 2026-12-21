// Move every web meeting tab (Google Meet, Zoom, Microsoft Teams, Webex)
// into a window of its own (a popup window: no tab strip), wherever the
// link came from: a calendar, an email, a chat app, a pasted address, so a
// screen recorder pointed at that window films the meeting and nothing
// else. The tab keeps its own page title ("Meet - ...", "... | Microsoft
// Teams", "Zoom ...", "Webex ..."), which recorders use to find the window.
//
// Only meeting pages move; home pages, chat pages and Zoom's /j/ launcher
// page (which only hands the meeting to the Zoom app) stay where they are.
// Once a tab is in its own window it stays there even if the meeting later
// redirects to an address that would not match (Teams /v2/, for example).
//
// Needs only host access to the meeting sites: that is enough to see the
// address of their tabs and to query them; other tabs are never read.

const MEETINGS = [
  // Google Meet: abc-defg-hij, /lookup/... (meet.new redirects to one)
  /^https:\/\/meet\.google\.com\/(lookup\/|[a-z]{3}-[a-z]{4}-[a-z]{3}\b)/,
  // Zoom web client: zoom.us/wc/..., us02web.zoom.us/wc/123456789/join
  /^https:\/\/([a-z0-9-]+\.)*zoom\.us\/wc\//,
  // Microsoft Teams (work and personal). Meeting links are redirected by the
  // server to the "join on the web or in the app" launcher page before the
  // tab ever shows the original address, so that page counts when it is
  // launching a meeting (not a chat).
  /^https:\/\/teams\.microsoft\.com\/(l\/meetup-join\/|meet\/|light-meetings\/)/,
  /^https:\/\/teams\.live\.com\/meet\//,
  /^https:\/\/teams\.(microsoft|live)\.com\/dl\/launcher\/launcher\.html\?[^#]*(type=meet|meetup-join)/,
  // Webex: site.webex.com/meet/..., /<site>/j.php?MTID=..., join service,
  // web.webex.com/meet/...
  /^https:\/\/([a-z0-9-]+\.)*webex\.com\/(meet\/|wbxmjs\/joinservice\/|[^/?#]+\/j\.php\?([^#]*&)?MTID=)/,
];

// Every site above, for tabs.query when sweeping already open tabs.
const SITES = [
  "https://meet.google.com/*",
  "https://*.zoom.us/*",
  "https://teams.microsoft.com/*",
  "https://teams.live.com/*",
  "https://*.webex.com/*",
];

const isMeeting = (url) => !!url && MEETINGS.some((re) => re.test(url));
const moving = new Set();

async function popOut(tab) {
  if (!tab || !isMeeting(tab.url) || moving.has(tab.id)) return;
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
    console.warn("Meeting pop-out failed", e);
  } finally {
    moving.delete(tab.id);
  }
}

chrome.tabs.onUpdated.addListener((tabId, info, tab) => {
  if (info.url || info.status === "complete") popOut(tab);
});

// Meetings already open when the browser or the extension starts.
async function sweep() {
  for (const tab of await chrome.tabs.query({ url: SITES })) {
    popOut(tab);
  }
}
chrome.runtime.onStartup.addListener(sweep);
chrome.runtime.onInstalled.addListener(sweep);
