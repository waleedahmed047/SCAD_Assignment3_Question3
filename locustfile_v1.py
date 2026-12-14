
from locust import HttpUser, task, between


class V1User(HttpUser):

    wait_time = between(1, 2)

    @task
    def synchronous_booking(self):

        self.client.post(
            "/v1/bookings",
            json={
                "student_id": 101,
                "seat_id": 5
            }
        )
