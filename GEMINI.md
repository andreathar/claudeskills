# Gemini Project Context: Claude Skills Repository

## Directory Overview

This repository is a collection of "Skills" designed to extend the capabilities of the Anthropic Claude AI. It is not a traditional, monolithic software project but rather a structured knowledge base where each top-level directory represents a distinct, self-contained skill.

The primary purpose of this repository is to serve as a set of examples and references for developers looking to create their own custom skills. It includes a variety of skills ranging from creative tasks (e.g., `algorithmic-art`) to technical utilities (e.g., `webapp-testing`) and document manipulation (`document-skills`).

## Key Files & Structure

The core concept is the "Skill," which is defined by a specific directory structure and a manifest file.

*   `agent_skills_spec.md`: This is the most important file for understanding the project's architecture. It defines the technical specification for a valid skill, detailing the required files and metadata.
*   `SKILL.md`: Every skill directory **must** contain this file. It acts as the skill's manifest and entry point.
    *   **YAML Frontmatter:** The file begins with YAML frontmatter containing at least a `name` and a `description`. This metadata is used by the agent to identify and understand when to use the skill.
    *   **Markdown Body:** The rest of the file contains instructions, examples, and guidelines in Markdown format for the AI to follow when the skill is active.
*   `template-skill/`: This directory serves as a minimal, boilerplate example for creating a new skill.
*   `README.md`: Provides a high-level, user-friendly introduction to the repository and the concept of skills.

## Usage

The contents of this directory are intended to be used as a reference for building new AI agent capabilities. There is no central build script or single command to run the entire project.

**Development Workflow:**

1.  To create a new skill, copy the `template-skill` directory.
2.  Rename the directory to match the skill's `name` (e.g., `my-new-skill`).
3.  Edit the `SKILL.md` file:
    *   Update the `name` and `description` in the YAML frontmatter.
    *   Add detailed instructions, examples, and guidelines for the AI in the markdown body.
4.  Add any necessary scripts, templates, or other resources to the skill's directory.

The skills within this repository can be loaded into compatible Claude environments (like Claude Code or via the API) to augment the AI's performance on specialized tasks.
