pipeline {
    agent any

    stages {
        stage('Tests') {
            agent {
                docker {
                    image 'python:3.12-slim'
                }
            }
            steps {
                sh 'python -m venv .venv'
                sh '.venv/bin/pip install -r requirements-dev.txt'
                sh '.venv/bin/pytest -v --junitxml=results.xml'
            }
            post {
                always {
                    junit 'results.xml'
                }
            }
        }

        stage('Image Docker') {
            steps {
                sh 'docker build -t tp2-api:${BUILD_NUMBER} .'
            }
        }

        stage('Déploiement') {
            steps {
                sh 'TAG=$BUILD_NUMBER PORT=8002 docker compose -p tp2 up -d --no-build --wait'
                sh '''docker compose -p tp2 exec -T web python -c "import urllib.request as u; u.urlopen('http://localhost:8000/health')"'''
                sh 'docker compose -p tp2 ps'
            }
        }
    }

    post {
        success {
            echo 'Pipeline réussi'
        }
        failure {
            echo 'Pipeline en échec'
        }
    }
}
