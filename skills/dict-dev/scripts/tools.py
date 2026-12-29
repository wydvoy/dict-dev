"""List what this computer and this project have to build with. It only reads, starts nothing and sends nothing.

python tools.py [project folder]

Names of connections (MCP servers) are listed, never their addresses, keys or settings.
"""
import json
import os
import platform
import re
import shutil
import subprocess
import sys
from pathlib import Path

HOME = Path.home()
SYSTEM = platform.system()

PROGRAMS = {
    "Code": ["git", "git-lfs", "gh", "node", "npm", "pnpm", "bun", "python3", "python", "uv", "cargo", "go", "dotnet", "java", "cmake", "docker"],
    "Picture, sound, film": ["ffmpeg", "magick", "inkscape", "gltfpack", "gltf-transform", "toktx", "sox"],
    "Phones": ["adb", "emulator", "xcodebuild", "flutter", "eas", "maestro"],
    "Agents": ["claude", "codex", "gemini", "cursor-agent", "opencode"],
}
VERSION = {"go": ["version"], "java": ["-version"], "ffmpeg": ["-version"], "xcodebuild": ["-version"]}
PROJECT = {
    "*.uproject": "Unreal", "ProjectSettings/ProjectVersion.txt": "Unity", "project.godot": "Godot", "package.json": "Node",
    "src-tauri/tauri.conf.json": "Tauri", "app.json": "Expo or React Native", "pubspec.yaml": "Flutter", "Cargo.toml": "Rust",
    "pyproject.toml": "Python", "requirements.txt": "Python", "*.sln": ".NET", "*.csproj": ".NET", "*.xcodeproj": "Xcode",
    "build.gradle*": "Gradle", "go.mod": "Go", "manifest.json": "Browser extension or web manifest",
}
LIBRARIES = ["three", "@babylonjs/core", "phaser", "pixi.js", "playcanvas", "@react-three/fiber", "react", "vue", "svelte", "next", "astro",
             "@tanstack/react-start", "vite", "electron", "@tauri-apps/api", "expo", "react-native", "@playwright/test", "playwright", "vitest"]


def ask(*command):
    try:
        done = subprocess.run(command, capture_output=True, text=True, errors="replace", timeout=8, stdin=subprocess.DEVNULL)
        told = done.stdout.strip() or done.stderr.strip()
        return re.sub(r"^Picked up .*\n?", "", told, flags=re.M) if done.returncode == 0 else ""
    except (OSError, subprocess.TimeoutExpired):
        return ""


def version(name, path):
    found = re.search(r"\d+(\.\d+)+", ask(path, *VERSION.get(name, ["--version"])))
    return found[0] if found else ""


def computer():
    lines = [f"{SYSTEM} {platform.release()}, {platform.machine()}, {os.cpu_count()} processor cores"]
    memory = 0
    if SYSTEM == "Linux":
        found = re.search(r"MemTotal:\s+(\d+)", Path("/proc/meminfo").read_text())
        memory = int(found[1]) * 1024 if found else 0
    elif SYSTEM == "Darwin":
        memory = int(ask("sysctl", "-n", "hw.memsize") or 0)
    elif SYSTEM == "Windows":
        memory = int(ask("powershell", "-NoProfile", "-Command", "(Get-CimInstance Win32_ComputerSystem).TotalPhysicalMemory") or 0)
    if memory:
        lines.append(f"{memory / 2 ** 30:.0f} GB memory")
    lines.append(f"{shutil.disk_usage(Path.cwd()).free / 2 ** 30:.0f} GB free on this disk")
    cards = ask("nvidia-smi", "--query-gpu=name,memory.total", "--format=csv,noheader")
    if not cards and SYSTEM == "Windows":
        cards = ask("powershell", "-NoProfile", "-Command", "(Get-CimInstance Win32_VideoController).Name")
    if not cards and SYSTEM == "Darwin":
        cards = "\n".join(re.findall(r"Chipset Model: (.+)", ask("system_profiler", "SPDisplaysDataType")))
    lines.append("graphics card: " + (", ".join(cards.splitlines()) or "none found, so speed can't be judged here and pictures are drawn slowly"))
    if SYSTEM == "Linux" and not (os.environ.get("DISPLAY") or os.environ.get("WAYLAND_DISPLAY")):
        lines.append("no display, so programs with a window don't open here")
    return lines


def places(*patterns):
    found = []
    for pattern in patterns:
        root = Path(pattern.split("*")[0]).parent if "*" in pattern else Path(pattern)
        try:
            found += sorted(root.glob(str(Path(pattern).relative_to(root)))) if "*" in pattern else [root] * root.exists()
        except (OSError, ValueError):
            pass
    return found


def engines():
    """Engines and Blender are usually not on the search path, so look where their installers put them."""
    files, local = os.environ.get("ProgramFiles", "C:/Program Files"), os.environ.get("LOCALAPPDATA", "")
    found = []
    blender = [Path(p) for p in [shutil.which("blender")] if p] + places(
        f"{files}/Blender Foundation/*/blender.exe", "/Applications/Blender*.app/Contents/MacOS/Blender", "/snap/bin/blender")
    for path in dict.fromkeys(blender):
        found.append(f"Blender {version('blender', str(path))}: {path}")
    package = ask(sys.executable, "-c", "import importlib.metadata as m; print(m.version('bpy'))")
    if re.fullmatch(r"[\d.]+", package):
        found.append(f"Blender as Python package bpy {package}, for {sys.executable}")
    for path in places(f"{files}/Unity/Hub/Editor/*/Editor/Unity.exe", "/Applications/Unity/Hub/Editor/*/Unity.app", f"{HOME}/Unity/Hub/Editor/*/Editor/Unity"):
        name = next((p for p in path.parts if re.match(r"\d+\.\d+", p)), "")
        found.append(f"Unity {name}: {path}")
    launcher = Path(os.environ.get("ProgramData", "C:/ProgramData"), "Epic/UnrealEngineLauncher/LauncherInstalled.dat")
    listed = []
    try:
        listed = [Path(i["InstallLocation"]) for i in json.loads(launcher.read_text(encoding="utf-8"))["InstallationList"] if i["AppName"].startswith("UE_")]
    except (OSError, ValueError, KeyError):
        pass
    for path in dict.fromkeys(listed + places(f"{files}/Epic Games/UE_*", "/Users/Shared/Epic Games/UE_*", f"{HOME}/UnrealEngine")):
        found.append(f"Unreal {path.name.removeprefix('UE_')}: {path}")
    godot = [Path(p) for p in map(shutil.which, ("godot", "godot4")) if p] + places(
        "/Applications/Godot*.app/Contents/MacOS/Godot", f"{files}/Godot*/Godot*.exe", f"{local}/Microsoft/WinGet/Links/godot*.exe")
    for path in dict.fromkeys(godot):
        found.append(f"Godot {version('godot', str(path))}: {path}")
    return found


def names_in(value):
    """Names of MCP servers anywhere in a settings file."""
    if isinstance(value, dict):
        for key, inner in value.items():
            if key in ("mcpServers", "mcp_servers", "servers") and isinstance(inner, dict):
                yield from inner
            else:
                yield from names_in(inner)


def connections(project):
    found = {}
    for path in [project / ".mcp.json", project / ".cursor/mcp.json", project / ".vscode/mcp.json", HOME / ".cursor/mcp.json", HOME / ".gemini/settings.json"]:
        try:
            for name in names_in(json.loads(path.read_text(encoding="utf-8"))):
                found.setdefault(name, path)
        except (OSError, ValueError):
            pass
    try:
        settings = json.loads((HOME / ".claude.json").read_text(encoding="utf-8"))
        here = settings.get("projects", {}).get(project.as_posix(), {})
        for name in [*settings.get("mcpServers", {}), *here.get("mcpServers", {})]:
            found.setdefault(name, HOME / ".claude.json")
    except (OSError, ValueError, AttributeError):
        pass
    for path in (project / ".codex/config.toml", HOME / ".codex/config.toml"):
        try:
            for name in re.findall(r'^\[mcp_servers\.("[^"]+"|[\w-]+)', path.read_text(encoding="utf-8"), flags=re.M):
                found.setdefault(name.strip('"'), path)
        except OSError:
            pass
    return [f"{name} ({path})" for name, path in found.items()]


def project_kind(project):
    lines = []
    for pattern, kind in PROJECT.items():
        hit = next(iter(sorted(project.glob(pattern))), None)
        if hit:
            lines.append(f"{kind}: {hit.relative_to(project)}")
    try:
        package = json.loads((project / "package.json").read_text(encoding="utf-8"))
        used = {**package.get("dependencies", {}), **package.get("devDependencies", {})}
        chosen = [f"{name} {used[name]}" for name in LIBRARIES if name in used]
        if chosen:
            lines.append("libraries: " + ", ".join(chosen))
    except (OSError, ValueError, AttributeError):
        pass
    for path, pattern in (("ProjectSettings/ProjectVersion.txt", r"m_EditorVersion: (\S+)"), ("project.godot", r'config/features=\S*?"([\d.]+)"')):
        try:
            found = re.search(pattern, (project / path).read_text(encoding="utf-8"))
            if found:
                lines.append(f"engine version {found[1]}")
        except OSError:
            pass
    for path in project.glob("*.uproject"):
        found = re.search(r'"EngineAssociation":\s*"([^"]+)"', path.read_text(encoding="utf-8", errors="replace"))
        if found:
            lines.append(f"engine version {found[1]}")
    return lines


def show(title, lines, nothing="nothing found"):
    print(f"{title}\n  " + "\n  ".join(lines or [nothing]))


def main():
    if len(sys.argv) > 1 and sys.argv[1] in ("-h", "--help"):
        return print(__doc__)
    project = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    if not project.is_dir():
        sys.exit(f"{project} is not a folder")
    show("This computer", computer())
    show("This project", project_kind(project), "no known project file, so it is new or something else")
    show("3D and engines", engines(), "no Blender, Unity, Unreal or Godot found in the usual places")
    for title, names in PROGRAMS.items():
        paths = {name: shutil.which(name) for name in names}
        show(title, [", ".join(f"{name} {version(name, path)}".strip() for name, path in paths.items() if path)] if any(paths.values()) else [])
    show("Connections (MCP servers in settings files)", connections(project), "none in the settings files, but look at your own tool list too")
    print("Not seen from here: tools and connectors your agent app has already loaded, paid accounts, and what is installed in unusual places.")


if __name__ == "__main__":
    main()
