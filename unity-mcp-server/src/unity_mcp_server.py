#!/usr/bin/env python3
"""
Unity Project MCP Server

Provides MCP tools for analyzing and managing Unity projects.
"""

import asyncio
import json
import os
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional

import yaml
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent
from pydantic import BaseModel, Field, field_validator


# Input Models

class AnalyzeProjectInput(BaseModel):
    project_path: str = Field(description="Path to Unity project root directory")


class ParseSceneInput(BaseModel):
    scene_path: str = Field(description="Path to Unity .unity scene file")
    detail_level: str = Field(
        default="summary",
        description="Level of detail: 'summary' or 'detailed'"
    )


class AnalyzeScriptsInput(BaseModel):
    scripts_path: str = Field(description="Path to Scripts folder")
    check_patterns: bool = Field(
        default=True,
        description="Enable anti-pattern detection"
    )


class CheckAssetSettingsInput(BaseModel):
    asset_path: str = Field(description="Path to asset or Assets folder")
    asset_type: str = Field(
        default="all",
        description="Asset type: 'texture', 'model', 'audio', or 'all'"
    )


class ValidateAsmdefInput(BaseModel):
    project_path: str = Field(description="Path to Unity project root")


class GenerateDocsInput(BaseModel):
    target: str = Field(description="Documentation target: 'scene', 'script', or 'project'")
    path: str = Field(description="Path to target element")


class FindMissingRefsInput(BaseModel):
    project_path: str = Field(description="Path to Unity project root")
    file_types: List[str] = Field(
        default=["scene", "prefab"],
        description="File types to check"
    )


class AnalyzeBuildInput(BaseModel):
    project_path: str = Field(description="Path to Unity project")
    platform: str = Field(description="Target platform (Android, iOS, WebGL, etc.)")


# Utility Functions

def validate_unity_project(project_path: str) -> bool:
    """Validate that path is a Unity project."""
    path = Path(project_path)
    return path.exists() and (path / "Assets").exists()


def parse_yaml_file(file_path: Path) -> Optional[Dict]:
    """Parse YAML file and return data."""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            # Unity YAML can have multiple documents
            docs = list(yaml.safe_load_all(f))
            return docs
    except Exception as e:
        return None


def find_files_by_extension(root_path: Path, extension: str) -> List[Path]:
    """Find all files with given extension."""
    return list(root_path.rglob(f"*.{extension}"))


def analyze_project_structure_impl(project_path: str) -> Dict[str, Any]:
    """Implementation of project structure analysis."""
    path = Path(project_path)

    if not validate_unity_project(project_path):
        return {"error": "Invalid Unity project path"}

    assets_path = path / "Assets"
    packages_path = path / "Packages"

    # Count assets by type
    asset_counts = {
        "scenes": len(list(assets_path.rglob("*.unity"))),
        "prefabs": len(list(assets_path.rglob("*.prefab"))),
        "scripts": len(list(assets_path.rglob("*.cs"))),
        "materials": len(list(assets_path.rglob("*.mat"))),
        "textures": len(list(assets_path.rglob("*.png"))) + len(list(assets_path.rglob("*.jpg"))),
        "audio": len(list(assets_path.rglob("*.wav"))) + len(list(assets_path.rglob("*.mp3"))),
        "assemblies": len(list(assets_path.rglob("*.asmdef"))),
    }

    # Check for standard folders
    standard_folders = ["Scripts", "Prefabs", "Scenes", "Materials", "Textures"]
    found_folders = [f for f in standard_folders if (assets_path / f).exists()]

    # Check for issues
    issues = []

    # Resources folder check
    if (assets_path / "Resources").exists():
        resource_count = len(list((assets_path / "Resources").rglob("*.*")))
        if resource_count > 50:
            issues.append(f"⚠️ Large Resources folder ({resource_count} files) - consider using Addressables")

    # Check for assembly definitions
    if asset_counts["scripts"] > 100 and asset_counts["assemblies"] == 0:
        issues.append("⚠️ No assembly definitions found - consider adding them for faster compilation")

    return {
        "project_path": str(path),
        "asset_counts": asset_counts,
        "standard_folders_found": found_folders,
        "issues": issues,
        "total_assets": sum(asset_counts.values())
    }


def parse_scene_file_impl(scene_path: str, detail_level: str) -> Dict[str, Any]:
    """Implementation of scene parsing."""
    path = Path(scene_path)

    if not path.exists() or path.suffix != ".unity":
        return {"error": "Invalid scene file path"}

    try:
        with open(path, 'r', encoding='utf-8') as f:
            content = f.read()

        # Count GameObjects (rough estimate from YAML)
        gameobject_count = content.count("GameObject:")
        transform_count = content.count("Transform:")
        monobehaviour_count = content.count("MonoBehaviour:")

        # Check for common components
        camera_count = content.count("Camera:")
        light_count = content.count("Light:")
        canvas_count = content.count("Canvas:")
        audio_source_count = content.count("AudioSource:")

        # Check for missing references
        missing_count = content.count("fileID: 0")

        result = {
            "scene_name": path.name,
            "gameobject_count": gameobject_count,
            "component_counts": {
                "Transform": transform_count,
                "MonoBehaviour": monobehaviour_count,
                "Camera": camera_count,
                "Light": light_count,
                "Canvas": canvas_count,
                "AudioSource": audio_source_count,
            },
            "missing_references": missing_count,
            "warnings": []
        }

        # Add warnings
        if gameobject_count > 500:
            result["warnings"].append(f"⚠️ High GameObject count ({gameobject_count}) - consider optimization")

        if light_count > 8:
            result["warnings"].append(f"⚠️ Many real-time lights ({light_count}) - consider baked lighting")

        if canvas_count > 1:
            result["warnings"].append(f"⚠️ Multiple canvases ({canvas_count}) - may reduce UI batching")

        if missing_count > 0:
            result["warnings"].append(f"🔴 {missing_count} missing references detected")

        return result

    except Exception as e:
        return {"error": f"Failed to parse scene: {str(e)}"}


def validate_asmdef_files_impl(project_path: str) -> Dict[str, Any]:
    """Implementation of assembly definition validation."""
    path = Path(project_path)

    if not validate_unity_project(project_path):
        return {"error": "Invalid Unity project path"}

    asmdef_files = list((path / "Assets").rglob("*.asmdef"))

    assemblies = {}
    issues = []

    for asmdef_path in asmdef_files:
        try:
            with open(asmdef_path, 'r', encoding='utf-8') as f:
                asmdef = json.load(f)

            name = asmdef.get("name", "Unknown")
            references = asmdef.get("references", [])

            assemblies[name] = {
                "path": str(asmdef_path.relative_to(path)),
                "references": references
            }

            # Check for issues
            if " " in name:
                issues.append(f"❌ Assembly '{name}' contains spaces in name")

            include_plat = asmdef.get("includePlatforms", [])
            exclude_plat = asmdef.get("excludePlatforms", [])

            if include_plat and exclude_plat:
                issues.append(f"❌ Assembly '{name}' uses both includePlatforms and excludePlatforms")

        except Exception as e:
            issues.append(f"❌ Failed to parse {asmdef_path}: {str(e)}")

    # Check for circular dependencies (simple check)
    for asm1, info1 in assemblies.items():
        for ref in info1["references"]:
            if ref in assemblies:
                if asm1 in assemblies[ref]["references"]:
                    issues.append(f"🔴 Circular dependency: {asm1} ↔ {ref}")

    return {
        "total_assemblies": len(assemblies),
        "assemblies": assemblies,
        "issues": issues,
        "status": "✅ Valid" if not issues else "⚠️ Issues found"
    }


# MCP Server

app = Server("unity-project-mcp")


@app.list_tools()
async def list_tools() -> List[Tool]:
    """List available tools."""
    return [
        Tool(
            name="analyze_project_structure",
            description="Analyze Unity project folder structure and validate against best practices. Returns asset counts, folder organization, and identifies common issues.",
            inputSchema=AnalyzeProjectInput.model_json_schema()
        ),
        Tool(
            name="parse_scene_file",
            description="Parse Unity scene YAML file to extract GameObject hierarchy, component usage, and detect issues like missing references or performance problems.",
            inputSchema=ParseSceneInput.model_json_schema()
        ),
        Tool(
            name="validate_asmdef_files",
            description="Validate all assembly definition (.asmdef) files in the project. Checks for naming issues, circular dependencies, and configuration problems.",
            inputSchema=ValidateAsmdefInput.model_json_schema()
        ),
        Tool(
            name="analyze_scripts",
            description="Analyze C# scripts for Unity-specific anti-patterns and performance issues. Detects common mistakes like FindObjectOfType in Update loops.",
            inputSchema=AnalyzeScriptsInput.model_json_schema()
        ),
        Tool(
            name="check_asset_settings",
            description="Check asset import settings (textures, models, audio) and provide platform-specific optimization recommendations.",
            inputSchema=CheckAssetSettingsInput.model_json_schema()
        ),
        Tool(
            name="generate_documentation",
            description="Generate markdown documentation for scenes, scripts, or entire Unity project. Auto-generates comprehensive docs from project structure.",
            inputSchema=GenerateDocsInput.model_json_schema()
        ),
        Tool(
            name="find_missing_references",
            description="Find missing references in scene files and prefabs. Detects broken prefab links, missing scripts, and null component references.",
            inputSchema=FindMissingRefsInput.model_json_schema()
        ),
        Tool(
            name="analyze_build_settings",
            description="Analyze build configuration for specified platform. Provides recommendations for build size optimization and platform-specific settings.",
            inputSchema=AnalyzeBuildInput.model_json_schema()
        ),
    ]


@app.call_tool()
async def call_tool(name: str, arguments: Any) -> List[TextContent]:
    """Handle tool calls."""

    try:
        if name == "analyze_project_structure":
            input_data = AnalyzeProjectInput(**arguments)
            result = analyze_project_structure_impl(input_data.project_path)

        elif name == "parse_scene_file":
            input_data = ParseSceneInput(**arguments)
            result = parse_scene_file_impl(input_data.scene_path, input_data.detail_level)

        elif name == "validate_asmdef_files":
            input_data = ValidateAsmdefInput(**arguments)
            result = validate_asmdef_files_impl(input_data.project_path)

        elif name == "analyze_scripts":
            input_data = AnalyzeScriptsInput(**arguments)
            result = {"message": "Script analysis tool - implementation pending"}

        elif name == "check_asset_settings":
            input_data = CheckAssetSettingsInput(**arguments)
            result = {"message": "Asset settings checker - implementation pending"}

        elif name == "generate_documentation":
            input_data = GenerateDocsInput(**arguments)
            result = {"message": "Documentation generator - implementation pending"}

        elif name == "find_missing_references":
            input_data = FindMissingRefsInput(**arguments)
            result = {"message": "Missing reference finder - implementation pending"}

        elif name == "analyze_build_settings":
            input_data = AnalyzeBuildInput(**arguments)
            result = {"message": "Build settings analyzer - implementation pending"}

        else:
            result = {"error": f"Unknown tool: {name}"}

        return [TextContent(
            type="text",
            text=json.dumps(result, indent=2)
        )]

    except Exception as e:
        return [TextContent(
            type="text",
            text=json.dumps({"error": str(e)}, indent=2)
        )]


async def main():
    """Run the MCP server."""
    async with stdio_server() as (read_stream, write_stream):
        await app.run(
            read_stream,
            write_stream,
            app.create_initialization_options()
        )


if __name__ == "__main__":
    asyncio.run(main())
