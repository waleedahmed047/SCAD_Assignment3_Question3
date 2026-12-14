
from fastapi import FastAPI
from pydantic import BaseModel
from queue import Queue
from threading import Thread
import time

app = FastAPI(title="LibSeat Booking System")

# Booking request queue
booking_queue = Queue()

# Store completed bookings
completed_bookings = []

class Booking(BaseModel):
    student_id: int
    seat_id: int


# Confirmation simulation
def confirm_booking(booking):
    time.sleep(0.3)

    completed_bookings.append({
        "student_id": booking["student_id"],
        "seat_id": booking["seat_id"],
        "status": "confirmed"
    })


# Worker thread function
def worker():
    while True:
        booking = booking_queue.get()

        try:
            confirm_booking(booking)
        finally:
            booking_queue.task_done()


# Start background worker
Thread(target=worker, daemon=True).start()


# V1: Synchronous booking
@app.post("/v1/bookings")
def synchronous_booking(booking: Booking):

    data = booking.model_dump()

    confirm_booking(data)

    return {
        "status": "confirmed",
        "student_id": data["student_id"],
        "seat_id": data["seat_id"]
    }


# V2: Queue-based booking
@app.post("/v2/bookings")
def asynchronous_booking(booking: Booking):

    data = booking.model_dump()

    booking_queue.put(data)

    return {
        "status": "received",
        "student_id": data["student_id"],
        "seat_id": data["seat_id"]
    }


@app.get("/")
def home():
    return {"message": "LibSeat Booking API is running"}
