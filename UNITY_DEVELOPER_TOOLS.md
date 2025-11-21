# Unity Developer Tools for Claude

A comprehensive collection of Claude Skills and MCP tools for Unity game development.

## Overview

This collection provides Unity developers with AI-powered tools for:
- **Project Analysis** - Validate structure, detect issues, optimize organization
- **Scene Management** - Parse scenes, find missing references, optimize performance
- **Code Quality** - Enforce C# standards, detect anti-patterns, improve performance
- **Asset Optimization** - Optimize textures, models, audio for all platforms
- **Build Pipeline** - Configure builds, generate CI/CD, analyze build size
- **Testing** - Create tests, improve coverage, test frameworks
- **ECS/DOTS** - Migrate to DOTS, optimize with Jobs and Burst
- **MCP Integration** - Programmatic access to all analysis tools

## Skills Included

### 1. unity-project-analyzer
**Purpose:** Comprehensive Unity project analysis and validation

**Features:**
- Project structure validation
- Assembly definition analysis
- Meta file integrity checking
- Dependency graph analysis
- Anti-pattern detection

**Usage:** "Analyze my Unity project at /path/to/project"

---

### 2. unity-scene-manager
**Purpose:** Scene file analysis and optimization

**Features:**
- YAML scene parsing
- Missing reference detection
- GameObject hierarchy analysis
- Performance bottleneck identification
- Scene documentation generation

**Usage:** "Analyze the MainMenu scene and find missing references"

---

### 3. unity-code-standards
**Purpose:** C# code review for Unity best practices

**Features:**
- MonoBehaviour lifecycle validation
- Performance anti-pattern detection
- Memory allocation analysis
- Coding convention enforcement
- Code template generation

**Usage:** "Review my Player script for Unity best practices"

---

### 4. unity-asset-optimizer
**Purpose:** Asset import settings optimization

**Features:**
- Texture compression recommendations
- Model import validation
- Audio settings optimization
- Platform-specific configurations
- Build size reduction strategies

**Usage:** "Optimize my textures for mobile platforms"

---

### 5. unity-build-pipeline
**Purpose:** Build configuration and automation

**Features:**
- Build settings validation
- CI/CD pipeline generation (GitHub Actions, GitLab, Jenkins)
- Platform-specific optimization
- Build size analysis
- IL2CPP vs Mono guidance

**Usage:** "Generate a GitHub Actions workflow for building iOS and Android"

---

### 6. unity-testing-framework
**Purpose:** Unity Test Framework (UTF) support

**Features:**
- Test template generation
- PlayMode and EditMode test patterns
- MonoBehaviour testing strategies
- Mock object creation
- Test coverage analysis

**Usage:** "Generate tests for my PlayerController class"

---

### 7. unity-ecs-dots
**Purpose:** Entity Component System and DOTS guidance

**Features:**
- GameObject to ECS conversion
- System architecture design
- Job System optimization
- Burst compiler usage
- DOTS performance patterns

**Usage:** "Help me convert this MonoBehaviour to ECS"

---

## MCP Server: unity-project-mcp

**Purpose:** Programmatic access to Unity project analysis

**Tools:**
1. `analyze_project_structure` - Project validation and metrics
2. `parse_scene_file` - Scene analysis and optimization
3. `validate_asmdef_files` - Assembly definition validation
4. `analyze_scripts` - C# code analysis
5. `check_asset_settings` - Asset import settings
6. `generate_documentation` - Auto-generate docs
7. `find_missing_references` - Broken reference detection
8. `analyze_build_settings` - Build configuration analysis

**Installation:**
```bash
cd unity-mcp-server
pip install -r requirements.txt

# Add to MCP settings
{
  "mcpServers": {
    "unity-project": {
      "command": "python",
      "args": ["/path/to/unity-mcp-server/src/unity_mcp_server.py"]
    }
  }
}
```

## Installation

### Claude.ai
1. Upload desired skills as .zip files
2. Enable skills in your project
3. Start using Unity-specific commands

### Claude Code
```bash
# Install from repository
/plugin install unity-developer-tools

# Or manually copy skills to .claude/ directory
```

### API Integration
Use the MCP server for programmatic access via Claude API.

## Common Workflows

### Workflow 1: New Project Setup
1. Use `unity-project-analyzer` to validate structure
2. Use `unity-build-pipeline` to set up CI/CD
3. Use `unity-testing-framework` to create test infrastructure

### Workflow 2: Code Review
1. Use `unity-code-standards` to review code
2. Use `unity-project-analyzer` to check dependencies
3. Use `unity-testing-framework` to ensure test coverage

### Workflow 3: Performance Optimization
1. Use `unity-scene-manager` to analyze scenes
2. Use `unity-asset-optimizer` to optimize assets
3. Use `unity-code-standards` to fix anti-patterns
4. Use `unity-ecs-dots` for high-performance systems

### Workflow 4: Pre-Release Check
1. Use `unity-project-analyzer` for final validation
2. Use `unity-asset-optimizer` for build size optimization
3. Use `unity-build-pipeline` to configure platform builds
4. Use `unity-scene-manager` to verify all scenes

## Unity Version Support

All tools support:
- Unity 2022 LTS (2022.3.x)
- Unity 2023 LTS (Coming 2024)
- Unity 6 (formerly Unity 2023)

## Requirements

### For Skills (No dependencies)
- Just Claude (claude.ai, Claude Code, or Claude API)

### For MCP Server
- Python 3.10+
- MCP Python SDK
- PyYAML

## Best Practices

1. **Start with project-analyzer** - Get overview before diving deep
2. **Run regularly** - Integrate into development workflow
3. **Combine skills** - Use multiple skills for comprehensive analysis
4. **Automate with MCP** - Use MCP server for CI/CD integration
5. **Customize for your team** - Fork and adapt to your standards

## Examples

### Example 1: Analyze Entire Project
```
Use the unity-project-analyzer skill to analyze my Unity project at
/Users/dev/MyGame and generate a comprehensive report including assembly
definitions, meta file integrity, and common anti-patterns.
```

### Example 2: Optimize Scene
```
Use the unity-scene-manager skill to analyze Scenes/Level01.unity,
identify performance issues, and suggest optimizations.
```

### Example 3: Generate CI/CD Pipeline
```
Use the unity-build-pipeline skill to create a GitHub Actions workflow
that builds for iOS, Android, and WebGL with proper code signing.
```

### Example 4: Review Code
```
Use the unity-code-standards skill to review all scripts in
Assets/Scripts/Player/ and identify Unity anti-patterns and
performance issues.
```

## Documentation

Each skill includes comprehensive documentation:
- **SKILL.md** - Main skill instructions
- **references/** - Detailed reference guides
- **scripts/** - Helper Python scripts
- **assets/** - Templates and examples

## Contributing

To contribute:
1. Fork the repository
2. Create feature branch
3. Add/modify skills
4. Test thoroughly
5. Submit pull request

## License

Apache 2.0 - See LICENSE file

## Support & Community

- GitHub Issues: Report bugs and request features
- Discussions: Share workflows and get help
- Wiki: Extended documentation and tutorials

## Roadmap

### Phase 1 (Current)
- ✅ Core skills implemented
- ✅ MCP server created
- ✅ Basic documentation

### Phase 2 (Planned)
- 🔲 Enhanced MCP tools
- 🔲 Visual Studio Code integration
- 🔲 Unity Editor extension (optional)
- 🔲 Expanded test framework support

### Phase 3 (Future)
- 🔲 Machine learning model optimization
- 🔲 Automated refactoring suggestions
- 🔲 Team collaboration features
- 🔲 Cloud build integration

## Credits

Created for Unity developers working with Claude AI.

Special thanks to:
- Unity Technologies for comprehensive documentation
- Anthropic for Claude and MCP
- The Unity community for best practices

---

**Happy Unity Development with Claude! 🎮**
