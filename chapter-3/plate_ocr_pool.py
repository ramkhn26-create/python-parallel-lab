"""Chapter 3: Multiprocessing workers & shared telemetry counter."""
from multiprocessing import Lock, Pool, Value


_shared_count = None
_shared_lock = None


def _init_worker(counter, lock) -> None:
    global _shared_count, _shared_lock
    _shared_count = counter
    _shared_lock = lock


def analyze_plate(plate_record: tuple[int, str]) -> dict:
    frame_id, plate = plate_record
    with _shared_lock:
        _shared_count.value += 1
        seq = _shared_count.value
    return {"seq": seq, "frame_id": frame_id, "plate": plate, "status": "verified"}


def run_demo() -> None:
    plates = [(101, "KHI-4821"), (102, "KHI-9034"), (103, "LHR-1120"), (104, "ISB-7741")]
    counter = Value("i", 0)
    lock = Lock()

    with Pool(processes=2, initializer=_init_worker, initargs=(counter, lock)) as pool:
        results = pool.map(analyze_plate, plates)

    for row in results:
        print(f"[CH3-MP] {row}")
    print(f"[CH3-DONE] Total verified: {counter.value}")


if __name__ == "__main__":
    run_demo()
