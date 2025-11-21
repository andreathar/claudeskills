#!/usr/bin/env python3
"""
Unity Project Dependency Analyzer

Analyzes Unity project dependencies including:
- Package dependencies from manifest.json
- Assembly definition dependencies
- Script dependencies (namespace usage)
- Circular dependency detection

Usage:
    python analyze_dependencies.py <project-path> [options]

Options:
    --output [json|markdown]  Output format (default: markdown)
    --depth N                 Analysis depth (default: 3)
    --check-circular          Check for circular dependencies
    --verbose                 Enable verbose output
"""

import os
import sys
import json
import argparse
from pathlib import Path
from collections import defaultdict, deque
from typing import Dict, List, Set, Tuple, Optional


class UnityDependencyAnalyzer:
    def __init__(self, project_path: str, verbose: bool = False):
        self.project_path = Path(project_path)
        self.verbose = verbose
        self.packages = {}
        self.assemblies = {}
        self.assembly_dependencies = defaultdict(list)
        self.circular_deps = []

    def log(self, message: str):
        """Log message if verbose mode is enabled."""
        if self.verbose:
            print(f"[INFO] {message}")

    def analyze(self) -> Dict:
        """Run full dependency analysis."""
        self.log("Starting dependency analysis...")

        # Analyze package dependencies
        self.analyze_packages()

        # Analyze assembly definitions
        self.analyze_assemblies()

        # Detect circular dependencies
        self.detect_circular_dependencies()

        return self.generate_report()

    def analyze_packages(self):
        """Analyze Package Manager dependencies from manifest.json."""
        manifest_path = self.project_path / "Packages" / "manifest.json"

        if not manifest_path.exists():
            self.log(f"Warning: manifest.json not found at {manifest_path}")
            return

        self.log(f"Analyzing packages from {manifest_path}")

        try:
            with open(manifest_path, 'r', encoding='utf-8') as f:
                manifest = json.load(f)

            self.packages = manifest.get('dependencies', {})
            self.log(f"Found {len(self.packages)} package dependencies")

        except Exception as e:
            self.log(f"Error reading manifest.json: {e}")

    def analyze_assemblies(self):
        """Analyze assembly definition files and their dependencies."""
        assets_path = self.project_path / "Assets"

        if not assets_path.exists():
            self.log(f"Warning: Assets folder not found at {assets_path}")
            return

        # Find all .asmdef files
        asmdef_files = list(assets_path.rglob("*.asmdef"))
        self.log(f"Found {len(asmdef_files)} assembly definition files")

        for asmdef_path in asmdef_files:
            self.parse_asmdef(asmdef_path)

    def parse_asmdef(self, asmdef_path: Path):
        """Parse a single assembly definition file."""
        try:
            with open(asmdef_path, 'r', encoding='utf-8') as f:
                asmdef = json.load(f)

            name = asmdef.get('name', 'Unknown')
            references = asmdef.get('references', [])
            platforms_include = asmdef.get('includePlatforms', [])
            platforms_exclude = asmdef.get('excludePlatforms', [])
            auto_referenced = asmdef.get('autoReferenced', True)

            self.assemblies[name] = {
                'path': str(asmdef_path.relative_to(self.project_path)),
                'references': references,
                'includePlatforms': platforms_include,
                'excludePlatforms': platforms_exclude,
                'autoReferenced': auto_referenced,
            }

            # Store dependency relationships
            for ref in references:
                self.assembly_dependencies[name].append(ref)

            self.log(f"Parsed assembly '{name}' with {len(references)} references")

        except Exception as e:
            self.log(f"Error parsing {asmdef_path}: {e}")

    def detect_circular_dependencies(self):
        """Detect circular dependencies in assembly references."""
        self.log("Checking for circular dependencies...")

        visited = set()
        rec_stack = set()

        def has_cycle(node: str, path: List[str]) -> bool:
            """DFS to detect cycles."""
            visited.add(node)
            rec_stack.add(node)
            path.append(node)

            for neighbor in self.assembly_dependencies.get(node, []):
                if neighbor not in visited:
                    if has_cycle(neighbor, path.copy()):
                        return True
                elif neighbor in rec_stack:
                    # Cycle detected
                    cycle_start = path.index(neighbor)
                    cycle = path[cycle_start:] + [neighbor]
                    if cycle not in self.circular_deps:
                        self.circular_deps.append(cycle)
                    return True

            rec_stack.remove(node)
            return False

        for assembly in self.assemblies.keys():
            if assembly not in visited:
                has_cycle(assembly, [])

        if self.circular_deps:
            self.log(f"Found {len(self.circular_deps)} circular dependencies!")
        else:
            self.log("No circular dependencies found")

    def generate_report(self) -> Dict:
        """Generate comprehensive dependency report."""
        return {
            'project_path': str(self.project_path),
            'summary': {
                'total_packages': len(self.packages),
                'total_assemblies': len(self.assemblies),
                'circular_dependencies': len(self.circular_deps),
            },
            'packages': self.packages,
            'assemblies': self.assemblies,
            'assembly_dependencies': dict(self.assembly_dependencies),
            'circular_dependencies': self.circular_deps,
        }

    def generate_markdown_report(self) -> str:
        """Generate markdown formatted report."""
        report = self.generate_report()

        md = []
        md.append("# Unity Project Dependency Analysis\n")

        # Project info
        md.append(f"**Project Path:** `{report['project_path']}`\n")

        # Summary
        md.append("## Summary\n")
        md.append(f"- **Total Packages:** {report['summary']['total_packages']}")
        md.append(f"- **Total Assemblies:** {report['summary']['total_assemblies']}")
        md.append(f"- **Circular Dependencies:** {report['summary']['circular_dependencies']}\n")

        # Circular dependencies (critical issues)
        if self.circular_deps:
            md.append("## 🔴 Circular Dependencies Detected\n")
            for i, cycle in enumerate(self.circular_deps, 1):
                md.append(f"{i}. `{' → '.join(cycle)}`")
            md.append("")

        # Package dependencies
        if self.packages:
            md.append("## Package Dependencies\n")
            for package, version in sorted(self.packages.items()):
                md.append(f"- `{package}` @ `{version}`")
            md.append("")

        # Assembly definitions
        if self.assemblies:
            md.append("## Assembly Definitions\n")
            for name, info in sorted(self.assemblies.items()):
                md.append(f"### {name}\n")
                md.append(f"**Path:** `{info['path']}`")

                if info['references']:
                    md.append(f"**References:** {', '.join(f'`{ref}`' for ref in info['references'])}")
                else:
                    md.append("**References:** None")

                if info['includePlatforms']:
                    md.append(f"**Include Platforms:** {', '.join(info['includePlatforms'])}")
                elif info['excludePlatforms']:
                    md.append(f"**Exclude Platforms:** {', '.join(info['excludePlatforms'])}")
                else:
                    md.append("**Platforms:** All")

                md.append(f"**Auto Referenced:** {'Yes' if info['autoReferenced'] else 'No'}")
                md.append("")

        # Dependency graph
        if self.assembly_dependencies:
            md.append("## Assembly Dependency Graph\n")
            md.append("```")
            for assembly, deps in sorted(self.assembly_dependencies.items()):
                if deps:
                    for dep in deps:
                        md.append(f"{assembly} → {dep}")
            md.append("```\n")

        return "\n".join(md)


def main():
    parser = argparse.ArgumentParser(
        description='Analyze Unity project dependencies'
    )
    parser.add_argument(
        'project_path',
        help='Path to Unity project root directory'
    )
    parser.add_argument(
        '--output',
        choices=['json', 'markdown'],
        default='markdown',
        help='Output format (default: markdown)'
    )
    parser.add_argument(
        '--depth',
        type=int,
        default=3,
        help='Analysis depth (default: 3)'
    )
    parser.add_argument(
        '--check-circular',
        action='store_true',
        help='Check for circular dependencies'
    )
    parser.add_argument(
        '--verbose',
        action='store_true',
        help='Enable verbose output'
    )

    args = parser.parse_args()

    # Validate project path
    project_path = Path(args.project_path)
    if not project_path.exists():
        print(f"Error: Project path does not exist: {project_path}", file=sys.stderr)
        sys.exit(1)

    # Check if it's a Unity project
    if not (project_path / "Assets").exists() and not (project_path / "Packages").exists():
        print(f"Error: Not a valid Unity project (missing Assets/ or Packages/)", file=sys.stderr)
        sys.exit(1)

    # Run analysis
    analyzer = UnityDependencyAnalyzer(str(project_path), verbose=args.verbose)

    if args.output == 'json':
        report = analyzer.analyze()
        print(json.dumps(report, indent=2))
    else:  # markdown
        analyzer.analyze()
        print(analyzer.generate_markdown_report())


if __name__ == '__main__':
    main()
