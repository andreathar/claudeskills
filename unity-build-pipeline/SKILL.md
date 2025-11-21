---
name: unity-build-pipeline
description: Manage Unity build configurations and CI/CD pipelines. Use this skill when creating build configuration files, generating CI/CD pipeline scripts, validating platform-specific build settings, analyzing build size, implementing symbol stripping, or choosing between IL2CPP and Mono backends.
---

# Unity Build Pipeline

Configure and optimize Unity build processes and CI/CD automation.

## Overview

Manage:
- Build configuration files
- CI/CD pipeline automation
- Platform-specific build settings
- Build size optimization
- Backend selection (IL2CPP vs Mono)

## When to Use

Use when:
- Setting up automated builds
- Optimizing build size
- Configuring multi-platform builds
- Creating CI/CD pipelines
- Troubleshooting build issues

## Build Configuration

### Platform Settings

**Key configurations:**
- Target platform and architecture
- Graphics API selection
- Scripting backend (IL2CPP vs Mono)
- Managed Stripping Level
- Code optimization (debug, release)

**Reference:** Load [Build Settings](./references/build-settings.md)

### CI/CD Templates

Pre-configured templates in `assets/ci-templates/`:
- GitHub Actions workflow
- GitLab CI configuration
- Jenkins pipeline
- Azure DevOps pipeline

### Platform-Specific Guides

Load guides from `references/platform-guides/`:
- iOS build configuration
- Android build optimization
- WebGL build settings
- Desktop platforms (Windows, Mac, Linux)

## Build Optimization

**Techniques:**
- Strip unused code
- Enable managed code stripping
- Use IL2CPP for better performance
- Compress assets
- Exclude debug symbols
- Split application binary (Android)

**Script:** Use `scripts/analyze_build_size.py` for build size analysis
