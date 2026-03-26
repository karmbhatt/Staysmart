pipeline {
    agent any

    stages {

        stage('Load Postgres Image') {
            steps {
                sh '''
                docker load -i postgres.tar || true
                '''
            }
        }

        stage('Deploy with Docker Compose') {
            steps {
                sh '''
                docker rm -f postgres-db || true
                docker rm -f fastapi-app || true

                docker-compose down || true
                docker-compose up -d --build
                '''
            }
        }
    }
}