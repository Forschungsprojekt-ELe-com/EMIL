## Name
Entscheidungsmodul Ilias (Emil)

## Description
project files for Emil backend system

## Installation
Use Python 3.9 or later and install the dependencies:
```
pip install -r app/requirements.txt
```

EMIL reads MariaDB directly. Configure the database environment variables in app/.env before
starting the service. Because the value of Lernformat and Vorwissen is not provided in the test data, the default value will be applied.

## Usage
go to the app folder
```
cd app
```
run command to start server
```
uvicorn main:app --host 0.0.0.0 --port 80
```
go to http://127.0.0.1:80/docs to check available endpoints and their required parameters.
