# Security Policy

<b>English</b> · <a href="i18n/SECURITY.de.md">Deutsch</a>
<br /><br />

## Reporting a vulnerability

Please report privately through GitHub's
[private vulnerability reporting](https://github.com/Ollornog/FOM-LaTeX/security/advisories/new)
or by mail to mail@ollornog.de rather than opening a public issue. Expect a first reply within
14 days.

## Scope

This is a LaTeX document class with example files and a shell script. Relevant are problems that
can harm someone who builds a thesis with it, for example:

- code in the class or in `scripts/check-thesis.sh` that runs commands or reads files beyond the
  build directory;
- a build that sends data anywhere (the template loads nothing from the network).

The template does not need `--shell-escape`. Do not enable it for this template.

<br /><br />
<p align="right"><img src="docs/logo.png" alt="FOM-LaTeX" width="60" height="60"></p>
