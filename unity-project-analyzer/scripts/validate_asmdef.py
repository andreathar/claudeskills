#!/usr/bin/env python3
"""
Unity Assembly Definition Validator

Validates .asmdef files for common issues and best practices:
- Circular dependency detection
- Naming conventions
- Platform configuration issues
- Reference validation
- Best practice violations

Usage:
    python validate_asmdef.py <project-path> [options]

Options:
    --check-circular    Check for circular dependencies
    --verbose          Enable verbose output
    --fix              Auto-fix simple issues (coming soon)
"""

import os
import sys
import json
import argparse
from pathlib import Path
from typing import Dict, List, Set, Tuple
from collections import defaultdict


class AsmdefValidator:
    def __init__(self, project_path: str, verbose: bool = False):
        self.project_path = Path(project_path)
        self.verbose = verbose
        self.asmdef_files = []
        self.issues = []
        self.warnings = []
        self.assemblies = {}

    def log(self, message: str):
        """Log message if verbose mode is enabled."""
        if self.verbose:
            print(f"[INFO] {message}")

    def add_issue(self, severity: str, file_path: str, message: str):
        """Add an issue to the report."""
        issue = {
            'severity': severity,  # 'error' or 'warning'
            'file': file_path,
            'message': message
        }

        if severity == 'error':
            self.issues.append(issue)
        else:
            self.warnings.append(issue)

    def validate(self) -> Dict:
        """Run full validation."""
        self.log("Starting assembly definition validation...")

        # Find all .asmdef files
        self.find_asmdef_files()

        # Parse and validate each file
        for asmdef_path in self.asmdef_files:
            self.validate_asmdef_file(asmdef_path)

        # Check for circular dependencies
        self.check_circular_dependencies()

        # Check for naming consistency
        self.check_naming_conventions()

        return self.generate_report()

    def find_asmdef_files(self):
        """Find all .asmdef files in the project."""
        assets_path = self.project_path / "Assets"
        packages_path = self.project_path / "Packages"

        if assets_path.exists():
            self.asmdef_files.extend(assets_path.rglob("*.asmdef"))

        if packages_path.exists():
            self.asmdef_files.extend(packages_path.rglob("*.asmdef"))

        self.log(f"Found {len(self.asmdef_files)} assembly definition files")

    def validate_asmdef_file(self, asmdef_path: Path):
        """Validate a single .asmdef file."""
        rel_path = str(asmdef_path.relative_to(self.project_path))

        try:
            with open(asmdef_path, 'r', encoding='utf-8') as f:
                content = f.read()
                asmdef = json.loads(content)

            # Store assembly info
            name = asmdef.get('name')
            if not name:
                self.add_issue('error', rel_path, "Missing required field: 'name'")
                return

            self.assemblies[name] = {
                'path': rel_path,
                'data': asmdef
            }

            # Validate structure
            self.validate_structure(rel_path, asmdef)

            # Validate naming
            self.validate_name(rel_path, name)

            # Validate references
            self.validate_references(rel_path, asmdef)

            # Validate platform configuration
            self.validate_platforms(rel_path, asmdef)

            # Check for best practices
            self.check_best_practices(rel_path, asmdef)

        except json.JSONDecodeError as e:
            self.add_issue('error', rel_path, f"Invalid JSON: {e}")
        except Exception as e:
            self.add_issue('error', rel_path, f"Error reading file: {e}")

    def validate_structure(self, file_path: str, asmdef: Dict):
        """Validate .asmdef file structure."""
        required_fields = ['name']
        for field in required_fields:
            if field not in asmdef:
                self.add_issue('error', file_path, f"Missing required field: '{field}'")

    def validate_name(self, file_path: str, name: str):
        """Validate assembly name."""
        # Check for spaces
        if ' ' in name:
            self.add_issue('error', file_path, f"Assembly name contains spaces: '{name}'")

        # Check for special characters
        if not name.replace('.', '').replace('_', '').replace('-', '').isalnum():
            self.add_issue('warning', file_path, f"Assembly name contains special characters: '{name}'")

        # Check naming convention
        if not ('.' in name or name[0].isupper()):
            self.add_issue('warning', file_path,
                         f"Assembly name should use PascalCase or dotted notation: '{name}'")

    def validate_references(self, file_path: str, asmdef: Dict):
        """Validate assembly references."""
        references = asmdef.get('references', [])

        if not isinstance(references, list):
            self.add_issue('error', file_path, "'references' must be an array")
            return

        # Check for duplicate references
        seen = set()
        for ref in references:
            if ref in seen:
                self.add_issue('warning', file_path, f"Duplicate reference: '{ref}'")
            seen.add(ref)

        # Check for self-reference
        name = asmdef.get('name')
        if name in references:
            self.add_issue('error', file_path, f"Assembly references itself: '{name}'")

    def validate_platforms(self, file_path: str, asmdef: Dict):
        """Validate platform configuration."""
        include_platforms = asmdef.get('includePlatforms', [])
        exclude_platforms = asmdef.get('excludePlatforms', [])

        # Check if both include and exclude are used
        if include_platforms and exclude_platforms:
            self.add_issue('error', file_path,
                         "Cannot use both 'includePlatforms' and 'excludePlatforms'")

        # Validate platform names
        valid_platforms = {
            'Editor', 'Android', 'iOS', 'WebGL',
            'WindowsStandalone64', 'macOSStandalone', 'LinuxStandalone64',
            'PS4', 'PS5', 'XboxOne', 'Switch'
        }

        for platform in include_platforms + exclude_platforms:
            if platform not in valid_platforms:
                self.add_issue('warning', file_path, f"Unknown platform: '{platform}'")

    def check_best_practices(self, file_path: str, asmdef: Dict):
        """Check for best practice violations."""
        name = asmdef.get('name', '')

        # Check for rootNamespace
        if 'rootNamespace' not in asmdef:
            self.add_issue('warning', file_path,
                         "Consider adding 'rootNamespace' for auto-namespacing")

        # Editor assemblies should include only Editor platform
        if 'Editor' in file_path or 'editor' in name.lower():
            include_platforms = asmdef.get('includePlatforms', [])
            if include_platforms and include_platforms != ['Editor']:
                self.add_issue('warning', file_path,
                             "Editor assembly should only include 'Editor' platform")

        # Test assemblies should not be auto-referenced
        if 'Test' in name or 'Tests' in name:
            if asmdef.get('autoReferenced', True):
                self.add_issue('warning', file_path,
                             "Test assemblies should have 'autoReferenced: false'")

            # Test assemblies should have UNITY_INCLUDE_TESTS constraint
            define_constraints = asmdef.get('defineConstraints', [])
            if 'UNITY_INCLUDE_TESTS' not in define_constraints:
                self.add_issue('warning', file_path,
                             "Test assemblies should include 'UNITY_INCLUDE_TESTS' in defineConstraints")

    def check_circular_dependencies(self):
        """Check for circular dependencies between assemblies."""
        self.log("Checking for circular dependencies...")

        dependencies = defaultdict(list)
        for name, info in self.assemblies.items():
            refs = info['data'].get('references', [])
            dependencies[name] = refs

        visited = set()
        rec_stack = set()

        def has_cycle(node: str, path: List[str]) -> bool:
            visited.add(node)
            rec_stack.add(node)
            path.append(node)

            for neighbor in dependencies.get(node, []):
                if neighbor not in self.assemblies:
                    continue  # Skip external references

                if neighbor not in visited:
                    if has_cycle(neighbor, path.copy()):
                        return True
                elif neighbor in rec_stack:
                    # Cycle detected
                    cycle_start = path.index(neighbor)
                    cycle_path = ' → '.join(path[cycle_start:] + [neighbor])
                    self.add_issue('error', 'Multiple files',
                                 f"Circular dependency detected: {cycle_path}")
                    return True

            rec_stack.remove(node)
            return False

        for assembly in self.assemblies.keys():
            if assembly not in visited:
                has_cycle(assembly, [])

    def check_naming_conventions(self):
        """Check for consistent naming conventions across assemblies."""
        self.log("Checking naming conventions...")

        assembly_names = list(self.assemblies.keys())

        # Check if names follow a consistent pattern
        dotted_count = sum(1 for name in assembly_names if '.' in name)
        non_dotted_count = len(assembly_names) - dotted_count

        if dotted_count > 0 and non_dotted_count > 0:
            self.add_issue('warning', 'Multiple files',
                         f"Inconsistent naming: {dotted_count} use dotted notation, "
                         f"{non_dotted_count} don't. Consider standardizing.")

    def generate_report(self) -> Dict:
        """Generate validation report."""
        return {
            'project_path': str(self.project_path),
            'total_assemblies': len(self.assemblies),
            'total_issues': len(self.issues),
            'total_warnings': len(self.warnings),
            'issues': self.issues,
            'warnings': self.warnings,
        }

    def print_report(self):
        """Print human-readable validation report."""
        report = self.generate_report()

        print("=" * 70)
        print("Unity Assembly Definition Validation Report")
        print("=" * 70)
        print(f"Project: {report['project_path']}")
        print(f"Total Assemblies: {report['total_assemblies']}")
        print(f"Total Issues: {report['total_issues']}")
        print(f"Total Warnings: {report['total_warnings']}")
        print()

        # Print errors
        if report['issues']:
            print("🔴 ERRORS")
            print("-" * 70)
            for issue in report['issues']:
                print(f"  File: {issue['file']}")
                print(f"  Error: {issue['message']}")
                print()

        # Print warnings
        if report['warnings']:
            print("🟡 WARNINGS")
            print("-" * 70)
            for warning in report['warnings']:
                print(f"  File: {warning['file']}")
                print(f"  Warning: {warning['message']}")
                print()

        # Summary
        if not report['issues'] and not report['warnings']:
            print("✅ No issues found! All assembly definitions are valid.")
        else:
            print("=" * 70)
            if report['issues']:
                print(f"❌ Found {report['total_issues']} error(s) that must be fixed.")
            if report['warnings']:
                print(f"⚠️  Found {report['total_warnings']} warning(s) to consider.")


def main():
    parser = argparse.ArgumentParser(
        description='Validate Unity assembly definition files'
    )
    parser.add_argument(
        'project_path',
        help='Path to Unity project root directory'
    )
    parser.add_argument(
        '--check-circular',
        action='store_true',
        help='Check for circular dependencies (default: always enabled)'
    )
    parser.add_argument(
        '--verbose',
        action='store_true',
        help='Enable verbose output'
    )
    parser.add_argument(
        '--json',
        action='store_true',
        help='Output as JSON'
    )

    args = parser.parse_args()

    # Validate project path
    project_path = Path(args.project_path)
    if not project_path.exists():
        print(f"Error: Project path does not exist: {project_path}", file=sys.stderr)
        sys.exit(1)

    # Check if it's a Unity project
    if not (project_path / "Assets").exists():
        print(f"Error: Not a valid Unity project (missing Assets/)", file=sys.stderr)
        sys.exit(1)

    # Run validation
    validator = AsmdefValidator(str(project_path), verbose=args.verbose)
    report = validator.validate()

    # Output results
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        validator.print_report()

    # Exit with error code if issues found
    sys.exit(1 if report['total_issues'] > 0 else 0)


if __name__ == '__main__':
    main()
