# Changeling
A little application to calculate change from any given value

# Requirements
* Python 3.8+
* postgresql

# Coding Standards
* Black
```
# Sublime
{
    "black_line_length": 79,
}
```
```
# Commandline
black *.py --line-length 79
```
* Flake8

# Install & Setup
* It is assumed you have Python3 & pip3 already installed and configured

## Basic Setup
* Setup Virtual Environment
```
sudo apt install python3-venv
python3 -m venv .
source bin/activate
pip install -r requirements.txt
```
* Setup DB
```
sudo su - postgres
psql
CREATE DATABASE <dbname>;
CREATE USER <username>;
\password <username>

CREATE ROLE readwrite LOGIN;
GRANT CONNECT ON DATABASE <dbname> TO readwrite;
GRANT USAGE ON SCHEMA public TO readwrite;
GRANT SELECT, INSERT, UPDATE, DELETE ON ALL TABLES IN SCHEMA public TO readwrite;
GRANT readwrite TO <username>;
```
* Configure Flask & Run (Sets up tables)
```
export FLASK_ENV=development
export FLASK_APP=app/app.py
python3 -m flask run -p 8080
```
or
```
cd app
python3 run.py
```
* Insert data
```
psql -U <username> -d <dbname> -W -f base.sql
```
# Development & Testing
* Pip install
```
pip install -r requirements.dev.txt
```
* Run the tests
```
cd app
python3 -m pytest tests/*
# For coverage report
python3 -m pytest tests/* --cov .
```

# Usage
* From any browser, go to http://127.0.0.1:8080/
* Enter an amount to convert to coin
* Select the currency you want to get coin in
* Submit your inquery and watch the money flow
* Optionally, fire up your favorite request sending app
* Perform a GET on http://127.0.0.1:8080/v1/currency/ to get the available currencies
* Perform a POST on http://127.0.0.1:8080/v1/exchange/, payload `{"amount": <amount as a float>, "currency": <currency id>}`
