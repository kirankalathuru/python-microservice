#!/bin/bash
set -e

#################################
# Parameters
#################################
APP_NAME=$1
IMAGE_TAG=$2
APP_PORT=${3:-8002}
VOLUME_PATH=${4:-/opt/appdata}

if [ -z "$APP_NAME" ] || [ -z "$IMAGE_TAG" ]; then
  echo "Usage: deploy.sh <app_name> <image_tag> [port] [volume_path]"
  exit 1
fi

echo "Deploying $APP_NAME:$IMAGE_TAG"

#################################
# Stop old container
#################################
docker stop $APP_NAME || true
docker rm $APP_NAME || true

#################################
# Run new container
#################################
docker run -d \
  --name $APP_NAME \
  -p $APP_PORT:8002 \
  -v $VOLUME_PATH:/app/data \
  --restart always \
  $APP_NAME:$IMAGE_TAG

echo "Deployment successful!"
