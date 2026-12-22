"""Chapter 4: Asynchronous / concurrent batch scoring with ThreadPoolExecutor."""
from concurrent.futures import ThreadPoolExecutor, as_completed
import time


def score_candidate(record: dict) -> dict:
    time.sleep(0.05)
    confidence = round(0.82 + (record["id"] % 15) * 0.01, 2)
    return {**record, "confidence": confidence, "alert": confidence >= 0.90}


def run_demo() -> None:
    candidates = [
        {"id": 1, "plate": "KHI-4821"},
        {"id": 2, "plate": "KHI-9034"},
        {"id": 3, "plate": "LHR-1120"},
        {"id": 4, "plate": "ISB-7741"},
    ]
    with ThreadPoolExecutor(max_workers=3) as executor:
        futures = [executor.submit(score_candidate, item) for item in candidates]
        for fut in as_completed(futures):
            print(f"[CH4-ASYNC] {fut.result()}")


if __name__ == "__main__":
    run_demo()
