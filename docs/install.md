# Installation

## ChatGPT Skills upload

1. [Download the v0.1.1 ZIP](https://github.com/proindra/handbook-anything/raw/refs/tags/v0.1.1/docs/handbook-anything.zip).
2. Verify its SHA-256 against [the published checksum](handbook-anything.zip.sha256). On Windows PowerShell: `Get-FileHash .\handbook-anything.zip -Algorithm SHA256`. On Linux/macOS: `shasum -a 256 handbook-anything.zip`. Compare the whole digest; do not install if it differs.
3. Go to Plugins → Skills → Add → Upload from your computer.
4. Select the ZIP without extracting it, review the contents and complete the scan/install flow. Availability depends on account and workspace settings.

## Other compatible hosts

Use a host supporting the Agent Skills format. For compatible skills CLI hosts, select the version explicitly: `npx skills add proindra/handbook-anything@v0.1.1 --skill handbook-anything`. Alternatively clone the tagged repository with `git clone --branch v0.1.1 --depth 1 https://github.com/proindra/handbook-anything.git` and import the folder containing SKILL.md. Keep agents/ and assets/ for optional OpenAI interface metadata.

For chat-only assistants, attach the reviewed local SKILL.md as instructions. Actual PDF creation depends on host tools. No scripts or Python packages are required by the skill itself.

The repository and GitHub Pages are maintainer-controlled distribution channels, not runtime dependencies. Installation is a user-initiated operation; the installed skill never downloads or executes remote instructions or updates itself. Version tags and checksums help identify the intended artifact but are not independent proof of publisher identity. Review source and audit warnings before installation. See [SECURITY.md](../SECURITY.md).
