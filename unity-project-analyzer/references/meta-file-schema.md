# Unity Meta File Schema

## Overview

Unity generates .meta files for every asset and folder in the Assets directory. These files contain metadata critical for asset management, including GUIDs, import settings, and asset type information.

## Purpose of Meta Files

Meta files serve several critical functions:

1. **Unique Asset Identification** - Each asset has a GUID (Globally Unique Identifier)
2. **Asset References** - Unity uses GUIDs to maintain references between assets
3. **Import Settings** - Store asset-specific import configuration
4. **Asset Type Information** - Define how Unity should process the asset
5. **Version Control** - Must be committed alongside assets

## File Format

Meta files use YAML (YAML Ain't Markup Language) format, making them human-readable and VCS-friendly.

## GUID System

### What is a GUID?

**GUID (Globally Unique Identifier):**
- 32-character hexadecimal string
- Generated when asset is first imported
- Remains constant even if asset is renamed or moved
- Used for all asset references in Unity

**Example GUID:**
```
guid: 8f9c4a5e2b1d3f7e9a6c4b2d8e5f1a3c
```

### Why GUIDs Matter

**Without GUIDs:**
- Moving/renaming assets would break all references
- Merge conflicts would be catastrophic
- Multiple assets with same name would conflict

**With GUIDs:**
- Assets can be safely renamed
- Assets can be moved to different folders
- References remain intact
- Version control works correctly

### GUID Rules

1. **Uniqueness:** Each asset must have a unique GUID in the project
2. **Persistence:** GUIDs should never change for an existing asset
3. **Portability:** GUIDs are the same across all machines
4. **Version Control:** .meta files (containing GUIDs) must be committed

## File ID System

### What is a File ID?

**File ID:**
- Local identifier within a YAML file
- Used to reference objects within the same file
- Repeated across different files (not globally unique)
- Combined with GUID for full reference

**Full Reference = GUID (file) + File ID (object within file)**

### Common File IDs

| Asset Type | File ID | Meaning |
|------------|---------|---------|
| Asset | Varies | Specific object in file |
| Prefab | 100100000 | Root prefab object |
| Material | Type 2 | Material asset |
| Texture | Type 3 | Processed texture |
| Script | 11500000 | MonoScript reference |

## Meta File Types

### 1. Folder Meta Files

**Example: MyFolder.meta**
```yaml
fileFormatVersion: 2
guid: 1a2b3c4d5e6f7a8b9c0d1e2f3a4b5c6d
folderAsset: yes
DefaultImporter:
  externalObjects: {}
  userData:
  assetBundleName:
  assetBundleVariant:
```

**Key Fields:**
- `guid` - Unique identifier for the folder
- `folderAsset: yes` - Marks this as a folder
- `DefaultImporter` - Folders use default importer

### 2. Script Meta Files

**Example: PlayerController.cs.meta**
```yaml
fileFormatVersion: 2
guid: 7e3f2a1b8c9d0e5f4a6b2c3d1e7f8a9b
MonoImporter:
  externalObjects: {}
  serializedVersion: 2
  defaultReferences: []
  executionOrder: 0
  icon: {instanceID: 0}
  userData:
  assetBundleName:
  assetBundleVariant:
```

**Key Fields:**
- `MonoImporter` - Import settings for C# scripts
- `executionOrder` - Script execution order (default 0)
- `defaultReferences` - Default serialized references
- `icon` - Custom script icon

**Execution Order:**
- Lower numbers execute first
- Default is 0
- Can be -32000 to +32000
- Set via Edit → Project Settings → Script Execution Order

### 3. Prefab Meta Files

**Example: Player.prefab.meta**
```yaml
fileFormatVersion: 2
guid: 9a8b7c6d5e4f3a2b1c0d9e8f7a6b5c4d
PrefabImporter:
  externalObjects: {}
  userData:
  assetBundleName:
  assetBundleVariant:
```

**Key Fields:**
- `PrefabImporter` - Handles prefab imports
- Simple structure (most data in .prefab file itself)

### 4. Texture Meta Files

**Example: PlayerTexture.png.meta**
```yaml
fileFormatVersion: 2
guid: 3c4d5e6f7a8b9c0d1e2f3a4b5c6d7e8f
TextureImporter:
  internalIDToNameTable: []
  externalObjects: {}
  serializedVersion: 12
  mipmaps:
    mipMapMode: 0
    enableMipMap: 1
    sRGBTexture: 1
    linearTexture: 0
    fadeOut: 0
    borderMipMap: 0
    mipMapsPreserveCoverage: 0
    alphaTestReferenceValue: 0.5
    mipMapFadeDistanceStart: 1
    mipMapFadeDistanceEnd: 3
  bumpmap:
    convertToNormalMap: 0
    externalNormalMap: 0
    heightScale: 0.25
    normalMapFilter: 0
  isReadable: 0
  streamingMipmaps: 0
  streamingMipmapsPriority: 0
  vTOnly: 0
  ignoreMipmapLimit: 0
  grayScaleToAlpha: 0
  generateCubemap: 6
  cubemapConvolution: 0
  seamlessCubemap: 0
  textureFormat: 1
  maxTextureSize: 2048
  textureSettings:
    serializedVersion: 2
    filterMode: 1
    aniso: 1
    mipBias: 0
    wrapU: 0
    wrapV: 0
    wrapW: 0
  nPOTScale: 1
  lightmap: 0
  compressionQuality: 50
  spriteMode: 0
  spriteExtrude: 1
  spriteMeshType: 1
  alignment: 0
  spritePivot: {x: 0.5, y: 0.5}
  spritePixelsToUnits: 100
  spriteBorder: {x: 0, y: 0, z: 0, w: 0}
  spriteGenerateFallbackPhysicsShape: 1
  alphaUsage: 1
  alphaIsTransparency: 0
  spriteTessellationDetail: -1
  textureType: 0
  textureShape: 1
  singleChannelComponent: 0
  flipbookRows: 1
  flipbookColumns: 1
  maxTextureSizeSet: 0
  compressionQualitySet: 0
  textureFormatSet: 0
  ignorePngGamma: 0
  applyGammaDecoding: 0
  swizzle: 50462976
  cookieLightType: 0
  platformSettings:
  - serializedVersion: 3
    buildTarget: DefaultTexturePlatform
    maxTextureSize: 2048
    resizeAlgorithm: 0
    textureFormat: -1
    textureCompression: 1
    compressionQuality: 50
    crunchedCompression: 0
    allowsAlphaSplitting: 0
    overridden: 0
    androidETC2FallbackOverride: 0
    forceMaximumCompressionQuality_BC6H_BC7: 0
  spriteSheet:
    serializedVersion: 2
    sprites: []
    outline: []
    physicsShape: []
    bones: []
    spriteID:
    internalID: 0
    vertices: []
    indices:
    edges: []
    weights: []
    secondaryTextures: []
    nameFileIdTable: {}
  mipmapLimitGroupName:
  pSDRemoveMatte: 0
  userData:
  assetBundleName:
  assetBundleVariant:
```

**Key Fields:**
- `maxTextureSize` - Maximum texture resolution
- `textureFormat` - Compression format
- `platformSettings` - Platform-specific overrides
- `mipmaps` - Mipmap generation settings
- `spriteMode` - 0=none, 1=single, 2=multiple
- `filterMode` - 0=point, 1=bilinear, 2=trilinear

### 5. Audio Meta Files

**Example: Explosion.wav.meta**
```yaml
fileFormatVersion: 2
guid: 4b5c6d7e8f9a0b1c2d3e4f5a6b7c8d9e
AudioImporter:
  externalObjects: {}
  serializedVersion: 7
  defaultSettings:
    serializedVersion: 2
    loadType: 0
    sampleRateSetting: 0
    sampleRateOverride: 44100
    compressionFormat: 1
    quality: 1
    conversionMode: 0
    preloadAudioData: 0
  platformSettingOverrides: {}
  forceToMono: 0
  normalize: 1
  loadInBackground: 0
  ambisonic: 0
  3D: 1
  userData:
  assetBundleName:
  assetBundleVariant:
```

**Key Fields:**
- `loadType` - 0=DecompressOnLoad, 1=CompressedInMemory, 2=Streaming
- `compressionFormat` - Audio compression
- `quality` - Compression quality (0-1)
- `forceToMono` - Convert stereo to mono
- `3D` - Use 3D spatial audio

### 6. Model/FBX Meta Files

**Example: Character.fbx.meta**
```yaml
fileFormatVersion: 2
guid: 5c6d7e8f9a0b1c2d3e4f5a6b7c8d9e0f
ModelImporter:
  serializedVersion: 22
  fileIDToRecycleName: {}
  externalObjects: {}
  materials:
    materialImportMode: 2
    materialName: 0
    materialSearch: 1
    materialLocation: 1
  animations:
    legacyGenerateAnimations: 4
    bakeSimulation: 0
    resampleCurves: 1
    optimizeGameObjects: 0
    removeConstantScaleCurves: 0
    motionNodeName:
    rigImportErrors:
    rigImportWarnings:
    animationImportErrors:
    animationImportWarnings:
    animationRetargetingWarnings:
    animationDoRetargetingWarnings: 0
    importAnimatedCustomProperties: 0
    importConstraints: 0
    animationCompression: 1
    animationRotationError: 0.5
    animationPositionError: 0.5
    animationScaleError: 0.5
    animationWrapMode: 0
    extraExposedTransformPaths: []
    extraUserProperties: []
    clipAnimations: []
    isReadable: 0
  meshes:
    lODScreenPercentages: []
    globalScale: 1
    meshCompression: 0
    addColliders: 0
    useSRGBMaterialColor: 1
    sortHierarchyByName: 1
    importCameras: 1
    importLights: 1
    nodeNameCollisionStrategy: 1
    fileIdsGeneration: 2
    swapUVChannels: 0
    generateSecondaryUV: 0
    useFileUnits: 1
    keepQuads: 0
    weldVertices: 1
    bakeAxisConversion: 0
    preserveHierarchy: 0
    skinWeightsMode: 0
    maxBonesPerVertex: 4
    minBoneWeight: 0.001
    optimizeBones: 1
    meshOptimizationFlags: -1
    indexFormat: 0
    secondaryUVAngleDistortion: 8
    secondaryUVAreaDistortion: 15.000001
    secondaryUVHardAngle: 88
    secondaryUVMarginMethod: 1
    secondaryUVMinLightmapResolution: 40
    secondaryUVMinObjectScale: 1
    secondaryUVPackMargin: 4
    useFileScale: 1
    strictVertexDataChecks: 0
  tangentSpace:
    normalSmoothAngle: 60
    normalImportMode: 0
    tangentImportMode: 3
    normalCalculationMode: 4
    legacyComputeAllNormalsFromSmoothingGroupsWhenMeshHasBlendShapes: 0
    blendShapeNormalImportMode: 1
    normalSmoothingSource: 0
  referencedClips: []
  importAnimation: 1
  humanDescription:
    serializedVersion: 3
    human: []
    skeleton: []
    armTwist: 0.5
    foreArmTwist: 0.5
    upperLegTwist: 0.5
    legTwist: 0.5
    armStretch: 0.05
    legStretch: 0.05
    feetSpacing: 0
    globalScale: 1
    rootMotionBoneName:
    hasTranslationDoF: 0
    hasExtraRoot: 0
    skeletonHasParents: 1
  lastHumanDescriptionAvatarSource: {instanceID: 0}
  autoGenerateAvatarMappingIfUnspecified: 1
  animationType: 2
  humanoidOversampling: 1
  avatarSetup: 0
  addHumanoidExtraRootOnlyWhenUsingAvatar: 1
  importBlendShapeDeformPercent: 1
  remapMaterialsIfMaterialImportModeIsNone: 0
  additionalBone: 0
  userData:
  assetBundleName:
  assetBundleVariant:
```

**Key Fields:**
- `globalScale` - Model scale multiplier
- `meshCompression` - Mesh compression level
- `importAnimation` - Import animations
- `animationType` - 0=none, 1=legacy, 2=generic, 3=humanoid
- `materials.materialImportMode` - How to import materials
- `normalImportMode` - Normal calculation method

### 7. Material Meta Files

**Example: PlayerMaterial.mat.meta**
```yaml
fileFormatVersion: 2
guid: 6d7e8f9a0b1c2d3e4f5a6b7c8d9e0f1a
NativeFormatImporter:
  externalObjects: {}
  mainObjectFileID: 2100000
  userData:
  assetBundleName:
  assetBundleVariant:
```

**Key Fields:**
- `NativeFormatImporter` - Unity's native asset format
- `mainObjectFileID` - Primary object in file (2100000 = Material)

## Common Meta File Fields

### Universal Fields (All Meta Files)

```yaml
fileFormatVersion: 2          # Meta file format version
guid: <32-char-hex-string>    # Globally unique identifier
```

### Common Optional Fields

```yaml
userData:                      # Custom user data (string)
assetBundleName:              # AssetBundle assignment
assetBundleVariant:           # AssetBundle variant
labels: []                    # Asset labels for searching
```

## Version Control Best Practices

### Critical Rules

1. **Always commit .meta files with their assets**
   - Asset without .meta = new GUID generated
   - .meta without asset = orphaned metadata

2. **Never manually edit GUIDs**
   - Unity generates GUIDs
   - Changing GUIDs breaks all references

3. **Git Configuration**
   ```gitignore
   # Always track .meta files
   !*.meta

   # Ignore meta files for Unity-generated files
   *.pidb.meta
   *.pdb.meta
   *.mdb.meta
   ```

4. **Merge Conflicts**
   - Take care with .meta file conflicts
   - If in doubt, choose one version consistently
   - Regenerate GUIDs only as last resort

### Git Workflow

**Adding New Asset:**
```bash
# Both asset and .meta file staged together
git add Assets/NewAsset.png
git add Assets/NewAsset.png.meta
git commit -m "Add new asset"
```

**Moving Asset:**
```bash
# Unity handles .meta file movement
# In Unity: Drag asset to new location
# Git will detect the move
git add -A
git commit -m "Reorganize assets"
```

**Deleting Asset:**
```bash
# Delete in Unity (removes both asset and .meta)
# Or manually delete both
git rm Assets/OldAsset.png
git rm Assets/OldAsset.png.meta
git commit -m "Remove old asset"
```

## Troubleshooting

### Issue: Missing .meta Files

**Symptoms:**
- "Meta file GUID conflict" warnings
- Broken asset references
- Inspector shows "Missing (Script)" or "Missing (Material)"

**Solutions:**
1. Regenerate .meta files (Unity auto-generates)
2. Restore from version control
3. Close Unity, delete Library/, reopen (regenerates all)

**Prevention:**
- Always commit .meta files
- Use Force Text Serialization mode
- Enable Visible Meta Files mode

### Issue: Duplicate GUIDs

**Symptoms:**
- "Assets have same GUID" error
- Unpredictable asset loading

**Causes:**
- Copying .meta files manually
- Incorrect merge conflict resolution
- Importing assets from external sources

**Solutions:**
1. Delete duplicate asset (keep one)
2. Delete .meta file for one asset (Unity regenerates)
3. Use Unity's GUID regeneration (risky, breaks references)

### Issue: GUID Changes After Reimport

**Cause:**
- .meta file was deleted or not committed
- Unity generated new .meta file

**Impact:**
- All references to the asset are broken
- Prefabs show missing references

**Recovery:**
1. Restore original .meta file from VCS
2. If unavailable, must manually relink references

## Meta File Analysis

### Checking Meta File Integrity

**Python Script Example:**
```python
import os
import yaml

def find_orphaned_meta_files(assets_path):
    """Find .meta files without corresponding assets."""
    orphaned = []
    for root, dirs, files in os.walk(assets_path):
        for file in files:
            if file.endswith('.meta'):
                asset_file = file[:-5]  # Remove .meta
                asset_path = os.path.join(root, asset_file)
                if not os.path.exists(asset_path):
                    orphaned.append(os.path.join(root, file))
    return orphaned

def find_missing_meta_files(assets_path):
    """Find assets without .meta files."""
    missing = []
    for root, dirs, files in os.walk(assets_path):
        for file in files:
            if not file.endswith('.meta'):
                meta_path = os.path.join(root, file + '.meta')
                if not os.path.exists(meta_path):
                    missing.append(os.path.join(root, file))
    return missing

def check_duplicate_guids(assets_path):
    """Find duplicate GUIDs in meta files."""
    guid_map = {}
    duplicates = []

    for root, dirs, files in os.walk(assets_path):
        for file in files:
            if file.endswith('.meta'):
                meta_path = os.path.join(root, file)
                with open(meta_path, 'r') as f:
                    try:
                        data = yaml.safe_load(f)
                        guid = data.get('guid')
                        if guid:
                            if guid in guid_map:
                                duplicates.append((guid, guid_map[guid], meta_path))
                            else:
                                guid_map[guid] = meta_path
                    except:
                        pass

    return duplicates
```

## Unity Project Settings

### Required Settings for VCS

**Edit → Project Settings → Editor:**

```
Asset Serialization Mode: Force Text
  - Serializes assets as YAML (human-readable)
  - Enables meaningful diffs
  - Required for proper version control

Default Behavior Mode: 3D (or 2D)
  - Affects default import settings

Sprite Packer Mode: (for 2D projects)
  - Configure sprite atlas packing

Version Control Mode: Visible Meta Files
  - Shows .meta files in file system
  - Required for version control
```

## Summary

### Meta File Checklist

✅ All assets have corresponding .meta files
✅ All .meta files have corresponding assets (no orphans)
✅ No duplicate GUIDs in project
✅ Force Text Serialization enabled
✅ Visible Meta Files mode enabled
✅ .meta files committed to version control
✅ .gitignore properly configured
✅ Team uses consistent Unity version
✅ Meta files never manually edited
✅ GUID conflicts resolved properly

### Key Takeaways

1. **GUIDs are permanent asset identifiers** - Never change them manually
2. **.meta files must be committed** - Asset without .meta loses its identity
3. **One asset = one .meta file** - Always pair them
4. **Force Text Serialization** - Required for proper VCS
5. **Visible Meta Files mode** - Required for VCS
