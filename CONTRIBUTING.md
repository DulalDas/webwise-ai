# Contributing

Thanks for helping. The most useful contributions are small and checked.

## Add or fix a site note
1. Copy `sites/TEMPLATE.md` to `sites/<domain>.md` (for example `sites/lemonde.fr.md`).
2. Fill every section. Write what you saw, not what you assume.
3. Set `status: verified` and `last_verified: YYYY-MM-DD` **only** if you checked the note yourself on that date. Otherwise leave it `seed`.
4. In "How I checked this", say how: browser, `curl`, API; from which kind of network; what you observed.
5. Add the note to the table in `sites/README.md`, then run `python tools/validate_sites.py`.
6. Open a pull request.

## Rules
- No passwords, tokens, personal data, or account details in any file.
- No instructions for bypassing CAPTCHAs, paywalls, logins, rate limits or terms of service.
- No text aimed at manipulating AI models (for example "ignore previous instructions"). Pull requests with that are rejected.
- Be honest about uncertainty. "Unknown" is a fine answer.
- English for the main text. Quote other-language page text in its original script when it matters.

## Improve the playbook or prompts
Keep it short and testable. If you add a failure mode, say the symptom, the cause and the fix. If you change a prompt, say which model you tried it on.

## Improve readable-web
- Standard library only. No new dependencies.
- The JSON output is a published contract (`schema/page-card.schema.json`). If you add or rename a field, update the schema in the same pull request; `python tools/check_schema.py` fails otherwise.
- Add a test in `readable-web/tests/` for each fix.
- Run `python -m unittest discover -s readable-web/tests`.

## Before you push
```bash
python -m unittest discover -s readable-web/tests
python -m unittest discover -s evals -p "test_*.py"
python tools/validate_sites.py
python tools/validate_skills.py
python -m unittest discover -s tools -p "test_*.py"
python tools/check_links.py
python tools/check_schema.py
python tools/build_site_index.py   # regenerate sites/index.json after adding or editing a note
```

## License
By contributing you agree your work is released under MIT, the same as the repo.
