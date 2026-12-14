pipeline {
    agent any
    stages {
        stage('Checkout') {
            steps { checkout scm }
        }
        stage('Install dependencies and test') {
            steps {
                sh '''
                    python3 -m venv .venv
                    . .venv/bin/activate
                    pip install -r requirements.txt -r requirements-dev.txt
                    python3 -m pytest -q
                '''
            }
        }
        stage('Build Docker image') {
            steps { sh 'docker build -t employee-app:latest .' }
        }
        stage('Run container') {
            steps {
                sh '''
                    docker rm -f employee-app || true
                    docker run -d --name employee-app -p 5000:5000 employee-app:latest
                '''
            }
        }
    }
}
