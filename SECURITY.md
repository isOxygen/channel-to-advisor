# Reporting a vulnerability

Use [GitHub private reporting](https://github.com/yuri-pontes/channel-to-advisor/security/advisories/new) if available. Otherwise open an issue titled “Private security contact requested” with no sensitive details. Wait for a private channel before sharing reproduction steps.

Include the affected revision, operating system, Python version, impact and a minimal synthetic example. Remove credentials, cookies, proxy addresses, private transcripts and customer data. Please coordinate disclosure with the maintainer.

## Running the pipeline

Treat captions, titles and generated notes as untrusted input. Give agents read access only to the material they need. Keep credentials out of their environment and review generated output before running commands. Work in a fresh directory and review third-party changes before executing their code.

Fixes target the latest version on main. Older releases have no separate support branch.
