# Student Store – Continuous Delivery Engineering

## 1. Project Overview

The goal of this project was to practise the continuous delivery process using a Student Store application.

I created a GitHub repository and worked with Git, GitHub Actions, Docker and Kubernetes. I learned how to test an application, build Docker images, automate deployment validation, identify failures and recover an application using Kubernetes rollback.

### Architecture

- **GitHub:** Used for source code management, branches and pull requests.
- **GitHub Actions:** Used to automate testing, Docker builds and deployment validation.
- **Docker:** Used to package the application into container images.
- **Kind:** Used to create a temporary Kubernetes cluster inside the GitHub Actions workflow.
- **Minikube:** Used for local Kubernetes deployment and release testing.
- **kubectl:** Used to manage Kubernetes deployments, Pods and services.

## 2. How to Run the Project Locally

### Prerequisites

Install the following tools:

- Python 3
- Git
- Docker
- kubectl
- Minikube

Run the following commands from the project folder.

### Step 1: Run application tests

```bash
python -m unittest -v
```

The tests verify the health endpoint, store endpoint and response for an unknown endpoint.

### Step 2: Build the initial Docker image

```bash
docker build -t student-store:1.0.0 .
```

### Step 3: Run the Docker container

```bash
docker run -d --name c10-smoke -p 127.0.0.1:8080:8080 student-store:1.0.0
```

Check the container:

```bash
docker ps
docker logs c10-smoke
```

Open these URLs to verify the application:

- http://localhost:8080/health
- http://localhost:8080/

Remove the temporary container:

```bash
docker rm -f c10-smoke
```

### Step 4: Start Minikube and deploy version 1.0.0

```bash
minikube start -p student-c10 --driver=docker

kubectl --context=student-c10 create namespace student-c10

minikube image load student-store:1.0.0 -p student-c10

kubectl --context=student-c10 apply -n student-c10 -f k8s/deployment.yaml
```

Check the deployment:

```bash
kubectl --context=student-c10 rollout status -n student-c10 deployment/student-store

kubectl --context=student-c10 get pods,svc -n student-c10
```

### Step 5: Verify the application

Run port forwarding:

```bash
kubectl --context=student-c10 port-forward -n student-c10 svc/student-store 8091:80
```

Open:

http://localhost:8091/health

The initial deployment should report version `1.0.0`.

### Step 6: Build and deploy version 2.0.0

```bash
docker build -t student-store:2.0.0 .

minikube image load student-store:2.0.0 -p student-c10

kubectl --context=student-c10 set image -n student-c10 deployment/student-store store=student-store:2.0.0

kubectl --context=student-c10 rollout status -n student-c10 deployment/student-store --timeout=120s
```

Check the rollout and application health again. The expected version is `2.0.0`.

### Step 7: Clean up

Stop port forwarding using Ctrl+C.

When the assignment is complete, remove the dedicated Minikube cluster:

```bash
minikube delete -p student-c10
```

## 3. Release Record

This project included two application releases.

- **Version 1.0.0:** Initial Student Store application. Built and tested using Docker and Kubernetes.
- **Version 2.0.0:** Updated application with a `release_note` field containing `catalog update`. Added a unit test to verify the new field.

### GitHub Links

- Repository: https://github.com/reshVaase/sre-cicd-engineering
- Task 4 pull request: https://github.com/reshVaase/sre-cicd-engineering/pull/1
- Task 5 configuration pull request: https://github.com/reshVaase/sre-cicd-engineering/pull/2
- Additional corrective pull request, if applicable: https://github.com/reshVaase/sre-cicd-engineering/pull/3
- Successful GitHub Actions run: https://github.com/reshVaase/sre-cicd-engineering/actions/runs/50915431780
- Failed GitHub Actions run: https://github.com/reshVaase/sre-cicd-engineering/actions/runs/50228152406

### Commit History

- Initial application commit: https://github.com/reshVaase/sre-cicd-engineering/commit/348c9d5889220ed9401582dff6f70f303d5ba05b
- Version 2.0.0 application commit: https://github.com/reshVaase/sre-cicd-engineering/pull/1/changes/567a67edf0b540a3bdc6ac50d4a275670de414d3
- Final Kubernetes configuration commit: https://github.com/reshVaase/sre-cicd-engineering/pull/2/changes/155a5c3f0628da875ef3f37b10ffc5daa6e41eac

## 4. CI Failure and Recovery

During Task 4, I created a separate branch and intentionally changed the expected health status in the test file from `ok` to `broken`.

When I ran the unit tests, the test failed because the actual application response did not match the expected value.

I pushed the change and opened a pull request. GitHub Actions detected the failed test, and the later workflow steps did not run successfully.

To fix the problem, I restored the expected health status to `ok`. I also updated the application version to `2.0.0`, added the `release_note` field to the store response and added a corresponding assertion in `test_store`.

After making the corrections, I ran the tests again. All three tests passed. I reviewed the pull request checks and merged the changes after successful validation.

## 5. Kubernetes Failure and Recovery

During Task 5, I deployed the initial version `1.0.0` using Minikube.

I then built and deployed version `2.0.0` and verified that the new Pods were ready and the health endpoint returned the updated version.

To simulate a failed release, I changed the deployment image to an invalid image named `student-store:invalid`.

The new Pod could not start because Kubernetes could not find the required image. I checked the Pod status and Kubernetes events to identify the image-related problem.

I recovered the application using the Kubernetes rollback command:

```bash
kubectl --context=student-c10 rollout undo -n student-c10 deployment/student-store
```

After rollback, I checked the deployment status and Pods to confirm that version `2.0.0` was restored.

I also verified the application through the HTTP health endpoint.

This demonstrated that rollback must be followed by validation of the deployment, Pods and application health.

Finally, I updated `k8s/deployment.yaml` and `.github/workflows/ci.yml` to use version `2.0.0` and submitted the configuration changes through a pull request.

## 6. Improvements for a Real Company Environment

If I were implementing this process in a company, I would make the following improvements:

- **Approval control:** Add manual approval before deploying changes to production.
- **Image registry:** Store Docker images in a secure container registry.
- **Secret management:** Use secure secret-management tools for passwords, tokens and other sensitive information.
- **Monitoring:** Configure monitoring, logging and alerts to identify application failures and performance problems.

## 7. What I Learned

Through this assignment, I gained practical experience with GitHub Actions, Docker and Kubernetes.

I learned how automated testing helps identify problems before deployment. I also practised investigating failed CI pipelines, troubleshooting Kubernetes image problems and recovering an application using rollback.

This assignment helped me understand the importance of automated testing, version control, deployment validation and reliable application releases.