#!/usr/bin/env python3
"""
Git diff analyzer for commit message generation.
Extracts staged/unstaged changes with detailed statistics, diff content,
and repository context (branch, recent commits, project type).
"""

import argparse
import subprocess
import json
import sys
import re
from pathlib import Path
from typing import Dict, List, Optional


class GitDiffAnalyzer:
    """Analyze git repository changes for commit message generation."""

    def __init__(self):
        self._verify_git_repo()

    def _verify_git_repo(self) -> None:
        """Verify we're in a git repository."""
        try:
            subprocess.run(
                ['git', 'rev-parse', '--git-dir'],
                capture_output=True,
                check=True
            )
        except subprocess.CalledProcessError:
            print("Error: Not a git repository", file=sys.stderr)
            sys.exit(1)

    def _run_git(self, args: List[str]) -> str:
        """
        Execute git command and return output.

        Args:
            args: Git command arguments

        Returns:
            Command output stripped of whitespace

        Raises:
            SystemExit: If git command fails
        """
        try:
            result = subprocess.run(
                ['git'] + args,
                capture_output=True,
                text=True,
                encoding='utf-8',
                errors='replace',
                check=True
            )
            return result.stdout.strip()
        except subprocess.CalledProcessError as e:
            error_msg = e.stderr.strip() or "Unknown git error"
            print(f"Git error: {error_msg}", file=sys.stderr)
            sys.exit(1)

    # ── File/Status ──────────────────────────────────────────────────────────

    def get_staged_files(self) -> List[str]:
        output = self._run_git(['diff', '--name-only', '--cached'])
        return [f for f in output.split('\n') if f]

    def get_unstaged_files(self) -> List[str]:
        output = self._run_git(['diff', '--name-only'])
        return [f for f in output.split('\n') if f]

    def get_file_status(self, staged: bool = True) -> List[Dict[str, str]]:
        """Get detailed status of staged or unstaged files."""
        flag = '--cached' if staged else ''
        cmd = ['diff', '--name-status'] + ([flag] if flag else [])
        output = self._run_git(cmd)
        files = []
        for line in output.split('\n'):
            if not line:
                continue
            parts = line.split('\t', 1)
            if len(parts) == 2:
                status, filepath = parts
                files.append({
                    'status': self._parse_status(status),
                    'file': filepath
                })
        return files

    def _parse_status(self, status: str) -> str:
        status_map = {
            'A': 'added',
            'M': 'modified',
            'D': 'deleted',
            'R': 'renamed',
            'C': 'copied',
            'T': 'type-changed'
        }
        return status_map.get(status[0], 'unknown')

    # ── Stats & Diff ─────────────────────────────────────────────────────────

    def get_diff_stats(self, staged: bool = True) -> Dict[str, int]:
        """Get statistics about staged or unstaged changes."""
        cmd = ['diff', '--cached', '--shortstat'] if staged else ['diff', '--shortstat']
        output = self._run_git(cmd)
        stats = {'files_changed': 0, 'insertions': 0, 'deletions': 0}
        if not output:
            return stats
        for part in output.split(','):
            part = part.strip()
            tokens = part.split()
            if not tokens:
                continue
            try:
                count = int(tokens[0])
            except ValueError:
                continue
            if 'file' in part:
                stats['files_changed'] = count
            elif 'insertion' in part:
                stats['insertions'] = count
            elif 'deletion' in part:
                stats['deletions'] = count
        return stats

    def get_full_diff(self, staged: bool = True) -> str:
        """Get complete unified diff."""
        cmd = ['diff', '--cached'] if staged else ['diff']
        return self._run_git(cmd)

    def get_smart_summary_diff(self, staged: bool = True,
                               max_lines_per_file: int = 40) -> str:
        """
        Return a diff that keeps the header + first N lines of each file,
        rather than hard-truncating the entire diff at a fixed line count.
        Preserves context for every changed file.
        """
        full_diff = self.get_full_diff(staged)
        sections = re.split(r'(?=^diff --git )', full_diff, flags=re.MULTILINE)
        result = []
        for section in sections:
            if not section.strip():
                continue
            lines = section.split('\n')
            if len(lines) > max_lines_per_file:
                truncated = '\n'.join(lines[:max_lines_per_file])
                remaining = len(lines) - max_lines_per_file
                result.append(f"{truncated}\n... (+{remaining} lines omitted)")
            else:
                result.append(section)
        return '\n'.join(result)

    # ── Repository Context ───────────────────────────────────────────────────

    def get_branch_name(self) -> str:
        """Return current branch name."""
        try:
            return self._run_git(['rev-parse', '--abbrev-ref', 'HEAD'])
        except SystemExit:
            return 'unknown'

    def get_recent_commits(self, n: int = 5) -> List[str]:
        """Return recent commit messages (one-line format)."""
        try:
            output = self._run_git(['log', f'-{n}', '--oneline'])
            return [line for line in output.split('\n') if line]
        except SystemExit:
            return []

    def detect_project_type(self) -> List[str]:
        """
        Detect project type(s) from common config files.
        Returns a list of detected types, e.g. ['node', 'typescript'].
        """
        indicators = {
            'node':       ['package.json'],
            'typescript': ['tsconfig.json'],
            'python':     ['pyproject.toml', 'setup.py', 'requirements.txt'],
            'rust':       ['Cargo.toml'],
            'go':         ['go.mod'],
            'java':       ['pom.xml', 'build.gradle'],
            'php':        ['composer.json'],
            'ruby':       ['Gemfile'],
            'dotnet':     ['.csproj', '.fsproj'],
            'docker':     ['Dockerfile', 'docker-compose.yml'],
        }
        root = Path('.')
        detected = []
        for ptype, files in indicators.items():
            for fname in files:
                # Support both exact filenames and glob patterns
                if fname.startswith('*'):
                    if list(root.glob(fname)):
                        detected.append(ptype)
                        break
                else:
                    # Check root and one level deep
                    if (root / fname).exists() or list(root.glob(f'**/{fname}'))[:1]:
                        detected.append(ptype)
                        break
        return detected

    # ── Main Analysis ────────────────────────────────────────────────────────

    def analyze(self, staged: bool = True, summary: bool = False,
                include_context: bool = True) -> Dict:
        """
        Perform complete analysis of staged or unstaged changes.

        Args:
            staged:          Analyze staged (True) or unstaged (False) changes
            summary:         Force abbreviated diff output
            include_context: Include branch/commits/project type context

        Returns:
            Analysis results dictionary
        """
        files = self.get_staged_files() if staged else self.get_unstaged_files()

        if not files:
            mode = "staged" if staged else "unstaged"
            print(f"Warning: No {mode} changes found", file=sys.stderr)
            if staged:
                print("Hint: Use 'git add' to stage changes", file=sys.stderr)

        stats = self.get_diff_stats(staged)
        file_status = self.get_file_status(staged)

        # Smart truncation for large changesets
        use_summary = summary or stats['files_changed'] > 50
        diff = self.get_smart_summary_diff(staged) if use_summary else self.get_full_diff(staged)

        result = {
            "files": files,
            "file_status": file_status,
            "stats": stats,
            "diff": diff,
            "diff_type": "summary" if use_summary else "full",
            "has_changes": len(files) > 0,
            "mode": "staged" if staged else "unstaged",
        }

        if include_context:
            result["context"] = {
                "branch": self.get_branch_name(),
                "recent_commits": self.get_recent_commits(),
                "project_types": self.detect_project_type(),
            }

        return result


# ── CLI ───────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        description='Analyze git diff for commit message generation',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s --staged --json
  %(prog)s --unstaged --json
  %(prog)s --staged --summary --json
  %(prog)s --staged --no-context --json
        """
    )

    mode_group = parser.add_mutually_exclusive_group(required=True)
    mode_group.add_argument(
        '--staged',
        action='store_true',
        help='Analyze staged changes (git add)'
    )
    mode_group.add_argument(
        '--unstaged',
        action='store_true',
        help='Analyze unstaged working-tree changes'
    )

    parser.add_argument(
        '--summary',
        action='store_true',
        help='Force abbreviated diff for large changesets'
    )
    parser.add_argument(
        '--json',
        action='store_true',
        help='Output in JSON format'
    )
    parser.add_argument(
        '--no-context',
        action='store_true',
        help='Skip branch/commits/project-type context'
    )

    args = parser.parse_args()

    analyzer = GitDiffAnalyzer()
    result = analyzer.analyze(
        staged=args.staged,
        summary=args.summary,
        include_context=not args.no_context,
    )

    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        print(f"Mode: {result['mode']}")
        print("\nChanged Files:")
        for item in result['file_status']:
            print(f"  {item['status']:12s} {item['file']}")
        print(f"\nStats: {result['stats']}")
        print(f"Diff type: {result['diff_type']}")
        if 'context' in result:
            ctx = result['context']
            print(f"\nBranch:        {ctx['branch']}")
            print(f"Project types: {', '.join(ctx['project_types']) or 'unknown'}")
            if ctx['recent_commits']:
                print("Recent commits:")
                for c in ctx['recent_commits']:
                    print(f"  {c}")

    sys.exit(0 if result['has_changes'] else 1)


if __name__ == '__main__':
    main()
