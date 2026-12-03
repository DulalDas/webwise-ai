# Security policy

## What counts
- A bug in `readable-web` that could harm a user (for example a crash on hostile input, unsafe handling of a URL or file, or output that makes it easier for page content to smuggle in instructions).
- Guidance in the playbook or prompts that would lead an agent into an unsafe action.
- A file in this repo that contains a secret or private data.

## How to report
Use GitHub's private reporting: open the **Security** tab of this repository and choose **Report a vulnerability**. Please do not post details in a public issue.

If that option is not available, open a public issue that says only "security report, please contact me" without details, and the maintainer will reach out.

Include what you did, what you expected, what happened, and your Python version.

## What to expect
This is a volunteer project. The maintainer will try to acknowledge reports within a week and will credit reporters who want credit. There is no bug bounty.

## Supported versions
Only the latest commit on `main`.

## Not in scope
- The prompt-injection test in `evals/` is a deliberately harmless test page.
- Websites described in site notes. Report their problems to the sites.
