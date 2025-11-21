# Unity Project MCP Server

Model Context Protocol (MCP) server that enables LLMs to interact with Unity projects through structured tools.

## Overview

This MCP server provides comprehensive tools for analyzing, validating, and documenting Unity projects without requiring Unity Editor.

## Features

- **Project Structure Analysis** - Analyze Unity project organization and validate best practices
- **Scene File Parsing** - Parse and analyze Unity scene YAML files
- **Script Analysis** - Detect anti-patterns and performance issues in C# code
- **Asset Settings Inspection** - Check texture, model, and audio import settings
- **Assembly Definition Validation** - Validate .asmdef files and detect circular dependencies
- **Missing Reference Detection** - Find broken prefab and component references
- **Documentation Generation** - Auto-generate project and scene documentation
- **Build Settings Analysis** - Analyze platform-specific build configurations

## Installation

### Prerequisites

- Python 3.10+
- MCP Python SDK

### Install Dependencies

```bash
pip install mcp pyyaml pathlib
```

### Configuration

Add to your MCP settings (`~/.config/mcp/settings.json`):

```json
{
  "mcpServers": {
    "unity-project": {
      "command": "python",
      "args": ["/path/to/unity-mcp-server/src/unity_mcp_server.py"],
      "env": {}
    }
  }
}
```

## Tools

### 1. analyze_project_structure

Analyzes Unity project folder structure and validates against best practices.

**Input:**
- `project_path` (string): Path to Unity project root

**Output:** JSON report with:
- Folder structure analysis
- Best practice violations
- Asset distribution
- Assembly definition summary

### 2. parse_scene_file

Parses Unity scene YAML file and extracts structure.

**Input:**
- `scene_path` (string): Path to .unity scene file
- `detail_level` (string): "summary" | "detailed"

**Output:** Scene analysis including:
- GameObject hierarchy
- Component usage statistics
- Missing references
- Performance metrics

### 3. analyze_scripts

Analyzes C# scripts for Unity anti-patterns and performance issues.

**Input:**
- `scripts_path` (string): Path to Scripts folder
- `check_patterns` (boolean): Enable anti-pattern detection

**Output:** Script analysis with:
- Anti-pattern detections
- Performance warnings
- Code quality metrics

### 4. check_asset_settings

Checks asset import settings and provides optimization recommendations.

**Input:**
- `asset_path` (string): Path to asset or Assets folder
- `asset_type` (string): "texture" | "model" | "audio" | "all"

**Output:** Asset settings report with:
- Current import settings
- Platform-specific overrides
- Optimization suggestions

### 5. validate_asmdef_files

Validates assembly definition files.

**Input:**
- `project_path` (string): Path to Unity project root

**Output:** Validation report:
- Circular dependency detection
- Naming convention violations
- Configuration issues

### 6. generate_documentation

Generates markdown documentation for Unity project elements.

**Input:**
- `target` (string): "scene" | "script" | "project"
- `path` (string): Path to target element

**Output:** Generated markdown documentation

### 7. find_missing_references

Finds missing references in scenes and prefabs.

**Input:**
- `project_path` (string): Path to Unity project root
- `file_types` (string[]): Types to check (["scene", "prefab"])

**Output:** Missing reference report

### 8. analyze_build_settings

Analyzes build configuration for specified platform.

**Input:**
- `project_path` (string): Path to Unity project
- `platform` (string): Target platform name

**Output:** Build settings analysis and recommendations

## Usage Example

```python
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def analyze_unity_project():
    server_params = StdioServerParameters(
        command="python",
        args=["src/unity_mcp_server.py"]
    )

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            # Analyze project structure
            result = await session.call_tool(
                "analyze_project_structure",
                arguments={"project_path": "/path/to/UnityProject"}
            )

            print(result)
```

## Development

### Running Tests

```bash
python -m pytest tests/
```

### Adding New Tools

1. Define tool schema in `unity_mcp_server.py`
2. Implement tool logic
3. Add tests in `tests/`
4. Update documentation

## Evaluation

Evaluation scenarios are in `evaluations/unity_project_eval.xml`.

Run evaluations:
```bash
python run_evaluation.py evaluations/unity_project_eval.xml
```

## Limitations

- Cannot execute Unity Editor commands
- Static analysis only (no runtime profiling)
- YAML parsing limited to text serialization format
- Some import settings require Unity to read binary data

## License

Apache 2.0

## Support

For issues, feature requests, or contributions, please see the main repository.
