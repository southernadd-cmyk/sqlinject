# SQL Injection Lab

A browser-only educational lab for exploring SQL queries and comparing unsafe string construction with parameterised queries. Uses fictional data only. No backend, real accounts or external targets. GitHub Pages hosting.

## Classroom use

- [Live lab](https://southernadd-cmyk.github.io/sqlinject/)
- [Student worksheet](student-worksheet.md)
- [Teacher answer sheet](teacher-answers.md)

Eleven tracked activities cover product search, apostrophes, parameterised queries, fictional login, schema inspection, COUNT and JOIN, plus isolated confidentiality, integrity and availability impact demonstrations. The default mode is parameterised. The intentionally unsafe comparison uses only a disposable browser-local SQLite database. Progress is stored in localStorage and is not assessment-grade evidence.

## Deployment

Set Settings > Pages > Source to GitHub Actions. The workflow installs pinned sql.js, builds the static site and runs Chromium regression tests before deployment. No server-side database or API key is required.

## Accessibility

Native labelled controls, keyboard focus indicators, skip link, status announcements, text-based challenge completion and responsive layout are included. Automated tests exercise a mobile viewport; this is not a full WCAG conformance audit.
