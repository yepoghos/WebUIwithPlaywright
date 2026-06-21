// Declarative pipeline for the WebUIwithPlaywright suite.
// Runs daily, executes all UITestingPlayground tests, and publishes an Allure report.
//
// Prerequisites on the Jenkins controller (see README "CI / Jenkins" section):
//   - Plugins: Pipeline, Allure, Timestamper
//   - Global Tool Configuration: JDK 17 and an Allure Commandline install
//   - Agent with Python 3.12+ available as `python3`
pipeline {
    agent any

    triggers {
        // Daily at ~06:00; H spreads load across the hour to avoid thundering herd.
        cron('H 6 * * *')
    }

    parameters {
        choice(name: 'BROWSER', choices: ['chromium', 'firefox', 'webkit'],
               description: 'Browser engine to run the suite against')
    }

    options {
        timestamps()
        timeout(time: 30, unit: 'MINUTES')
        buildDiscarder(logRotator(numToKeepStr: '30'))
    }

    environment {
        PYTHONUNBUFFERED = '1'
        BROWSER = "${params.BROWSER}"
        ALLURE_RESULTS = 'allure-results'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Setup') {
            steps {
                sh '''
                    python3 -m venv .venv
                    . .venv/bin/activate
                    python -m pip install --upgrade pip
                    pip install -r requirements.txt
                    python -m playwright install --with-deps "$BROWSER"
                '''
            }
        }

        stage('Test') {
            steps {
                sh '''
                    . .venv/bin/activate
                    python -m pytest -n auto --dist loadscope \
                        --browser "$BROWSER" \
                        --reruns 1 --reruns-delay 2 \
                        --alluredir="$ALLURE_RESULTS"
                '''
            }
        }
    }

    post {
        always {
            // Publish the Allure report even when tests fail.
            allure includeProperties: false,
                   results: [[path: "${ALLURE_RESULTS}"]]
            archiveArtifacts artifacts: 'traces/**', allowEmptyArchive: true
        }
        failure {
            echo 'Test run failed — see the Allure report and archived Playwright traces.'
        }
    }
}
