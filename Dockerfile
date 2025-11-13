FROM payara/micro:5.193
COPY target/restapi.war $DEPLOY_DIR