import requests
from pathlib import Path
import flask
from flask import request, jsonify
import re
import json

DATA_URL = 'https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBM-DA0321EN-SkillsNetwork/labs/module%201/Accessing%20Data%20Using%20APIs/jobs.json'
DATA_FILE = Path(__file__).resolve().parent / 'jobs.json'
if not DATA_FILE.exists():
    response = requests.get(DATA_URL)
    response.raise_for_status()
    DATA_FILE.write_bytes(response.content)


def get_data(key, value, current):
    results = list()
    pattern_dict = {
        'C': '(C)',
        'C++': r'(C\+\+)',
        'Java': '(Java)',
        'C#': r'(C\#)',
        'Python': '(Python)',
        'Scala': '(Scala)',
        'Oracle': '(Oracle)',
        'SQL Server': '(SQL Server)',
        'MySQL Server': '(MySQL Server)',
        'PostgreSQL': '(PostgreSQL)',
        'MongoDB': '(MongoDB)',
        'JavaScript': '(JavaScript)',
        'Los Angeles': '(Los Angeles)',
        'New York': '(New York)',
        'San Francisco': '(San Francisco)',
        'Washington DC': '(Washington DC)',
        'Seattle': '(Seattle)',
        'Austin': '(Austin)',
        'Detroit': '(Detroit)',

    }
    for rec in current:

        if re.search(pattern_dict[value], str(rec.get(key, ''))) is not None:
            results.append(rec)
    return results


app = flask.Flask(__name__)

data = None
with open(DATA_FILE, encoding='utf-8') as f:
    data = json.load(f)


@app.route('/', methods=['GET'])
def home():
    return '''<h1>Welcome to flask JOB search API</p>'''


@app.route('/data/all', methods=['GET'])
def api_all():
    return jsonify(data)


@app.route('/data', methods=['GET'])
def api_id():
    # Check if keys such as Job Title,KeySkills, Role Category and others  are provided as part of the URL.
    #  Assign the keys to the corresponding variables..
    # If no key is provided, display an error in the browser.
    res = None
    for key, value in request.args.items():

        if key not in [
            'Job Title',
            'Job Experience Required',
            'Key Skills',
            'Role Category',
            'Location',
            'Functional Area',
            'Industry',
            'Role',
            'id'
        ]:
            return jsonify({'error': 'Invalid search field'}), 400

        if value not in [
            'C', 'C++', 'Java', 'C#', 'Python', 'Scala',
            'Oracle', 'SQL Server', 'MySQL Server',
            'PostgreSQL', 'MongoDB', 'JavaScript',
            'Los Angeles', 'New York', 'San Francisco',
            'Washington DC', 'Seattle', 'Austin', 'Detroit'
        ]:
            return jsonify({'error': 'Invalid search value'}), 400

        if res is None:
            res = get_data(key, value, data)
        else:
            res = get_data(key, value, res)

    return jsonify(res)


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=False)
