#!/bin/bash


podman pod create --name ebooks-app-pod -p 8080:8080 -p 5432:5432

podman run --detach \
  --pod ebooks-app-pod \
  --name postgresql1 \
  --env POSTGRES_PASSWORD=1qaz2wsx@ \
  --env POSTGRES_DB=restapiDB \
  postgres:15.2

  podman run --detach \
  --pod ebooks-app-pod \
  --name ebooks-server \
  quay.io/xtecuan/ebook-sample:v2-localhost

  podman pod logs -f ebooks-app-pod