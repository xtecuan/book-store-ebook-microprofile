#!/bin/bash


docker run -d --name postgresql1 -e POSTGRES_PASSWORD=1qaz2wsx@  -e POSTGRES_DB=restapiDB  -p 5432:5432 -d postgres:15.2

