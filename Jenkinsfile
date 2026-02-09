pipeline {
  agent any

  environment {
    APP_NAME = "web-app"
    IMAGE_TAG = "${BUILD_NUMBER}"
    DEPLOY_USER = "ec2-user"
    DEPLOY_HOST = "65.2.126.63"
  }

  stages {
    stage('Checkout') {
      steps {
        git url: 'https://github.com/heroku/node-js-sample.git', branch: 'main'
      }
    }

    stage('Build Docker Image') {
      steps {
        sh "docker build -t $APP_NAME:$IMAGE_TAG ."
      }
    }

    stage('Deploy to EC2') {
      steps {
        sshagent(['ec2-ssh-key']) {
            sh """
                # Copy deploy script
                scp deploy.sh ec2-user@65.2.126.63:/home/ec2-user/

                # Transfer Docker image from Jenkins to EC2
                docker save ${APP_NAME}:${IMAGE_TAG} | \
                ssh ec2-user@65.2.126.63 docker load

                # Run deployment script on EC2
                ssh ec2-user@65.2.126.63 "
                chmod +x deploy.sh &&
                ./deploy.sh ${APP_NAME} ${IMAGE_TAG} 8002 /opt/data
                "
            """
        }
      }
    }
  }
}
