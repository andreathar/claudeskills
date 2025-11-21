---
name: unity-project-analyzer
description: Analyze Unity projects for best practices, structure issues, performance problems, and optimization opportunities. Use this skill when developers need to audit Unity projects, validate project organization, check assembly definitions, analyze dependencies, or get recommendations for improving project structure and performance.
---

# Unity Project Analyzer

Analyze Unity projects comprehensively to identify structural issues, validate best practices, optimize performance, and ensure maintainability.

## Overview

To analyze Unity projects effectively, this skill provides systematic analysis of:
- Project folder structure and organization
- Assembly Definition (.asmdef) files and compilation assemblies
- Meta file integrity and GUID references
- Project dependencies and package management
- Common anti-patterns and technical debt
- Performance optimization opportunities

## When to Use This Skill

Use this skill when:
- Auditing an existing Unity project
- Validating project structure against Unity 2024/2025 best practices
- Analyzing compilation times and assembly dependencies
- Investigating broken references or missing meta files
- Preparing for team collaboration or version control setup
- Optimizing large Unity projects

## Analysis Workflow

### Step 1: Initial Project Assessment

To begin analysis, gather basic project information:

1. **Locate the Unity project root** - Find the folder containing `Assets/`, `Packages/`, and `ProjectSettings/`
2. **Check Unity version** - Read `ProjectSettings/ProjectVersion.txt` to determine Unity version
3. **Identify project type** - Determine if the project uses traditional GameObject workflow, DOTS/ECS, or hybrid approach

### Step 2: Project Structure Analysis

To validate project organization, check:

**Folder Structure Validation:**
- Verify standard folders exist: `Assets/`, `Packages/`, `ProjectSettings/`
- Check for logical organization within `Assets/` (Scripts, Prefabs, Scenes, Materials, etc.)
- Identify non-standard or problematic folder locations
- Flag folders with spaces in names (problematic for command-line tools)
- Check for excessively deep folder hierarchies (>7 levels)

**Reference the Project Structure Standards:**
Load and review [Project Structure Standards](./references/project-structure-standards.md) for detailed best practices.

### Step 3: Assembly Definition Analysis

To analyze compilation structure:

1. **Find all .asmdef files** - Search for `*.asmdef` files recursively
2. **Parse assembly definitions** - Read JSON content of each .asmdef file
3. **Check for issues:**
   - Circular assembly dependencies
   - Overly broad assemblies (too many scripts)
   - Missing assembly references
   - Platform-specific configuration issues
   - Test assemblies properly configured

**Use the validation script:**
```bash
python scripts/validate_asmdef.py <project-path>
```

**Reference the Assembly Definition Guide:**
Load [Assembly Definition Guide](./references/asmdef-guide.md) for comprehensive assembly best practices.

### Step 4: Meta File Integrity Check

To validate meta files:

1. **Check for orphaned .meta files** - Meta files without corresponding assets
2. **Find missing .meta files** - Assets without meta files
3. **Validate GUID uniqueness** - Ensure no duplicate GUIDs
4. **Check meta file format** - Verify proper YAML structure

**Reference the Meta File Schema:**
Load [Meta File Schema](./references/meta-file-schema.md) for structure details.

### Step 5: Dependency Analysis

To analyze project dependencies:

1. **Parse Packages/manifest.json** - Identify package dependencies
2. **Check Package Manager packages** - Review installed packages
3. **Analyze script dependencies** - Use the dependency analysis script
4. **Identify unused packages** - Find packages not referenced in code

**Use the dependency analysis script:**
```bash
python scripts/analyze_dependencies.py <project-path> --output json
```

### Step 6: Performance and Anti-Pattern Detection

To identify performance issues:

**Common Issues to Check:**
- FindObjectOfType/FindObjectsOfType in Update methods
- String concatenation in loops
- Excessive GetComponent calls
- Camera.main usage in loops
- Resources folder usage (deprecated pattern)
- Large scenes (>500 GameObjects)
- Missing object pooling for frequently instantiated objects

### Step 7: Generate Analysis Report

To create a comprehensive report:

1. **Summarize findings** in structured format (Markdown or JSON)
2. **Prioritize issues** by severity (Critical, High, Medium, Low)
3. **Provide actionable recommendations** with specific steps
4. **Include metrics:**
   - Total asset count
   - Assembly count and average compilation time estimate
   - Dependency complexity score
   - Project organization score
   - Meta file integrity percentage

**Report Structure:**
```markdown
# Unity Project Analysis Report

## Project Information
- Unity Version: X.X.X
- Project Type: GameObject/DOTS/Hybrid
- Total Assets: XXX
- Total Scripts: XXX

## Critical Issues
[List critical problems requiring immediate attention]

## Warnings
[List important issues to address]

## Recommendations
[List optimization opportunities and best practices]

## Metrics
[Provide quantitative analysis]
```

## Reference Files

Load these references as needed during analysis:

- [Project Structure Standards](./references/project-structure-standards.md) - Unity folder organization best practices
- [Assembly Definition Guide](./references/asmdef-guide.md) - Complete .asmdef best practices and patterns
- [Meta File Schema](./references/meta-file-schema.md) - Meta file structure and GUID system
- [Common Anti-Patterns](./references/common-antipatterns.md) - Anti-patterns to detect and avoid

## Helper Scripts

Execute these Python scripts for automated analysis:

### analyze_dependencies.py
Analyzes project dependencies and generates dependency graph.

**Usage:**
```bash
python scripts/analyze_dependencies.py <project-path> [--output json|markdown] [--depth 3]
```

### validate_asmdef.py
Validates all assembly definition files for errors and best practices.

**Usage:**
```bash
python scripts/validate_asmdef.py <project-path> [--check-circular] [--verbose]
```

## Output Format

To present analysis results effectively:

**For Interactive Analysis:**
- Use clear section headers
- Provide severity indicators (🔴 Critical, 🟡 Warning, 🟢 Good)
- Include code examples where applicable
- Link to specific files with line numbers when possible

**For Automated Reports:**
- Use JSON format for machine-readable output
- Include all metrics in structured format
- Provide file paths relative to project root

## Best Practices

When analyzing Unity projects:

1. **Start broad, then narrow** - Overview first, then deep-dive into issues
2. **Context matters** - Consider project size, team size, and development stage
3. **Prioritize actionable feedback** - Focus on what can be improved
4. **Respect project conventions** - If the team has established patterns, note deviations but respect choices
5. **Consider Unity version** - Best practices differ between Unity versions
6. **Check for generated code** - Don't flag auto-generated files as issues

## Example Analysis

**User Request:** "Analyze my Unity project at /path/to/project"

**Analysis Process:**
1. Verify project structure exists
2. Read Unity version from ProjectSettings/ProjectVersion.txt
3. Scan Assets/ folder structure
4. Load and validate all .asmdef files
5. Check meta file integrity
6. Run dependency analysis script
7. Search for common anti-patterns in C# scripts
8. Generate comprehensive report with findings

## Limitations

Be aware of these limitations:

- Cannot compile or run the Unity project
- Cannot access Unity Editor-specific data
- Script analysis is static (not runtime analysis)
- Some issues require Unity Editor to fully diagnose
- Performance metrics are estimates, not measured values
