# Unity Project Structure Standards (2024-2025)

## Overview

This document outlines best practices for organizing Unity projects based on Unity 2024-2025 guidelines and industry standards.

## Root-Level Structure

### Standard Directories

Every Unity project should contain these root-level directories:

```
ProjectRoot/
├── Assets/              # All game assets and code
├── Packages/            # Package Manager packages
├── ProjectSettings/     # Project configuration files
├── Library/             # Generated files (gitignored)
├── Logs/                # Unity logs (gitignored)
├── Temp/                # Temporary files (gitignored)
├── obj/                 # Build artifacts (gitignored)
└── UserSettings/        # User-specific settings (gitignored)
```

### Assets/ Folder Organization

#### Recommended Structure

```
Assets/
├── _Project/            # Main project content (prefix ensures top sorting)
│   ├── Scenes/
│   ├── Scripts/
│   │   ├── Runtime/
│   │   ├── Editor/
│   │   └── Tests/
│   ├── Prefabs/
│   ├── Materials/
│   ├── Textures/
│   ├── Audio/
│   ├── Animation/
│   ├── UI/
│   └── Data/            # ScriptableObjects
├── Art/                 # Art production files
│   ├── Models/
│   ├── Textures/
│   ├── Animations/
│   └── VFX/
├── Plugins/             # Third-party plugins
├── Resources/           # Runtime loadable assets (use sparingly)
├── StreamingAssets/     # Files copied as-is to build
└── Editor Default Resources/  # Editor-only resources
```

#### Alternative Domain-Driven Structure

For larger projects, organize by game domain:

```
Assets/
├── _Project/
│   ├── Common/          # Shared across domains
│   │   ├── Scripts/
│   │   └── Prefabs/
│   ├── Player/
│   │   ├── Scripts/
│   │   ├── Prefabs/
│   │   ├── Animations/
│   │   └── UI/
│   ├── Enemies/
│   │   ├── Scripts/
│   │   ├── Prefabs/
│   │   └── AI/
│   ├── Weapons/
│   └── UI/
└── Art/
```

## Naming Conventions

### File Naming

**General Rules:**
- Use PascalCase for all asset names: `PlayerController.cs`, `MainMenu.prefab`
- No spaces in file/folder names (breaks command-line tools)
- No special characters except underscore and hyphen
- Descriptive names over abbreviations: `HealthPotion` not `HP`

**Prefixes and Suffixes:**

| Asset Type | Convention | Example |
|------------|------------|---------|
| Scripts | PascalCase, descriptive | `PlayerMovement.cs` |
| Scenes | PascalCase, numbered if sequential | `Level01_Forest.unity` |
| Prefabs | PascalCase, suffix optional | `Enemy_Goblin.prefab` |
| Materials | Prefix `MAT_` or `M_` | `MAT_Metal_Rusty` |
| Textures | Prefix `TEX_` or `T_`, suffix type | `TEX_Rock_D` (diffuse) |
| Audio | Prefix type | `SFX_Explosion`, `MUS_MainTheme` |
| ScriptableObjects | Descriptive with `SO_` prefix | `SO_WeaponData` |

### Folder Naming

- Use PascalCase for folder names
- Plural names for collections: `Scripts`, `Prefabs`, `Materials`
- Singular for single-type containers: `Audio`, `UI`
- Prefix special folders with underscore for top sorting: `_Project`, `_Core`

## Assembly Definitions

### When to Use Assembly Definitions

Create .asmdef files to:
- Reduce compilation time by isolating code changes
- Enforce architectural boundaries
- Separate runtime and editor code
- Isolate third-party plugins
- Create testable modules

### Assembly Structure

**Recommended Assembly Organization:**

```
Assets/
├── _Project/
│   └── Scripts/
│       ├── Runtime/
│       │   ├── Core/
│       │   │   └── ProjectName.Core.asmdef
│       │   ├── Gameplay/
│       │   │   └── ProjectName.Gameplay.asmdef
│       │   └── UI/
│       │       └── ProjectName.UI.asmdef
│       ├── Editor/
│       │   └── ProjectName.Editor.asmdef
│       └── Tests/
│           ├── PlayMode/
│           │   └── ProjectName.Tests.PlayMode.asmdef
│           └── EditMode/
│               └── ProjectName.Tests.EditMode.asmdef
```

**Assembly Naming:**
- Use reverse domain notation: `com.company.projectname.module`
- Or hierarchical: `ProjectName.Module.SubModule`
- Consistent across the project

### Assembly Best Practices

1. **Runtime vs Editor Separation**
   - Always separate runtime and editor code into different assemblies
   - Editor assemblies should reference runtime assemblies, not vice versa

2. **Test Assemblies**
   - Create separate assemblies for tests
   - Mark as test assemblies in .asmdef configuration
   - Reference assemblies under test

3. **Dependency Management**
   - Minimize assembly dependencies
   - Avoid circular dependencies (compilation will fail)
   - Use interfaces to decouple assemblies

4. **Platform-Specific Code**
   - Use platform defines in .asmdef files
   - Separate platform-specific implementations into dedicated assemblies

## Special Folders

### Resources/ Folder

**Warning:** Use Resources/ sparingly!

**When to use:**
- Assets that must be loadable at runtime by name
- Small, infrequently changed assets

**Issues with Resources:**
- Increases build time and size
- Lengthens application startup time
- Cannot be unloaded granularly
- Poor memory management

**Better Alternatives:**
- Addressables system
- Asset Bundles
- Direct references in inspector
- ScriptableObjects

### StreamingAssets/ Folder

**Use for:**
- Video files
- AssetBundles to be loaded at runtime
- Platform-specific files
- Files that must be accessed via file path

**Characteristics:**
- Copied as-is to build (no processing)
- Accessible via `Application.streamingAssetsPath`
- Platform path differences (mobile vs desktop)

### Plugins/ Folder

**Use for:**
- Native plugins (.dll, .so, .a)
- Third-party Unity packages
- Purchased assets

**Organization:**
```
Plugins/
├── iOS/              # iOS native plugins
├── Android/          # Android native plugins
├── WebGL/            # WebGL plugins
├── ThirdPartyTool1/  # Keep plugins isolated
└── ThirdPartyTool2/
```

## Version Control Considerations

### .gitignore Essentials

Always exclude these from version control:

```gitignore
# Unity generated
[Ll]ibrary/
[Tt]emp/
[Oo]bj/
[Bb]uild/
[Bb]uilds/
[Ll]ogs/
[Uu]ser[Ss]ettings/

# Unity meta files
*.pidb.meta
*.pdb.meta
*.mdb.meta

# Unity cache
*.orig*
*.unityproj*
*.sln
*.csproj
*.userprefs
*.DS_Store

# Avoid ignoring these
!*.meta
```

### Collaboration Assets

**Always commit:**
- All .meta files (critical for GUID references)
- ProjectSettings/ folder
- Packages/manifest.json and packages-lock.json

**Team Settings:**
- Force Text Serialization (Edit → Project Settings → Editor → Asset Serialization)
- Visible Meta Files mode
- Git or Perforce for version control

## Project Settings Organization

### ProjectSettings/ Folder

Key files and their purposes:

| File | Purpose |
|------|---------|
| ProjectSettings.asset | Core project settings |
| QualitySettings.asset | Graphics quality tiers |
| TagManager.asset | Tags, layers, sorting layers |
| InputManager.asset | Input axes (legacy) |
| Physics*.asset | Physics configuration |
| AudioManager.asset | Audio settings |
| TimeManager.asset | Time and framerate settings |
| EditorBuildSettings.asset | Build scene list |

## Scaling Considerations

### Small Projects (<10k files)

- Flat structure in Assets/ is acceptable
- Minimal assembly definitions (1-2)
- Simple naming conventions

### Medium Projects (10k-50k files)

- Organized folder hierarchy
- Multiple assemblies (5-10)
- Consistent naming with prefixes
- Some use of Addressables

### Large Projects (>50k files)

- Domain-driven folder structure
- Extensive assembly definitions (10-30+)
- Strict naming conventions enforced by tools
- Addressables or Asset Bundles required
- Build automation and CI/CD
- Code ownership and CODEOWNERS file

## Anti-Patterns to Avoid

### Structural Anti-Patterns

❌ **Flat Everything in Assets/**
- Dumping all files directly in Assets/
- No organization or categorization
- Makes navigation impossible

❌ **Deep Nesting (>7 levels)**
- Excessively deep folder hierarchies
- Long file paths (Windows 260 char limit)
- Hard to navigate

❌ **Spaces in Names**
- `My Cool Script.cs`
- Breaks command-line tools
- Causes build issues

❌ **Resources/ Overuse**
- Putting everything in Resources/
- Bloats build and startup time
- Use Addressables instead

❌ **No Assembly Definitions**
- Single massive assembly for entire project
- Every code change recompiles everything
- Slow iteration times

### Naming Anti-Patterns

❌ **Inconsistent Naming**
- Mixing camelCase, PascalCase, snake_case
- Different conventions in different folders

❌ **Generic Names**
- `Script.cs`, `Manager.cs`, `Controller.cs`
- Not descriptive enough

❌ **Version Numbers in Names**
- `PlayerController_v2.cs`
- Use version control instead

## Migration Strategies

### Restructuring Existing Projects

**Approach:**
1. Create new structure in parallel
2. Move files in small batches
3. Test after each batch
4. Keep Unity editor closed during moves
5. Always commit before restructuring

**Safe Moving Process:**
1. Close Unity
2. Move files in file system (keeps .meta files)
3. Move corresponding .meta files
4. Open Unity (it will detect moves)
5. Fix broken references if any
6. Commit immediately

**Tools:**
- Unity's Asset Database handles moves if .meta files stay with assets
- Git `git mv` preserves file history

## Checklist: Well-Organized Project

✅ Logical folder hierarchy (by type or domain)
✅ Consistent naming conventions
✅ No spaces in file/folder names
✅ Assembly definitions for major modules
✅ Separate runtime and editor code
✅ Proper .gitignore configuration
✅ All .meta files committed
✅ Force Text Serialization enabled
✅ Resources/ used minimally or not at all
✅ Documented naming conventions (README)
✅ Test assemblies configured
✅ Platform-specific code isolated

## References

- Unity Manual: Best Practice Guides
- Unity Manual: Special Folder Names
- Unity Blog: Project Structure
- Unity Learn: Working with Assembly Definitions
