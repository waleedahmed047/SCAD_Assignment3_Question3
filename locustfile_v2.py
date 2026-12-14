
from locust import HttpUser, task, between


class V2User(HttpUser):

    wait_time = between(1, 2)

    @task
    def asynchronous_booking(self):

        self.client.post(
            "/v2/bookings",
            json={
                "student_id": 101,
                "seat_id": 5
            }
        )
