# Installation

Use a host that supports the Agent Skills format (https://agentskills.io/). If the cross-agent skills CLI supports your host, try `npx skills add proindra/handbook-anything`. Alternatively clone the repo into the host's documented skill directory, or import its folder through the host's interface. Keep `agents/` and `assets/` alongside `SKILL.md` for optional OpenAI interface metadata.

For chat-only assistants, attach SKILL.md . Ask the assistant to follow the instructions. Actual PDF creation depends on installed document tools. No scripts or Python packages are required by the skill itself. The installer and PDF workflow have not been verified across all hosts.
