# Unity Assembly Definition Guide

## Overview

Assembly Definition files (.asmdef) allow you to organize scripts into separate assemblies, reducing compilation times and enforcing architectural boundaries.

## What Are Assembly Definitions?

Assembly definitions are JSON files that instruct Unity's compilation system to:
- Group scripts into logical assemblies
- Define dependencies between assemblies
- Specify platform-specific compilation
- Control what code gets compiled for which platforms

## Benefits

### 1. Faster Compilation
- Only recompile assemblies with changed code
- Avoid recompiling the entire codebase for small changes
- Can reduce iteration time by 50-90% in large projects

### 2. Architectural Boundaries
- Enforce separation of concerns
- Prevent unintended dependencies
- Make code organization explicit

### 3. Better Testing
- Isolate test code in separate assemblies
- Reference only assemblies under test
- Faster test compilation

### 4. Platform-Specific Code
- Include/exclude code for specific platforms
- Cleaner than #if preprocessor directives
- Better organization

## Assembly Definition File Structure

### Basic .asmdef Format

```json
{
    "name": "MyCompany.MyProject.Core",
    "rootNamespace": "MyCompany.MyProject.Core",
    "references": [
        "Unity.TextMeshPro"
    ],
    "includePlatforms": [],
    "excludePlatforms": [],
    "allowUnsafeCode": false,
    "overrideReferences": false,
    "precompiledReferences": [],
    "autoReferenced": true,
    "defineConstraints": [],
    "versionDefines": [],
    "noEngineReferences": false
}
```

### Field Descriptions

#### name (Required)
**Type:** String
**Description:** Unique identifier for the assembly

**Best Practices:**
- Use reverse domain notation: `com.company.project.module`
- Or hierarchical: `CompanyName.ProjectName.ModuleName`
- Must be unique across all assemblies
- Cannot contain spaces or special characters

**Examples:**
```json
"name": "com.mycompany.mygame.gameplay"
"name": "MyGame.Core"
"name": "MyGame.AI.Pathfinding"
```

#### rootNamespace (Recommended)
**Type:** String
**Description:** Default namespace for new scripts in this assembly

**Best Practices:**
- Match the assembly name
- Helps organize code
- Auto-applied to new scripts

**Example:**
```json
"rootNamespace": "MyGame.Core"
```

#### references
**Type:** Array of strings
**Description:** Other assemblies this assembly depends on

**Important:**
- Only reference assemblies you actually use
- Minimize dependencies for faster compilation
- Avoid circular dependencies (will cause compilation errors)

**Example:**
```json
"references": [
    "MyGame.Core",
    "Unity.TextMeshPro",
    "Unity.InputSystem"
]
```

#### includePlatforms / excludePlatforms
**Type:** Array of strings
**Description:** Platform filtering

**Rules:**
- Cannot use both simultaneously
- Empty `includePlatforms` = all platforms (unless `excludePlatforms` is set)
- Use `includePlatforms` for platform-specific code
- Use `excludePlatforms` to exclude from certain platforms

**Platform Values:**
- `"Editor"` - Unity Editor only
- `"Android"`, `"iOS"`, `"WebGL"`
- `"WindowsStandalone64"`, `"macOSStandalone"`, `"LinuxStandalone64"`
- `"PS4"`, `"PS5"`, `"XboxOne"`, `"Switch"`

**Examples:**
```json
// Editor-only assembly
"includePlatforms": ["Editor"]

// Mobile-only assembly
"includePlatforms": ["Android", "iOS"]

// Everything except WebGL
"excludePlatforms": ["WebGL"]
```

#### allowUnsafeCode
**Type:** Boolean
**Description:** Allow unsafe C# code (pointers, etc.)

**When to use:**
- Low-level optimization
- Interop with native code
- DOTS/ECS code (often requires unsafe)

**Example:**
```json
"allowUnsafeCode": true
```

#### autoReferenced
**Type:** Boolean
**Description:** Whether this assembly is automatically referenced by predefined assemblies

**Default:** `true`

**Set to `false` for:**
- Test assemblies
- Editor-only utilities
- Assemblies that should be explicitly referenced

**Example:**
```json
"autoReferenced": false  // For test assemblies
```

#### defineConstraints
**Type:** Array of strings
**Description:** Compilation symbols that must be defined

**Use for:**
- Feature flags
- Conditional compilation based on packages
- Version-specific code

**Example:**
```json
"defineConstraints": [
    "UNITY_INCLUDE_TESTS"
]
```

#### versionDefines
**Type:** Array of objects
**Description:** Define symbols based on package versions

**Example:**
```json
"versionDefines": [
    {
        "name": "com.unity.inputsystem",
        "expression": "1.0.0",
        "define": "USE_NEW_INPUT_SYSTEM"
    }
]
```

#### precompiledReferences
**Type:** Array of strings
**Description:** References to .dll files in Plugins/

**Example:**
```json
"precompiledReferences": [
    "MyNativePlugin.dll"
]
```

#### overrideReferences
**Type:** Boolean
**Description:** Override automatic references to precompiled assemblies

**Rarely used** - only for advanced scenarios

#### noEngineReferences
**Type:** Boolean
**Description:** Don't reference Unity engine assemblies

**Use for:**
- Pure C# code with no Unity dependencies
- Shared code libraries
- Better compile times for non-Unity code

## Common Assembly Patterns

### Pattern 1: Runtime-Editor Separation

Every project should separate runtime and editor code:

**Runtime Assembly (MyGame.Runtime.asmdef):**
```json
{
    "name": "MyGame.Runtime",
    "rootNamespace": "MyGame",
    "references": [],
    "includePlatforms": [],
    "excludePlatforms": []
}
```

**Editor Assembly (MyGame.Editor.asmdef):**
```json
{
    "name": "MyGame.Editor",
    "rootNamespace": "MyGame.Editor",
    "references": [
        "MyGame.Runtime"
    ],
    "includePlatforms": ["Editor"],
    "excludePlatforms": []
}
```

**Folder Structure:**
```
Scripts/
├── Runtime/
│   └── MyGame.Runtime.asmdef
└── Editor/
    └── MyGame.Editor.asmdef
```

### Pattern 2: Layered Architecture

Organize code into layers with clear dependencies:

```
Scripts/
├── Core/
│   └── MyGame.Core.asmdef          # No dependencies
├── Gameplay/
│   └── MyGame.Gameplay.asmdef      # References: Core
├── UI/
│   └── MyGame.UI.asmdef            # References: Core, Gameplay
└── Editor/
    └── MyGame.Editor.asmdef        # References: All
```

### Pattern 3: Feature Modules

Organize by game features:

```
Scripts/
├── Common/
│   └── MyGame.Common.asmdef
├── Player/
│   └── MyGame.Player.asmdef        # References: Common
├── Enemies/
│   └── MyGame.Enemies.asmdef       # References: Common
├── Weapons/
│   └── MyGame.Weapons.asmdef       # References: Common, Player
└── AI/
    └── MyGame.AI.asmdef            # References: Common, Enemies
```

### Pattern 4: Test Assemblies

**PlayMode Tests:**
```json
{
    "name": "MyGame.Tests.PlayMode",
    "rootNamespace": "MyGame.Tests",
    "references": [
        "UnityEngine.TestRunner",
        "UnityEditor.TestRunner",
        "MyGame.Runtime"
    ],
    "includePlatforms": [],
    "excludePlatforms": [],
    "allowUnsafeCode": false,
    "overrideReferences": true,
    "precompiledReferences": [
        "nunit.framework.dll"
    ],
    "autoReferenced": false,
    "defineConstraints": [
        "UNITY_INCLUDE_TESTS"
    ]
}
```

**EditMode Tests:**
```json
{
    "name": "MyGame.Tests.EditMode",
    "rootNamespace": "MyGame.Tests",
    "references": [
        "UnityEngine.TestRunner",
        "UnityEditor.TestRunner",
        "MyGame.Runtime",
        "MyGame.Editor"
    ],
    "includePlatforms": [
        "Editor"
    ],
    "excludePlatforms": [],
    "allowUnsafeCode": false,
    "overrideReferences": true,
    "precompiledReferences": [
        "nunit.framework.dll"
    ],
    "autoReferenced": false,
    "defineConstraints": [
        "UNITY_INCLUDE_TESTS"
    ]
}
```

## Best Practices

### 1. Start Simple, Add Complexity Gradually

**For Small Projects (<5k lines of code):**
- May not need assembly definitions at all
- Single default assembly is fine

**For Medium Projects (5k-50k lines):**
- Separate runtime and editor (minimum)
- Add 3-5 feature assemblies
- Create test assemblies

**For Large Projects (>50k lines):**
- Extensive assembly structure
- Clear architectural layers
- Many feature modules
- Strict dependency rules

### 2. Minimize Assembly Dependencies

**Good:**
```
Core → Utilities
Gameplay → Core
UI → Core, Gameplay
```

**Bad:**
```
Core ↔ Gameplay  (circular!)
UI → Everything  (too coupled)
```

### 3. Use Clear Naming

**Good Names:**
- `CompanyName.ProjectName.Module`
- `MyGame.Player`
- `MyGame.Editor.Tools`

**Bad Names:**
- `Assembly1`
- `Scripts`
- `Misc`

### 4. Platform-Specific Assemblies

Instead of `#if` everywhere:

**Before (Scattered #if):**
```csharp
#if UNITY_ANDROID
    // Android code
#elif UNITY_IOS
    // iOS code
#endif
```

**After (Platform Assemblies):**
```
Scripts/
├── Common/
│   └── MyGame.Common.asmdef
├── Android/
│   └── MyGame.Android.asmdef  (includePlatforms: ["Android"])
└── iOS/
    └── MyGame.iOS.asmdef      (includePlatforms: ["iOS"])
```

### 5. Test Assembly Configuration

**Always:**
- Set `autoReferenced: false` for test assemblies
- Add `UNITY_INCLUDE_TESTS` to `defineConstraints`
- Reference `UnityEngine.TestRunner` and `UnityEditor.TestRunner`
- Override references to include nunit.framework.dll

### 6. Version Defines for Package Dependencies

Use `versionDefines` instead of manual define symbols:

```json
"versionDefines": [
    {
        "name": "com.unity.inputsystem",
        "expression": "1.0.0",
        "define": "USE_INPUT_SYSTEM"
    },
    {
        "name": "com.unity.textmeshpro",
        "expression": "",
        "define": "TEXTMESHPRO_PRESENT"
    }
]
```

## Common Issues and Solutions

### Issue 1: Circular Dependencies

**Error:** "Assembly 'X' has a circular dependency on 'Y'"

**Solution:**
- Refactor to remove circular dependency
- Extract common code to a third assembly
- Use interfaces to decouple

**Example Fix:**
```
Before: A → B → A (circular!)

After:  A → Common
        B → Common
```

### Issue 2: Assembly Not Found

**Error:** "Assembly 'X' will not be loaded due to errors: Unable to resolve reference 'Y'"

**Solutions:**
- Verify assembly name is correct in references
- Check that referenced assembly's .asmdef exists
- Ensure no typos in assembly names

### Issue 3: Slow Compilation Despite Assemblies

**Causes:**
- Too few assemblies (monolithic assemblies)
- Assemblies are too large
- Poor dependency structure

**Solutions:**
- Break large assemblies into smaller ones
- Reduce inter-assembly dependencies
- Use assembly reload settings (Domain Reload, Scene Reload)

### Issue 4: Platform-Specific Code Not Compiling

**Problem:** Code doesn't compile for target platform

**Check:**
- `includePlatforms` / `excludePlatforms` settings
- Cannot use both include and exclude
- Verify platform names are correct

### Issue 5: Tests Not Running

**Checklist:**
- `autoReferenced: false`
- `defineConstraints: ["UNITY_INCLUDE_TESTS"]`
- `overrideReferences: true`
- `precompiledReferences: ["nunit.framework.dll"]`
- References to TestRunner assemblies

## Assembly References Cheat Sheet

### Unity Package Assemblies (Common References)

| Package | Assembly Name |
|---------|---------------|
| TextMeshPro | `Unity.TextMeshPro` |
| Input System | `Unity.InputSystem` |
| Cinemachine | `Cinemachine` |
| Timeline | `Unity.Timeline` |
| Addressables | `Unity.Addressables` |
| Test Runner | `UnityEngine.TestRunner`, `UnityEditor.TestRunner` |
| UI Toolkit | `UnityEngine.UIElementsModule` |
| Burst | `Unity.Burst` |
| Jobs | `Unity.Jobs` |
| ECS | `Unity.Entities` |

## Migration Strategy

### Adding Assemblies to Existing Project

**Step-by-Step:**

1. **Start with Editor code**
   - Create Editor/ folder
   - Add .asmdef file
   - Set `includePlatforms: ["Editor"]`
   - Test compilation

2. **Separate test code**
   - Create Tests/ folders
   - Add test .asmdef files
   - Configure as test assemblies
   - Verify tests run

3. **Create core runtime assembly**
   - Identify core/common code
   - Create Core/ folder
   - Add .asmdef file
   - Test compilation

4. **Add feature assemblies gradually**
   - One feature at a time
   - Test after each addition
   - Fix any broken references

5. **Optimize dependencies**
   - Review assembly references
   - Remove unnecessary dependencies
   - Measure compilation times

### Testing Assembly Changes

**Always:**
1. Backup project before major changes
2. Close and reopen Unity after adding .asmdef files
3. Check for compilation errors
4. Run all tests
5. Measure compilation time improvement

## Monitoring and Optimization

### Measure Compilation Time

**Unity Menu:** Window → Analysis → Compilation Time

Shows:
- Total compilation time
- Time per assembly
- Assembly dependency graph

### Compilation Visualization

**Tools:**
- Unity's Assembly Definition Inspector
- Compilation Time window
- Console logs (check compilation duration)

### Optimization Tips

1. **Keep assemblies small** (<200 files each)
2. **Minimize cross-assembly dependencies**
3. **Use assembly reload settings** (Preferences → Asset Pipeline)
4. **Exclude test code from builds** (auto-excluded if configured properly)

## Checklist: Well-Designed Assembly Structure

✅ Runtime and Editor code separated
✅ Test assemblies properly configured
✅ No circular dependencies
✅ Clear, consistent naming convention
✅ Minimal inter-assembly dependencies
✅ Platform-specific code in dedicated assemblies
✅ Root namespaces defined
✅ Assembly sizes reasonable (<200 files)
✅ Compilation time significantly improved
✅ All assemblies compile without errors
