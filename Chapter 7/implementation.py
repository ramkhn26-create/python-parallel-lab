"""Chapter 7: Container-ready orchestrator running Chapters 2, 3, 4, and 6."""
import importlib.util
from pathlib import Path


def _load_and_run(module_path: Path, label: str) -> None:
    spec = importlib.util.spec_from_file_location(label, module_path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    print(f"\n--- {label} ---")
    module.run_demo()


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    stages = [
        (root / "Chapter 2" / "implementation.py", "Chapter 2"),
        (root / "Chapter 3" / "implementation.py", "Chapter 3"),
        (root / "Chapter 4" / "implementation.py", "Chapter 4"),
        (root / "Chapter 6" / "implementation.py", "Chapter 6"),
    ]
    for path, label in stages:
        _load_and_run(path, label)


if __name__ == "__main__":
    main()
