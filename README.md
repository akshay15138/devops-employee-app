# Employee Management – DevOps Practice Project

A small Flask web app for practising Linux, Git, Docker, Jenkins and Azure Pipelines.

## Requirements
- Ubuntu / WSL2
- Python 3.10+
- Git
- Docker Desktop with WSL integration, or Docker Engine on Linux

## 1. Run locally
```bash
sudo apt update
sudo apt install -y python3 python3-venv python3-pip git
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt -r requirements-dev.txt
pytest -q
python app.py
```
Open http://localhost:5000 and http://localhost:5000/health.

## 2. Build and run with Docker
```bash
docker build -t employee-app:v1 .
docker run -d --name employee-app -p 5000:5000 employee-app:v1
docker ps
curl http://localhost:5000/health
docker logs employee-app
docker stop employee-app
docker rm employee-app
```

## 3. Push to GitHub
Create an empty GitHub repository, then run:
```bash
git init
git add .
git commit -m "Initial employee app"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/employee-devops-project.git
git push -u origin main
```
Replace the URL with your own repository URL.

## 4. Jenkins
Use a Linux Jenkins agent with Python 3, Git and Docker installed. Ensure the Jenkins agent account has permission to run Docker. Create a Pipeline job pointing to your GitHub repository and use the included `Jenkinsfile`.

The sample pipeline runs tests, builds the Docker image, and starts/replaces a container on the Jenkins agent. For shared or production environments, separate build and deployment stages and use managed credentials.

## 5. Azure Pipelines
In Azure DevOps, create a project and connect your GitHub repository. Create a pipeline using the existing `azure-pipelines.yml`. The sample pipeline runs tests and builds a Docker image on a Microsoft-hosted Ubuntu agent.

This starter pipeline does not publish the image or deploy it to an Azure VM/Container Registry yet.

## Practice challenges
1. Add a fourth employee.
2. Change the health response to include the app version.
3. Add a `/about` route.
4. Change the Docker host port from 5000 to 8080.
5. Push a code change and observe the pipeline run.
6. Add a pipeline step that checks the `/health` endpoint.
7. Later, publish the image to Azure Container Registry and deploy it to an Azure VM.
