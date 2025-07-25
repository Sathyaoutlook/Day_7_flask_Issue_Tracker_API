from flask import Flask, request, jsonify

app = Flask(__name__)

issues = []
issue_id_counter = 1
VALID_STATUSES = ["open", "closed"]

@app.route('/issues', methods=['GET'])
def get_issues():
    return jsonify(issues)

@app.route('/issues', methods=['POST'])
def report_issue():
    global issue_id_counter
    data = request.get_json()
    
    if not all(k in data for k in ['title', 'description']):
        return jsonify({"error": "Missing required fields: title, description"}), 400
    
    new_issue = {
        "id": issue_id_counter,
        "title": data['title'],
        "description": data['description'],
        "status": "open"
    }
    issues.append(new_issue)
    issue_id_counter += 1
    return jsonify(new_issue), 201

@app.route('/issues/<int:issue_id>', methods=['GET'])
def get_issue(issue_id):
    issue = next((i for i in issues if i['id'] == issue_id), None)
    if issue:
        return jsonify(issue)
    return jsonify({"error": "Issue not found"}), 404

@app.route('/issues/<int:issue_id>', methods=['PUT'])
def update_issue_status(issue_id):
    issue = next((i for i in issues if i['id'] == issue_id), None)
    if not issue:
        return jsonify({"error": "Issue not found"}), 404
    
    data = request.get_json()
    if not data or 'status' not in data:
        return jsonify({"error": "Missing 'status' field for update"}), 400
    
    new_status = data['status'].lower()
    if new_status not in VALID_STATUSES:
        return jsonify({"error": f"Invalid status. Must be one of: {', '.join(VALID_STATUSES)}"}), 400
    
    if issue['status'] == "open" and new_status == "closed":
        issue['status'] = new_status
        return jsonify(issue)
    elif issue['status'] == new_status:
        return jsonify({"message": f"Issue is already {new_status}"}), 200
    else:
        return jsonify({"error": "Status can only change from 'open' to 'closed'"}), 400

if __name__ == '__main__':
    app.run(debug=True)