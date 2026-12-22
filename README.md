# Distributed Traffic Telemetry & ANPR Pipeline (Parallel Programming Lab)

Scenario-based implementation adapted from **Python Parallel Programming Cookbook (2nd Edition)** covering **Chapters 2, 3, 4, 6, and 7**.

## Scenario
Traffic camera frames from a Karachi corridor are ingested into a bounded thread-safe buffer, verified across multiprocessing workers, scored concurrently via an executor pool, broadcast over a TCP socket, and orchestrated with a container-ready runner.

## Chapter Mapping
- `chapter-2/frame_buffer_threads.py` — Threads, `Lock`, `Semaphore`, and `Queue` backpressure.
- `chapter-3/plate_ocr_pool.py` — `multiprocessing.Pool`, `Value`, and `Lock` for parallel plate checks.
- `chapter-4/async_scorer.py` — `ThreadPoolExecutor` concurrent confidence scoring.
- `chapter-6/telemetry_socket.py` — TCP socket server/client telemetry exchange.
- `chapter-7/pipeline_runner.py`, `Dockerfile`, `requirements.txt` — Containerized orchestration entry point.

## Run Locally (PowerShell)
```powershell
python chapter-7/pipeline_runner.py

