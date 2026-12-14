# LibSeat Booking System – FastAPI & Locust

## Project Description

LibSeat is a library seat-booking prototype developed using Python and FastAPI. It compares two approaches for handling booking requests under load.

Each booking confirmation simulates a processing delay of approximately 300 milliseconds.

- **V1 – Synchronous booking:** The request waits for the confirmation process to finish before returning a response.
- **V2 – Queue-based booking:** The request is added to an in-memory queue and returns `received` immediately. A background worker processes the booking.

Locust is used to test both endpoints with 100 and 200 concurrent users.

## Technologies Used

- Python
- FastAPI
- Uvicorn
- Locust
- Python `threading` and `queue`

## Project Structure

```text
Assignment_3/
├── main.py
├── locustfile_v1.py
├── locustfile_v2.py
├── requirements.txt
└── README.md
```

If you also keep a combined `locustfile.py`, include it in the repository.

## Requirements

- Python 3.9 or newer
- pip

Check your Python installation:

```powershell
python --version
```

## Installation and Setup

Open PowerShell in the project folder.

### 1. Create a virtual environment

```powershell
python -m venv venv
```

### 2. Activate it (Windows PowerShell)

```powershell
.\venv\Scripts\Activate
```

If PowerShell blocks activation, you can instead run the commands below using the environment's Python:

```powershell
.\venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 3. Install dependencies

Create `requirements.txt` with:

```text
fastapi
uvicorn
locust
```

Then run:

```powershell
pip install -r requirements.txt
```

## Run the FastAPI Server

In the first terminal, start the API:

```powershell
uvicorn main:app --reload
```

The server runs at:

```text
http://127.0.0.1:8000
```

Open the interactive API documentation:

http://127.0.0.1:8000/docs

Keep this terminal running while you perform the Locust tests.

## Test the API Manually

In Swagger UI (`/docs`), try these endpoints:

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Check that the API is running |
| POST | `/v1/bookings` | Synchronous booking |
| POST | `/v2/bookings` | Queue-based booking |

Use this JSON body for either POST endpoint:

```json
{
  "student_id": 101,
  "seat_id": 5
}
```

Expected V1 response:

```json
{
  "status": "confirmed",
  "student_id": 101,
  "seat_id": 5
}
```

Expected V2 response:

```json
{
  "status": "received",
  "student_id": 101,
  "seat_id": 5
}
```

For V2, `received` means the request was accepted into the queue; it does not mean background confirmation has finished.

## Load Testing with Locust

Open a **second PowerShell terminal** in the same project folder. Make sure the FastAPI server is still running in the first terminal.

Run each test separately.

### Test 1: V1 with 100 users

```powershell
locust -f locustfile_v1.py --host http://127.0.0.1:8000 --headless -u 100 -r 10 -t 60s
```

### Test 2: V1 with 200 users

```powershell
locust -f locustfile_v1.py --host http://127.0.0.1:8000 --headless -u 200 -r 10 -t 60s
```

### Test 3: V2 with 100 users

```powershell
locust -f locustfile_v2.py --host http://127.0.0.1:8000 --headless -u 100 -r 10 -t 60s
```

### Test 4: V2 with 200 users

```powershell
locust -f locustfile_v2.py --host http://127.0.0.1:8000 --headless -u 200 -r 10 -t 60s
```

### Command options

- `-f`: Locust test file.
- `--host`: FastAPI server address.
- `--headless`: Run without the Locust web interface.
- `-u`: Target number of concurrent users.
- `-r`: User spawn rate per second.
- `-t`: Test duration.

Only change the user count between the 100-user and 200-user runs. Keep the spawn rate and duration the same.

## Record the Results

For each run, record the actual values printed by Locust:

- Request count
- Failure count
- Average response time
- 95th percentile (p95) response time
- Requests per second

The assignment target is **p95 ≤ 1,000 ms** for a booking request.

| Variant | Users | Requests | Failures | p95 response time | Meets 1-second target? |
|---|---:|---:|---:|---:|---|
| V1 | 100 | To measure | To measure | To measure | To determine |
| V1 | 200 | To measure | To measure | To measure | To determine |
| V2 | 100 | To measure | To measure | To measure | To determine |
| V2 | 200 | To measure | To measure | To measure | To determine |

Do not enter estimated or invented performance values. Use your own Locust output and save screenshots of all four test runs.

**Important interpretation:** V2 measures how quickly the API accepts a booking into the in-memory queue. Its low HTTP response time is not the same as the time until the booking is fully confirmed. The queue's processing delay and backlog should be discussed separately.

## Comparison and Trade-offs

### V1 – Synchronous

- The server completes the confirmation step before responding.
- The client receives the confirmation in the response.
- The request takes at least the simulated processing time.
- Under heavy load, requests may wait for server capacity.

### V2 – Queue and worker thread

- The API responds after placing the request in the queue.
- Confirmation is processed in the background.
- The client receives an acknowledgement before final confirmation.
- An in-memory queue can lose pending work if the process stops or crashes.
- A production system should use durable storage or a persistent message queue.

## Conclusion

This project compares synchronous booking with queue-based background processing. Locust results at 100 and 200 users are used to evaluate the p95 HTTP response time against the one-second target. The queue-based approach can acknowledge requests quickly, but final confirmation may be delayed. The final decision should consider both API response time and the time required to complete each booking.

## Prototype Limitations

This is an educational performance-testing spike, not a production-ready booking system. The sample implementation uses in-memory data and does not provide persistent storage, atomic seat allocation, duplicate-seat protection, or recovery of queued work after a restart. These protections would be required in a real library booking system.
