# Handbook Anything

**Anything you learn. One beautiful handbook.**

![License](https://img.shields.io/badge/license-MIT-blue) ![Agent Skills](https://img.shields.io/badge/Agent%20Skills-open%20format-green)

Turn lectures, podcasts, screenshots, documents and scattered notes into illustrated, navigable, print-ready personal handbooks.

**Learn → Organize → Visualize → Publish**

## What you get

- Original illustrated covers and consistent A4 layout
- Clickable contents, bookmarks and return navigation
- Conceptual revision mind maps, not duplicated contents pages
- Organized notes, formulas, diagrams, examples and glossaries
- Visual quality checks and searchable PDF output where supported

## Install

For hosts supported by the skills CLI, try:

```sh
npx skills add proindra/handbook-anything
```

Or clone the repository into your host's documented skills directory:

```sh
git clone https://github.com/proindra/handbook-anything.git
```

Import the folder containing SKILL.md if your host supports folder-based skills. Otherwise, attach SKILL.md as instructions in your chat. See [installation notes](docs/install.md).

## Use

Ask your assistant:

> Turn my lecture notes into a complete handbook. Wait until I say done, then organize everything and create an illustrated PDF with a conceptual revision map.

Other inputs: meeting notes, research summaries, podcast screenshots, exam revision notes and personal study material.

## Structure

```text
handbook-anything/
├── SKILL.md
├── agents/
│   └── openai.yaml
├── scripts/
│   └── validate_skill.py
├── references/
│   └── quality-checklist.md
├── assets/
│   ├── handbook-outline.md
│   └── handbook-icon.svg
├── examples/
│   └── sample-notes.md
├── docs/
│   └── install.md
├── .github/
│   ├── ISSUE_TEMPLATE/
│   │   ├── bug_report.md
│   │   └── feature_request.md
│   └── pull_request_template.md
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── SECURITY.md
├── CHANGELOG.md
├── LICENSE
└── README.md
```

## Requirements and limitations

This is an instruction-driven skill, not a standalone PDF engine. PDF rendering, images, file access and interactive navigation depend on the host. Installation commands are not tested on every host. Use source material you have permission to process; do not commit private notes or copyrighted source collections.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Run the optional Python 3 package check:

```sh
python3 scripts/validate_skill.py
```

## License

[MIT](LICENSE) © 2026 [proindra](https://github.com/proindra).
