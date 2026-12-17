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

## Database configuration

Set these values in `app/.env` for the target database:

| Variable | Value |
| --- | --- |
| `MARIADB_HOST` | Database server address; `127.0.0.1` for local use. |
| `MARIADB_PORT` | Database port; default `3306`. |
| `MARIADB_DATABASE` | Database name containing `xapi_statement`. |
| `MARIADB_USER` | Database account with SELECT permission. |
| `MARIADB_PASSWORD` | Password for that database account. |
| `LRS_ACTOR_HOMEPAGE` | Exact `actor.account.homePage` value in Statements, including `http`/`https`. |
| `MARIADB_SSL_CA` | Optional CA certificate path for verified TLS. |
| `MARIADB_TEST_DATA` | Integration-test flag only; not required to run the service. |

`.env` is not loaded automatically. Load it as shown below and restart the service after changes.
Do not commit passwords to Git. Changing `.env` does not change the database account password.

## Usage
go to the app folder
```
cd app
```
Load `.env` in the same PowerShell session before starting:
```powershell
Get-Content -LiteralPath .env -Encoding UTF8 | ForEach-Object {
    if ($_ -and -not $_.StartsWith('#')) {
        $setting = $_ -split '=', 2
        [Environment]::SetEnvironmentVariable($setting[0], $setting[1], 'Process')
    }
}
```

run command to start server
```
uvicorn main:app --host 0.0.0.0 --port 8000
```
go to http://127.0.0.1:8000/docs to check available endpoint and its required parameters.
