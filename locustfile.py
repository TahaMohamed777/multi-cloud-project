
from locust import HttpUser, task, between


class CloudUser(HttpUser):

    wait_time = between(1, 2)

    @task(1)
    def home(self):
        self.client.get("/")

    @task(1)
    def health(self):
        self.client.get("/health")

    @task(3)
    def benchmark(self):
        with self.client.get(
            "/benchmark",
            catch_response=True
        ) as response:
            try:
                data = response.json()

                if (
                    response.status_code == 200
                    and data.get("status") == "success"
                    and data.get("iterations") == 100000
                ):
                    response.success()
                else:
                    response.failure("Invalid benchmark result")

            except ValueError:
                response.failure("Invalid JSON response")
