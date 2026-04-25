pipeline {
    agent any

    stages {
        stage('Build') {
            steps {
                echo 'Checking Python version...'
                sh 'python3 --version'
                sh 'echo "build complete" > build-output.txt'
            }
        }

        stage('Test') {
            steps {
                echo 'Running tests...'
                sh 'python3 monitor.py'
            }
        }

        stage('Deploy') {
            steps {
                echo 'Simulating deployment...'
                sh 'echo "App deployed successfully"'
            }
        }
    }

    post {
        success {
            archiveArtifacts artifacts: 'build-output.txt', fingerprint: true
        }
    }
}
