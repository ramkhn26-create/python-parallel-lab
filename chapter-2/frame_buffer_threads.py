"""Chapter 2: Thread synchronization & bounded frame buffer (Locks, Semaphores, Queue)."""
import queue
import threading
import time


def ingest_frames(buffer: queue.Queue, capacity_sem: threading.Semaphore, count: int) -> None:
    for frame_id in range(1, count + 1):
        capacity_sem.acquire()
        time.sleep(0.02)
        payload = {"frame_id": frame_id, "camera": "karachi-shahrah-01"}
        buffer.put(payload)
        print(f"[CH2-PRODUCER] Queued frame {frame_id}")


def process_frames(buffer: queue.Queue, capacity_sem: threading.Semaphore, total: int, lock: threading.Lock) -> None:
    processed = 0
    while True:
        item = buffer.get()
        if item is None:
            buffer.task_done()
            break
        with lock:
            processed += 1
            current = processed
        time.sleep(0.03)
        print(f"[CH2-CONSUMER] Processed #{current}: {item}")
        capacity_sem.release()
        buffer.task_done()


def run_demo() -> None:
    frame_buffer: queue.Queue = queue.Queue()
    slots = threading.Semaphore(3)
    stats_lock = threading.Lock()

    producer = threading.Thread(target=ingest_frames, args=(frame_buffer, slots, 6))
    consumer = threading.Thread(target=process_frames, args=(frame_buffer, slots, 6, stats_lock))

    producer.start()
    consumer.start()
    producer.join()

    frame_buffer.put(None)
    consumer.join()
    print("[CH2-DONE] Frame ingestion pipeline finished.")


if __name__ == "__main__":
    run_demo()
