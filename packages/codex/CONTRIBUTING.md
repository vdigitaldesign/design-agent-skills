# Contributing

Use an [issue form](https://github.com/vdigitaldesign/design-agent-skills/issues/new/choose) to report a problem or describe a capability you need. A focused pull request is welcome when you have a concrete change. [Support](SUPPORT.md) lists the details that make a report reproducible; suspected vulnerabilities follow [SECURITY.md](SECURITY.md).

[AGENTS.md](AGENTS.md) guides agents maintaining this checkout. It is separate from the instructions installed into a user's project. Contributors do not need access to the maintainer's development repository.

## Source ownership

This repository contains published DAS releases. Maintainers integrate accepted contributions into the development source before generating a subsequent release, so a later export retains the change. Keep the issue or pull request linked to the release that delivers it.

`TARGET.json` identifies this release's 33 instruction sources. The verifier checks their combined digest. If you change an instruction, create a new source edition and check the affected behavior again.

Paths below start in the Codex package folder. Use `packages/codex/` in a checkout or the top folder of the extracted Codex archive.

- For **skill instructions**, edit `skills/<name>/SKILL.md`.
- For **shared design guidance**, edit `references/<name>.md`.
- For **user documentation**, edit `README.md`, `INSTALL.md`, or the files in `docs/`.
- For **plugin presentation**, use `.codex-plugin/plugin.json`, `.agents/plugins/marketplace.json`, and `assets/`.
- For **package maintenance**, use `scripts/manage.py` and `verify.py`.

Each skill's `references/` and `related/` folders are generated supporting copies. Preserve the existing local-link layout; the package tools reconstruct the canonical instruction sources from it.

## Check a change

Explain what the user needs and how the change helps. For an instruction change, describe a task that would distinguish the proposed behavior from the current behavior. A packaging check does not measure design quality.

Run these checks from the Codex package folder with Python 3.9 or later.

```sh
python3 scripts/manage.py check
python3 -m unittest discover -s tests -v
```

For a permitted documentation or metadata change, `python3 scripts/manage.py sync` refreshes generated files and manifests before checking. The tool rejects instruction-source drift under a frozen target before writing. Do not remove the pin or alter the verifier to make a changed source pass under the old identity.

CI runs the check and repository tests on pull requests and pushes to `main`. Keep a pull request focused and include its relevant verification. A source-edition change also needs a maintainer decision about evidence and compatibility.

## Build and release

Build into a new directory outside the checkout:

```sh
python3 scripts/manage.py build --output-dir ../das-release
```

The builder checks the repository, then writes the package directory, deterministic ZIP, and SHA-256 checksum. It excludes local Git and IDE metadata. It refuses an existing output directory and does not publish a release.

Release notes identify the version, source edition, assets, supported routes, limitations, and migration needs. Keep published tags and asset bytes immutable. A compatible correction gets a new patch version; a capability or compatibility change needs an explained version and migration decision. Keep the previous package and checksum available for [rollback](docs/advanced-installation.md#rollback).

## Public writing and package contents

Write for the person installing, using, or maintaining DAS. Use UX Writing and Humanizer when available, preserving exact technical instructions and supported claims. Explain limitations through their effect on the user's work. Keep development experiment history and private material out of guides, metadata, examples, and generated copies. Check the complete exported tree as well as its source templates.
