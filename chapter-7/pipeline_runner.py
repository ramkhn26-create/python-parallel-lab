"""Chapter 7: Container-ready orchestrator running Chapters 2, 3, 4, and 6 in sequence."""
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
        (root / "chapter-2" / "frame_buffer_threads.py", "Chapter 2: Threads & Semaphores"),
        (root / "chapter-3" / "plate_ocr_pool.py", "Chapter 3: Multiprocessing Pool"),
        (root / "chapter-4" / "async_scorer.py", "Chapter 4: Executor Scoring"),
        (root / "chapter-6" / "telemetry_socket.py", "Chapter 6: Socket Telemetry"),
    ]
    for path, label in stages:
        _load_and_run(path, label)


if __name__ == "__main__":
    main()
