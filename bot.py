import requests
import json
import os

def update_results():
    API_URL = "https://api.bdg88zf.com/api/webapi/GetGameIssue"
    DATA_FILE = "history.json"
    HTML_FILE = "index.html"
    
    # API theke data ana
    payload = {"typeid": 1, "pageno": 1, "pagesize": 10, "language": 0}
    try:
        response = requests.post(API_URL, json=payload)
        new_data = response.json().get('data', {}).get('list', [])
    except:
        new_data = []

    # Puran data load kora
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            all_data = json.load(f)
    else:
        all_data = []

    # Notun data jog kora (Duplicate bad diye)
    existing_ids = {str(x.get('issueNumber')) for x in all_data}
    for item in new_data:
        if str(item.get('issueNumber')) not in existing_ids:
            all_data.insert(0, item)

    # Shudhu latest 100-ta rakha
    all_data = all_data[:100]

    # Database save kora
    with open(DATA_FILE, 'w') as f:
        json.dump(all_data, f)

    # HTML toiri kora
    rows = "".join([f"<tr><td>{x.get('issueNumber')}</td><td>{x.get('number')}</td><td>{x.get('colour')}</td></tr>" for x in all_data])
    html_content = f"<html><body><h2>Latest 100 Results</h2><table border='1'><tr><th>Issue</th><th>Number</th><th>Color</th></tr>{rows}</table></body></html>"
    
    with open(HTML_FILE, "w", encoding="utf-8") as f:
        f.write(html_content)

if __name__ == "__main__":
    update_results()
