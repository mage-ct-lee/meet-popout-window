// Check which addresses the extension treats as meetings.
// Run: node --test tests/
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

// background.js is a service worker script, not a module: pull out the
// MEETINGS array and evaluate just that.
const src = readFileSync(new URL("../src/background.js", import.meta.url), "utf8");
const block = src.match(/const MEETINGS = (\[[\s\S]*?\n\]);/)[1];
const MEETINGS = eval(block);
const isMeeting = (url) => MEETINGS.some((re) => re.test(url));

const MOVE = [
  "https://meet.google.com/abc-defg-hij",
  "https://meet.google.com/abc-defg-hij?authuser=1",
  "https://meet.google.com/lookup/abcdef",
  "https://zoom.us/wc/123456789/join",
  "https://us02web.zoom.us/wc/123456789/join?pwd=x",
  "https://app.zoom.us/wc/join/123456789",
  "https://teams.microsoft.com/l/meetup-join/19%3ameeting_abc%40thread.v2/0?context=x",
  "https://teams.microsoft.com/meet/123456789?p=abc",
  "https://teams.microsoft.com/light-meetings/launch?agent=web",
  "https://teams.live.com/meet/9876543210",
  "https://teams.microsoft.com/dl/launcher/launcher.html?url=%2F_%23%2Fmeet%2F123%3Fp%3Dabc&type=meet&directDl=true",
  "https://teams.microsoft.com/dl/launcher/launcher.html?url=%2F_%23%2Fl%2Fmeetup-join%2F19%3Ameeting&type=meetup-join",
  "https://acme.webex.com/meet/jdoe",
  "https://acme.webex.com/acme/j.php?MTID=m0123456789abcdef",
  "https://acme.webex.com/acme/j.php?RGID=r1&MTID=m01",
  "https://acme.webex.com/wbxmjs/joinservice/sites/acme/meeting/download/abc",
  "https://web.webex.com/meet/abc123",
];

const STAY = [
  "https://meet.google.com/",
  "https://meet.google.com/landing",
  "https://zoom.us/",
  "https://zoom.us/j/123456789",          // launcher page: hands off to the app
  "https://us02web.zoom.us/j/123456789?pwd=x",
  "https://zoom.us/signin",
  "https://teams.microsoft.com/",
  "https://teams.microsoft.com/v2/",
  "https://teams.live.com/v2/",
  "https://teams.microsoft.com/dl/launcher/launcher.html?url=%2F_%23%2Fl%2Fchat%2F0%2F0&type=chat",
  "https://acme.webex.com/",
  "https://acme.webex.com/webappng/sites/acme/dashboard",
  "https://web.webex.com/",
  "https://notzoom.us.example.com/wc/1",
  "https://evilwebex.com/meet/x",
  "https://example.com/?u=https://meet.google.com/abc-defg-hij",
];

for (const url of MOVE) test(`moves ${url}`, () => assert.ok(isMeeting(url)));
for (const url of STAY) test(`leaves ${url}`, () => assert.ok(!isMeeting(url)));
