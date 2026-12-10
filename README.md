<p align="center">
  <img src="assets/banner.webp" alt="Handbook Anything — illustrated PDF handbook cover, contents page and revision mind map" width="100%">
</p>

<h1 align="center">handbook-anything</h1>

<p align="center">
  <strong>Anything you learn. One beautiful handbook.</strong>
</p>

<p align="center">
  <strong>Transform lectures, podcasts, screenshots, documents and scattered notes into beautifully illustrated, navigable, print-ready personal handbooks — with concept maps, worked examples and searchable PDF output.</strong>
</p>

<p align="center">
  <a href="https://github.com/proindra/handbook-anything/releases/latest"><img src="https://img.shields.io/github/v/release/proindra/handbook-anything?style=for-the-badge&color=7C3AED" alt="Latest release"></a>
  <a href="https://agentskills.io/"><img src="https://img.shields.io/badge/Agent_Skills-Open_Standard-7C3AED?style=for-the-badge" alt="Agent Skills open standard"></a>
  <a href="https://skills.sh/"><img src="https://img.shields.io/badge/Skills.sh-CLI_Ready-111827?style=for-the-badge" alt="Skills.sh CLI ready"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-0284C7?style=for-the-badge" alt="MIT license"></a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Notes_%E2%80%A2_Documents_%E2%80%A2_Screenshots-Input-0D9488?style=for-the-badge" alt="Learning material inputs">
  <img src="https://img.shields.io/badge/PDF_%E2%80%A2_Mind_Maps-Output-16A34A?style=for-the-badge" alt="Handbook PDF and mind map output">
  <img src="https://img.shields.io/badge/Instruction_Driven-No_Custom_Scripts-475569?style=for-the-badge" alt="No custom scripts required">
</p>

<p align="center">
  <a href="https://proindra.github.io/handbook-anything/">Website</a> ·
  <a href="https://github.com/proindra/handbook-anything/releases">Releases</a> ·
  <a href="#what-you-get">Features</a> ·
  <a href="#install">Install</a> ·
  <a href="#use">Usage</a> ·
  <a href="#sample-handbooks">Sample PDFs</a> ·
  <a href="docs/install.md">Documentation</a> ·
  <a href="CONTRIBUTING.md">Contributing</a> ·
  <a href="CHANGELOG.md">Changelog</a>
</p>

<p align="center"><strong>Learn → Organize → Visualize → Publish</strong></p>

---

## What you get

- Original illustrated covers and consistent A4 layout
- Clickable contents, bookmarks and return navigation
- Conceptual revision mind maps, not duplicated contents pages
- Organized notes, formulas, diagrams, examples and glossaries
- Visual quality checks and searchable PDF output where supported

## Install

### Install in ChatGPT Skills (recommended for eligible accounts)

1. **[Download for ChatGPT](https://github.com/proindra/handbook-anything/raw/refs/tags/v0.1.1/docs/handbook-anything.zip)** ([SHA-256 checksum](docs/handbook-anything.zip.sha256)).
2. Open ChatGPT → Plugins → Skills → Add → Upload from your computer.
3. Select the downloaded `handbook-anything.zip` as-is; do not extract it. Review the skill and complete installation after ChatGPT's scan.

Verify the ZIP against the published [SHA-256 checksum](docs/handbook-anything.zip.sha256) before installing. Review the local skill instructions and any security warnings yourself. See [security guidance](SECURITY.md). The skill does not fetch remote instructions or update itself at runtime.

Skill installation depends on account and workspace eligibility.

### Install via CLI

For hosts supported by the skills CLI, try:

```sh
npx skills add proindra/handbook-anything@v0.1.1 --skill handbook-anything
```

Or clone the repository into your host's documented skills directory:

```sh
git clone --branch v0.1.1 --depth 1 https://github.com/proindra/handbook-anything.git
```

Import the folder containing `SKILL.md` if your host supports folder-based skills.

### Use without installing a skill (no CLI required)

If ChatGPT Skills is unavailable on your account, or you use another AI assistant:

1. Download [SKILL.md](https://raw.githubusercontent.com/proindra/handbook-anything/v0.1.1/SKILL.md).
2. Attach the file to your AI conversation as instructions (not through the Skills installer).
3. Ask: **"Use Handbook Anything to turn my learning material into a complete illustrated PDF handbook."**

For direct installation in ChatGPT Skills, use the [Download for ChatGPT](https://github.com/proindra/handbook-anything/raw/refs/tags/v0.1.1/docs/handbook-anything.zip) ZIP instead. Do not extract it or upload the entire repository ZIP.

Alternatively, clone the repository or import the skill folder into a compatible assistant. PDF creation and image generation depend on your host's capabilities. See [installation notes](docs/install.md).

## Use

Ask your assistant:

> Turn my lecture notes into a complete handbook. Wait until I say done, then organize everything and create an illustrated PDF with a conceptual revision map.

Other inputs: meeting notes, research summaries, podcast screenshots, exam revision notes and personal study material.

## Sample handbooks

Explore the DBMS Handbook as a sample of the output style. It is an A4 PDF with selectable text, clickable contents, concept maps, bookmarks and matched covers.

| Sample | Topics | Pages |
| --- | --- | --- |
| [DBMS Handbook](examples/DBMS_Handbook.pdf) | Database foundations, ER modeling, SQL, exam practice and revision | 36 |

This public sample is an illustrative output, not a runtime dependency.

## Structure

```text
handbook-anything/
├── SKILL.md
├── agents/
│   └── openai.yaml
├── assets/
│   ├── handbook-icon.svg
│   ├── banner.webp
│   ├── banner-animated-v3.gif
│   └── dbms-cover.webp
├── examples/
│   └── DBMS_Handbook.pdf
├── docs/
│   ├── install.md
│   ├── index.html
│   ├── favicon.svg
│   ├── sitemap.xml
│   ├── handbook-anything.zip
│   └── handbook-anything.zip.sha256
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

First-time contributors, students, educators, and experienced developers are all welcome. No coding experience is necessary to help with documentation, testing, or feedback.

- Start with a [good first issue](https://github.com/proindra/handbook-anything/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22).
- Comment on the issue before starting so we can coordinate.
- Read the [contribution guidelines](CONTRIBUTING.md), then fork the repository and open a small pull request.
- Share ideas, compatibility findings, and sample output through [GitHub Issues](https://github.com/proindra/handbook-anything/issues).

The skill is self-contained in `SKILL.md`; no scripts or additional templates are required. Every thoughtful contribution is appreciated!

## License

[MIT](LICENSE) © 2026 [proindra](https://github.com/proindra).
