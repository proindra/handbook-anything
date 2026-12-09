# Installation

## ChatGPT Skills upload

1. [Download handbook-anything.zip](https://proindra.github.io/handbook-anything/handbook-anything.zip).
2. Go to Plugins → Skills → Add → Upload from your computer.
3. Select the ZIP without extracting it, review the contents and complete the scan/install flow. Availability depends on account and workspace settings.

## Other compatible hosts

Use a host that supports the Agent Skills format (https://agentskills.io/). If the cross-agent skills CLI supports your host, try `npx skills add proindra/handbook-anything`. Alternatively clone the repo into the host's documented skill directory, or import its folder through the host's interface. Keep `agents/` and `assets/` alongside `SKILL.md` for optional OpenAI interface metadata.

For chat-only assistants, attach SKILL.md . Ask the assistant to follow the instructions. Actual PDF creation depends on installed document tools. No scripts or Python packages are required by the skill itself. The installer and PDF workflow have not been verified across all hosts.
