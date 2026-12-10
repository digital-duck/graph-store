"""`graph-store` command line: install the graph-store skill into Claude Code and check the setup.

    graph-store install-skill     put the skill in ~/.claude/skills (a symlink into the store checkout when one is registered)
    graph-store status            say whether openspec, the store and the skill are in place
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
from pathlib import Path

import click

from . import __version__

SKILL = "graph-store"
STORE_ID = "graph-store"


def claude_skills_dir() -> Path:
    """Claude Code's skills folder; honours CLAUDE_CONFIG_DIR like Claude Code does."""
    base = os.environ.get("CLAUDE_CONFIG_DIR")
    return (Path(base).expanduser() if base else Path.home() / ".claude") / "skills"


def skill_source() -> Path:
    """The skill that ships with this package: the packaged copy, else the repo checkout (editable install)."""
    here = Path(__file__).resolve().parent
    for candidate in (here / "skills" / SKILL, here.parents[1] / "skills" / SKILL):
        if (candidate / "SKILL.md").is_file():
            return candidate
    raise click.ClickException(f"cannot find the packaged skill (skills/{SKILL}/SKILL.md); reinstall graph-store")


def registered_store() -> Path | None:
    """The local checkout of the graph-store store as the openspec CLI knows it, or None."""
    try:
        done = subprocess.run(["openspec", "store", "list", "--json"], capture_output=True, text=True, timeout=30)
        stores = json.loads(done.stdout).get("stores", [])
    except (OSError, subprocess.SubprocessError, ValueError, AttributeError):
        return None
    for store in stores:
        if store.get("id") == STORE_ID and store.get("root"):
            return Path(store["root"])
    return None


def openspec_version() -> str | None:
    try:
        done = subprocess.run(["openspec", "--version"], capture_output=True, text=True, timeout=30)
    except (OSError, subprocess.SubprocessError):
        return None
    return done.stdout.strip() or None if done.returncode == 0 else None


def _files(folder: Path) -> dict[str, bytes]:
    return {str(p.relative_to(folder)): p.read_bytes() for p in sorted(folder.rglob("*")) if p.is_file()}


def same_content(a: Path, b: Path) -> bool:
    return a.is_dir() and b.is_dir() and _files(a) == _files(b)


def describe(dest: Path, expected: Path) -> str:
    """What is at `dest` compared with the skill `expected`."""
    if dest.is_symlink():
        if not dest.exists():
            return "broken link"
        return "linked, current" if same_content(dest.resolve(), expected) else "linked, differs from the expected skill"
    if dest.is_dir():
        return "copied, current" if same_content(dest, expected) else "copied, outdated"
    if dest.exists():
        return "not a directory"
    return "not installed"


def _remove(path: Path) -> None:
    if path.is_symlink() or path.is_file():
        path.unlink()
    else:
        shutil.rmtree(path)


def _store_skill(store: Path | None) -> Path | None:
    skill = store / "skills" / SKILL if store else None
    return skill if skill and (skill / "SKILL.md").is_file() else None


@click.group(context_settings={"help_option_names": ["-h", "--help"]})
@click.version_option(__version__, "-v", "--version", prog_name="graph-store")
def main() -> None:
    """Install and check the graph-store Claude Code skill (naming and commit rules for the shared OpenSpec store)."""


@main.command("install-skill")
@click.option("--mode", type=click.Choice(["auto", "link", "copy"]), default="auto", show_default=True,
              help="link = symlink into the registered store checkout (a git pull updates it); copy = a plain copy. "
                   "auto links when a checkout is registered and copies otherwise.")
@click.option("--skills-dir", type=click.Path(file_okay=False, path_type=Path), default=None,
              help="Claude Code skills folder (default: ~/.claude/skills, or $CLAUDE_CONFIG_DIR/skills).")
@click.option("--force", is_flag=True, help="Replace whatever is already installed under that name.")
@click.option("--dry-run", is_flag=True, help="Say what would happen and change nothing.")
def install_skill(mode: str, skills_dir: Path | None, force: bool, dry_run: bool) -> None:
    """Install the graph-store skill into Claude Code."""
    skills_dir = skills_dir or claude_skills_dir()
    dest = skills_dir / SKILL
    store_skill = _store_skill(registered_store())
    if mode == "auto":
        mode = "link" if store_skill else "copy"
    if mode == "link":
        if store_skill is None:
            raise click.ClickException(
                "no registered graph-store checkout with skills/graph-store; register one "
                "(`openspec store register PATH`) or use --mode copy")
        origin = store_skill
    else:
        origin = skill_source()

    if mode == "link" and dest.is_symlink() and dest.exists() and dest.resolve() == origin.resolve():
        click.echo(f"already installed: {dest} -> {origin}")
        return
    if mode == "copy" and not dest.is_symlink() and same_content(dest, origin):
        click.echo(f"already installed: {dest} (copy, current)")
        return

    exists = dest.is_symlink() or dest.exists()
    if exists and not force:
        raise click.ClickException(f"{dest} already exists ({describe(dest, origin)}); use --force to replace it")

    verb = "link" if mode == "link" else "copy"
    if dry_run:
        click.echo(f"would {'replace' if exists else 'create'} {dest}: {verb} of {origin}")
        return
    skills_dir.mkdir(parents=True, exist_ok=True)
    if exists:
        _remove(dest)
    if mode == "link":
        dest.symlink_to(origin, target_is_directory=True)
        click.echo(f"installed: {dest} -> {origin}")
    else:
        shutil.copytree(origin, dest)
        click.echo(f"installed: {dest} (copy of {origin})")
    click.echo("Restart Claude Code (or start a new session) so it picks the skill up.")


@main.command()
@click.option("--skills-dir", type=click.Path(file_okay=False, path_type=Path), default=None,
              help="Claude Code skills folder (default: ~/.claude/skills, or $CLAUDE_CONFIG_DIR/skills).")
def status(skills_dir: Path | None) -> None:
    """Check that openspec, the store and the skill are in place (exit 1 if not)."""
    skills_dir = skills_dir or claude_skills_dir()
    ok = True

    version = openspec_version()
    click.echo(f"openspec : {version or 'NOT FOUND on PATH'}")
    ok &= version is not None

    store = registered_store()
    click.echo(f"store    : {store if store else 'NOT REGISTERED (git clone, then `openspec store register PATH`)'}")
    ok &= store is not None

    expected = _store_skill(store) or skill_source()
    state = describe(skills_dir / SKILL, expected)
    click.echo(f"skill    : {state}  ({skills_dir / SKILL})")
    ok &= state.endswith("current")

    if not ok:
        raise SystemExit(1)
