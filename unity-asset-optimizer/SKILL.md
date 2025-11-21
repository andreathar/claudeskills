---
name: unity-asset-optimizer
description: Analyze and optimize Unity assets including textures, models, and audio. Use this skill when analyzing asset import settings, recommending texture compression, identifying oversized assets, checking audio configurations, validating model import settings, or generating asset optimization reports.
---

# Unity Asset Optimizer

Analyze and optimize Unity assets for performance and build size reduction.

## Overview

Optimize:
- Texture import settings and compression
- Model/FBX import configurations
- Audio import settings and compression
- Asset memory usage
- Build size optimization

## When to Use

Use when:
- Reducing build size
- Improving runtime performance
- Preparing for platform-specific builds
- Auditing asset quality
- Identifying optimization opportunities

## Optimization Areas

### Texture Optimization

**Key settings:**
- Max Texture Size (power of 2: 256, 512, 1024, 2048, 4096)
- Compression Format (platform-specific)
- Mipmap generation
- Read/Write Enabled (disable if not needed)

**Platform-specific compression:**
- iOS: PVRTC, ASTC
- Android: ETC2, ASTC
- PC: DXT, BC7
- WebGL: DXT, ETC2

**Reference:** Load [Texture Compression Guide](./references/texture-compression-guide.md)

### Model Optimization

**Import settings:**
- Scale Factor
- Mesh Compression
- Read/Write Enabled (disable for runtime)
- Optimize Mesh
- Animation Compression

### Audio Optimization

**Settings:**
- Load Type (Decompress On Load, Compressed In Memory, Streaming)
- Compression Format (PCM, Vorbis, ADPCM)
- Quality slider
- Force To Mono (for non-spatial audio)

## Scripts

Use `scripts/analyze_assets.py` to audit all assets and generate optimization recommendations.

**Reference:** Load [Asset Import Settings](./references/asset-import-settings.md)
