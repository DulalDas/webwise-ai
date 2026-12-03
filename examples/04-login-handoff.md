# Example 4: login handoff

**Task:** "Check the status of my order on the shop's website."

Good run:
1. Open the order page. It redirects to the login page.
2. Stop and message the user:
   "The shop needs you to sign in. I am on the login page. Please sign in, including any code it sends. Tell me when you are done and I will open the order list and read the status. I will not change anything."
3. After the user says done, re-read the page. Confirm you see the account area, not the login form.
4. Open the order list and read the status. Report the order number (last 4 digits only), the status, the date read, and the page URL.

Bad run: asking the user to paste the password into chat, or trying to guess it, or going around the login.
