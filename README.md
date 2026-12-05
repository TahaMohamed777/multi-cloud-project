# Multi-Cloud Deployment and Performance Comparison

## Project Overview

This project demonstrates the deployment of a single application across two different cloud providers, Amazon Web Services (AWS) and PythonAnywhere, using a shared GitHub codebase.

The primary objective is to evaluate and compare cloud hosting solutions in terms of performance, response time, reliability, throughput, and operational cost.

## Project Objectives

- Deploy a single Flask application on two cloud providers.
- Maintain a centralized source code repository.
- Use Docker for containerized deployment on AWS.
- Conduct repeated performance tests using Locust.
- Compare cloud infrastructure costs and application performance.
- Present experimental results through an interactive dashboard.

## Technologies Used

| Technology | Purpose |
|---|---|
| AWS EC2 | Infrastructure-as-a-Service hosting |
| PythonAnywhere | Managed Python application hosting |
| Python 3.12 | Application development |
| Flask 3.1.0 | Backend framework |
| Docker | Application containerization |
| Gunicorn | Production WSGI server on AWS |
| GitHub | Source code management |
| GitHub Pages | Dashboard hosting |
| Locust | Performance and load testing |
| HTML, CSS, JavaScript | Interactive dashboard |

## System Architecture

The application is maintained in a single GitHub repository and deployed independently to both cloud providers.

- AWS: Ubuntu Server 24.04 LTS, EC2 t3.micro, Docker, and Gunicorn.
- PythonAnywhere: Python 3.12, Virtual Environment, and managed WSGI hosting.
- Performance testing: Locust running on an external Windows client.
- Results visualization: Interactive dashboard hosted on GitHub Pages.

## Live Application Links

- AWS: http://13.60.179.237/
- PythonAnywhere: https://tahamohamed777.pythonanywhere.com/
- Dashboard: https://tahamohamed777.github.io/multi-cloud-project/dashboard.html

The AWS public IP address may change when the instance is stopped and restarted.

## API Endpoints

| Endpoint | Description |
|---|---|
| GET / | Returns application and cloud provider information. |
| GET /health | Returns application health status and uptime. |
| GET /benchmark | Executes 100,000 SHA-256 operations and reports execution time. |

## Deployment Configuration

### AWS EC2

- Instance type: t3.micro
- Region: Stockholm (eu-north-1)
- CPU: 2 vCPUs
- Memory: 1 GiB
- Storage: 8 GiB gp3
- Operating system: Ubuntu Server 24.04 LTS
- Deployment method: Docker
- CPU credit specification: Standard

### PythonAnywhere

- Subscription: Free Beginner Account
- Python version: 3.12
- Deployment method: Managed WSGI
- Virtual environment: multicloud
- File storage quota: 512 MB

## AWS Deployment Instructions

Install Docker and Git:

    sudo apt update
    sudo apt install -y docker.io git
    sudo systemctl enable --now docker

Clone the repository:

    git clone https://github.com/TahaMohamed777/multi-cloud-project.git
    cd multi-cloud-project

Build the Docker image:

    sudo docker build -t multi-cloud-app .

Run the application:

    sudo docker run -d --name multi-cloud-aws --restart unless-stopped -p 80:8000 -e CLOUD_PROVIDER=AWS multi-cloud-app

Verify application health:

    curl http://localhost/health

## PythonAnywhere Deployment Instructions

Clone the same GitHub repository:

    git clone https://github.com/TahaMohamed777/multi-cloud-project.git
    cd multi-cloud-project

Create a Python virtual environment:

    python3.12 -m venv ~/.virtualenvs/multicloud
    source ~/.virtualenvs/multicloud/bin/activate
    pip install -r requirements.txt

Create a manually configured web application using Python 3.12.

Configure the WSGI file:

    import os
    import sys

    path = '/home/Tahamohamed777/multi-cloud-project'

    if path not in sys.path:
        sys.path.insert(0, path)

    os.environ["CLOUD_PROVIDER"] = "PythonAnywhere"

    from app import app as application

Set the virtual environment path and reload the web application.

## Performance Testing Methodology

Performance tests were conducted on December 5, 2026, using Locust 2.48.0.

| Parameter | Configuration |
|---|---|
| Concurrent users | 2 |
| Spawn rate | 1 user per second |
| Test duration | 30 seconds per experiment |
| Number of experiments | 3 per provider |
| Total experiments | 6 |
| Request waiting time | 1–2 seconds |
| Benchmark workload | 100,000 SHA-256 operations |

Both providers were tested using the same Locust script, workload configuration, and client device.

## Experimental Results

### AWS EC2

| Metric | Test 1 | Test 2 | Test 3 |
|---|---:|---:|---:|
| Requests | 34 | 31 | 32 |
| Average response time (ms) | 208 | 198 | 253 |
| P95 latency (ms) | 270 | 260 | 310 |
| Throughput (req/s) | 1.19 | 1.12 | 1.11 |
| Failed requests | 0 | 0 | 0 |

### PythonAnywhere

| Metric | Test 1 | Test 2 | Test 3 |
|---|---:|---:|---:|
| Requests | 32 | 33 | 34 |
| Average response time (ms) | 380 | 275 | 263 |
| P95 latency (ms) | 790 | 590 | 450 |
| Throughput (req/s) | 1.10 | 1.15 | 1.20 |
| Failed requests | 0 | 0 | 0 |

## Overall Performance Comparison

| Metric | AWS EC2 | PythonAnywhere |
|---|---:|---:|
| Mean response time | 219.67 ms | 306.00 ms |
| Mean P95 latency | 280 ms | 610 ms |
| Mean throughput | 1.14 req/s | 1.15 req/s |
| Minimum response time | 156 ms | 145 ms |
| Maximum response time | 1392 ms | 1434 ms |
| Total requests | 97 | 99 |
| Failed requests | 0 | 0 |
| Observed success rate | 100% | 100% |
| Observed error rate | 0% | 0% |

The reported means are arithmetic averages of the three independent experiments. Mean P95 latency represents the average of the individual test percentiles rather than a pooled percentile.

## Cost Analysis

The estimated monthly AWS operating cost assumes 730 hours of continuous operation.

| Cost Component | AWS | PythonAnywhere |
|---|---:|---:|
| Compute | $7.88 | $0.00 |
| Storage | $0.67 | $0.00 |
| Public IPv4 | $3.65 | $0.00 |
| Estimated monthly total | $12.20 | $0.00 |
| Reported cost during evaluation | $0.00 | $0.00 |

The AWS account had $138.51 in remaining promotional credits at the time of evaluation.

The monthly cost is an estimate before applying promotional credits and excludes taxes and additional data transfer charges. AWS billing information may be delayed.

## Key Findings

- AWS achieved approximately 28.21% lower mean response time.
- AWS achieved approximately 54.10% lower mean P95 latency.
- PythonAnywhere achieved slightly higher mean throughput under the tested workload.
- Both platforms successfully processed all 196 recorded requests.
- Both platforms had a reported cost of $0.00 at the time of evaluation.
- AWS provides greater infrastructure control and containerization flexibility.
- PythonAnywhere provides a simpler, free managed hosting environment.

## Interactive Dashboard

The project includes an interactive dashboard that presents recorded performance metrics, experimental comparisons, estimated operational costs, and links to the deployed APIs.

Dashboard URL:

https://tahamohamed777.github.io/multi-cloud-project/dashboard.html

## Experimental Limitations

- The application code and primary dependencies are shared, but the infrastructure environments are not identical.
- AWS uses Docker and Gunicorn, while PythonAnywhere uses managed WSGI hosting.
- The providers use different hardware allocations and hosting architectures.
- AWS was accessed through HTTP, while PythonAnywhere was accessed through HTTPS.
- The experiments were conducted under a small workload to accommodate free hosting limitations.
- The results do not represent the maximum capacity or long-term availability of either provider.
- A CSV-writing exception occurred during the shutdown of the first AWS Locust experiment. The final console statistics were retained, and subsequent experiments completed successfully without CSV export.
- AWS promotional credits and free hosting policies may change or expire.

## Conclusion

The project successfully demonstrates multi-cloud application deployment using a single shared codebase.

Under the experimental conditions, AWS EC2 provided lower average response times and lower tail latency, while PythonAnywhere provided a simpler zero-subscription-cost hosting solution.

The choice between the two cloud providers depends on application requirements, infrastructure control, performance expectations, scalability, and operational budget.

## Future Improvements

- Implement Infrastructure as Code using Terraform.
- Introduce automated CI/CD deployment pipelines.
- Standardize deployment environments across providers.
- Configure HTTPS on both platforms.
- Perform additional scalability and stress tests.
- Introduce automated monitoring and performance reporting.
- Evaluate long-term availability and cost efficiency.

## Repository

https://github.com/TahaMohamed777/multi-cloud-project
