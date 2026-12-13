import os
import pytest
import sys
from pathlib import Path

ludwig_envs = ["LUDWIG_EXE", "LUDWIG_PATH"]

# LUDWIG_VARIANT names the port under test, such as "go". A few tests check
# Pascal behaviour that a port has deliberately changed; they are marked
# pascal_only and skipped for any variant but the Pascal original, which is
# what an unset LUDWIG_VARIANT means.
ludwig_variant = os.getenv("LUDWIG_VARIANT", "pascal")
search_suffixes = [
    "src/ludwig",
    "build/ludwig",
    "bin/ludwig-debug",
    "bin/ludwig",
    "ludwig",
    "target/debug/ludwig",
    "target/release/ludwig",
]

def _compute_ludwig_path() -> Path:
    use_path = None
    for env_name in ludwig_envs:
        env = os.getenv(env_name)
        if env:
            use_path = Path(os.path.expandvars(env)).expanduser()
            break
    if not use_path:
        for suffix in search_suffixes:
            candidate = Path(__file__).parent.parent / suffix
            if candidate.exists():
                use_path = candidate
                break
    if not use_path:
        raise FileNotFoundError(
            f"Ludwig executable not found. "
            f"Set one of {ludwig_envs} to the correct executable path."
        )
    # normalize but don't require the file to exist during resolution
    use_path = use_path.resolve(strict=False)

    # fail fast if the target doesn't exist or isn't an executable file
    if not use_path.exists():
        raise FileNotFoundError(
            f"Ludwig executable not found at: {use_path!s}.\n"
            f"Set one of {ludwig_envs} to the correct executable path."
        )
    if not use_path.is_file():
        raise FileNotFoundError(f"Ludwig path exists but is not a file: {use_path!s}")
    if not os.access(str(use_path), os.X_OK):
        raise PermissionError(
            f"Ludwig executable at {use_path!s} is not executable; check permissions."
        )

    print(f"Using Ludwig executable at: {use_path}", file=sys.stderr)
    return use_path

_ludwig_path: Path | None = None

def ludwig_path() -> Path:
    if _ludwig_path is None:
        raise RuntimeError("Ludwig path not initialized")
    return _ludwig_path

def pytest_configure(config):
    config.addinivalue_line(
        "markers",
        "pascal_only: Pascal behaviour a port has deliberately changed; "
        "skipped unless LUDWIG_VARIANT is unset or 'pascal'",
    )

def pytest_collection_modifyitems(config, items):
    if ludwig_variant == "pascal":
        return
    skip = pytest.mark.skip(
        reason=f"Pascal behaviour, deliberately changed in the {ludwig_variant} port"
    )
    for item in items:
        if "pascal_only" in item.keywords:
            item.add_marker(skip)

def pytest_sessionstart(session):
    try:
        global _ludwig_path
        _ludwig_path = _compute_ludwig_path()
    except Exception as exc:
        pytest.exit(f"{exc}", returncode=2)
