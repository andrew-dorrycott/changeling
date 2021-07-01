# Changeling
A little application to calculate change from any given value

# Requirements
* Python 3.8+

# Coding Standards
* Black
```
{
    "black_line_length": 79,
}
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
pip install -r setup/requirements.txt
```
* For development environment
```
pip install -r setup/requirements.dev.txt
```
* Configure Flask
```
export FLASK_ENV=dev
export FLASK_APP=run.py
```
* Run Flask
```
python3 -m flask run
```

# Usage
* From any browser, go to http://127.0.0.1:5000/
* Enter an amount to convert to coin
* Select the currency you want to get coin in
* Submit your inquery and watch the money flow
* Optionally, fire up your favorite request sending app
* Perform a GET on http://127.0.0.1:5000/v1/currencies/ to get the available currencies
* Perform a POST on http://127.0.0.1:5000/v1/exchange/, payload `{"amount": <amount as a float>, "currency": <currency id>}`
