---
name: unity-scene-manager
description: Manage, analyze, and optimize Unity scene files. Use this skill when developers need to parse YAML scene files, identify missing prefab references, detect duplicate GameObjects, analyze scene complexity, generate scene documentation, or optimize scene performance.
---

# Unity Scene Manager

Analyze and optimize Unity scene files through comprehensive YAML parsing, reference validation, and performance optimization.

## Overview

To manage Unity scenes effectively, this skill provides:
- YAML scene file parsing and analysis
- Missing reference detection
- Duplicate GameObject and component identification
- Scene hierarchy analysis and optimization
- Performance bottleneck detection
- Scene documentation generation

## When to Use This Skill

Use this skill when:
- Analyzing existing scene structure
- Finding broken prefab references or missing components
- Optimizing scene performance
- Generating scene documentation
- Debugging scene-related issues
- Preparing scenes for team collaboration

## Scene Analysis Workflow

### Step 1: Parse Scene File

To analyze a Unity scene:

1. **Locate the scene file** - Find .unity files in Assets/
2. **Verify YAML format** - Check file header for %YAML 1.1
3. **Parse scene structure** - Use the parse_scene.py script

**Use the scene parser:**
```bash
python scripts/parse_scene.py <scene-path> --output json
```

**Reference the YAML Scene Schema:**
Load [YAML Scene Structure](./references/yaml-scene-schema.md) for detailed format documentation.

### Step 2: Analyze Scene Hierarchy

To understand scene structure:

**Check for:**
- Total GameObject count (warning if >500, critical if >1000)
- Hierarchy depth (warning if >7 levels deep)
- Inactive GameObjects (may indicate dead code)
- Empty GameObjects (potential cleanup candidates)
- Nested prefab instances

**Metrics to calculate:**
- Average children per GameObject
- Maximum hierarchy depth
- Component count per GameObject
- Total component instances

### Step 3: Detect Missing References

To find broken references:

**Common missing references:**
- Missing prefab references (prefab deleted or moved)
- Missing script references (script deleted or renamed)
- Missing material references
- Missing texture references
- Broken animator controller references

**Use the reference checker:**
```bash
python scripts/find_missing_refs.py <project-path> --scene <scene-name>
```

### Step 4: Identify Duplicates

To find duplicate objects:

**Check for:**
- Duplicate GameObject names in same hierarchy level
- Duplicate components on same GameObject
- Identical prefab instances (could be pooled)
- Duplicate materials (should use shared materials)

### Step 5: Performance Analysis

To identify performance issues:

**Scene Performance Factors:**

1. **GameObject Count**
   - Good: <200 active GameObjects
   - Warning: 200-500 GameObjects
   - Critical: >500 GameObjects

2. **Draw Calls** (estimate)
   - Count unique materials
   - Count mesh renderers
   - Check for batching opportunities

3. **Lighting**
   - Number of real-time lights
   - Baked lightmap usage
   - Light probe groups

4. **Physics**
   - Collider count
   - Rigidbody count
   - Physics material usage

5. **UI**
   - Canvas count (multiple canvases reduce batching)
   - UI element count
   - Raycaster count

**Reference Scene Best Practices:**
Load [Scene Best Practices](./references/scene-best-practices.md) for optimization guidelines.

### Step 6: Generate Documentation

To create scene documentation:

**Documentation should include:**
- Scene name and purpose
- Total GameObject count
- Important GameObjects and their roles
- Required scene dependencies
- Performance characteristics
- Known issues or limitations

**Example Documentation:**
```markdown
# Scene: MainMenu

## Purpose
Main menu screen with settings and level selection

## Key GameObjects
- MainCamera: Orthographic UI camera
- Canvas: Root UI canvas with CanvasScaler
- EventSystem: Handles UI input
- BackgroundMusic: AudioSource with menu theme

## Statistics
- Total GameObjects: 42
- Hierarchy Depth: 4 levels
- Active Lights: 0 (unlit)
- Canvas Count: 1

## Performance
- Estimated Draw Calls: 8
- UI Elements: 23
- Event System: Standalone Input Module

## Dependencies
- Prefabs: UIButton, UIPanel (from Assets/UI/)
- Materials: UIDefault (UI/Default)
- Audio: MenuTheme.mp3
```

## Helper Scripts

### parse_scene.py
Parse Unity scene YAML file and extract structure.

**Usage:**
```bash
python scripts/parse_scene.py <scene-path> [--output json|summary] [--verbose]
```

**Output:**
- JSON: Full scene structure in JSON format
- Summary: Human-readable summary of scene contents

### find_missing_refs.py
Detect missing references in scene files.

**Usage:**
```bash
python scripts/find_missing_refs.py <project-path> --scene <scene-name> [--fix-safe]
```

**Features:**
- Detects missing prefab references
- Finds missing script references
- Identifies broken material/texture links
- Optional safe auto-fix (removes missing references)

## Scene Optimization Strategies

### 1. Reduce GameObject Count

**Strategies:**
- Combine static meshes into single mesh
- Use sprite atlases instead of individual sprites
- Remove unnecessary empty GameObjects
- Use object pooling for runtime instantiation

### 2. Optimize Hierarchy Depth

**Best Practices:**
- Keep hierarchy <5 levels deep when possible
- Flatten unnecessary parent-child relationships
- Use prefab variants instead of nested prefabs

### 3. Minimize Draw Calls

**Techniques:**
- Use shared materials
- Enable static batching for static objects
- Use GPU instancing for identical objects
- Combine meshes where appropriate
- Use sprite atlases for UI and 2D

### 4. Lighting Optimization

**Recommendations:**
- Limit real-time lights (<8 per scene)
- Use baked lighting for static environments
- Use light probes for dynamic objects
- Disable shadows for distant lights
- Use lightmap compression

### 5. Physics Optimization

**Best Practices:**
- Use primitive colliders over mesh colliders
- Mark static objects as Static
- Use layer-based collision matrix
- Minimize Rigidbody count
- Set appropriate physics iteration counts

### 6. UI Optimization

**Recommendations:**
- Use single Canvas for static UI
- Separate dynamic UI into sub-canvases
- Disable raycasters on non-interactive elements
- Use UI element pooling
- Optimize Canvas rebuild frequency

## Common Scene Issues

### Issue: Too Many GameObjects

**Detection:** >500 active GameObjects
**Impact:** Slow scene loading, poor runtime performance
**Solution:** Combine meshes, use object pooling, optimize hierarchy

### Issue: Deep Hierarchy

**Detection:** >7 levels deep
**Impact:** Transform updates propagate slowly
**Solution:** Flatten hierarchy, reduce nesting

### Issue: Missing References

**Detection:** Script shows "Missing (Script)" or "Missing (Prefab)"
**Impact:** Runtime errors, broken functionality
**Solution:** Fix references or remove components

### Issue: Multiple Cameras

**Detection:** >2 active cameras
**Impact:** Multiple render passes, performance cost
**Solution:** Use single camera with layers, or disable when not needed

### Issue: Excessive Real-time Lights

**Detection:** >8 real-time lights
**Impact:** High GPU cost, mobile performance issues
**Solution:** Use baked lighting, limit real-time lights

## Reference Files

Load these references as needed:

- [YAML Scene Schema](./references/yaml-scene-schema.md) - Complete scene file format documentation
- [Scene Best Practices](./references/scene-best-practices.md) - Performance and organization guidelines
- [Reference Detection Guide](./references/reference-detection.md) - How to find and fix broken references

## Output Examples

### Scene Summary Output
```
Scene Analysis: MainMenu.unity

Statistics:
  Total GameObjects: 87
  Active: 82
  Inactive: 5
  Hierarchy Depth: 6 levels
  Total Components: 215

Performance Metrics:
  Estimated Draw Calls: 23
  Mesh Renderers: 15
  Skinned Mesh Renderers: 0
  Particle Systems: 2
  Lights: 1
  Cameras: 1
  Canvas: 2
  Audio Sources: 3

Warnings:
  ⚠️  Found 3 missing script references
  ⚠️  Found 1 duplicate GameObject name: "Button"
  ⚠️  Multiple canvases detected (reduces batching)

Recommendations:
  ✓ Combine static meshes to reduce draw calls
  ✓ Fix missing script references
  ✓ Consider consolidating canvases
```

## Best Practices

When analyzing scenes:

1. **Start with high-level metrics** - GameObject count, hierarchy depth
2. **Check for critical errors first** - Missing references, null components
3. **Profile before optimizing** - Use Unity Profiler to confirm issues
4. **Document findings** - Generate scene documentation for team
5. **Iterative optimization** - Fix one issue at a time, test after each change

## Limitations

- Cannot execute scene runtime behavior
- Cannot access Unity Editor-specific data
- Static analysis only (not runtime profiling)
- Some issues require Unity Editor to fully diagnose
- Lightmap data analysis is limited
