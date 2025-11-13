#!/bin/bash
mvn clean
cp glassfish-resources.xml.localhost  src/main/webapp/WEB-INF/glassfish-resources.xml

mvn clean package


podman build -t quay.io/xtecuan/ebook-sample:v2-localhost .