# Example 9: a CAPTCHA appears

**Task:** "Check my parcel's status on the courier site."

1. You enter the tracking number. A CAPTCHA appears.
2. Stop. Do not try to solve it, use a solving service, or reload repeatedly.
3. Message the user:
   "The courier's site is asking for a CAPTCHA before it shows tracking. Please solve it on the page I have open (or open <URL> yourself). Tell me when it is done and I will read the status. If you prefer, tell me the status you see and I will help interpret it."
4. After the user says done, re-read the page and confirm that tracking events are visible.
5. Report the last event, its date and place, and the page URL. Do not predict delivery dates the site does not state.
