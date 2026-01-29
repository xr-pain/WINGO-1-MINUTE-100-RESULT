import requests, json, os, time

def run():
    url = "https://api.bdg88zf.com/api/webapi/GetGameIssue"
    
    # Loop cholbe jate proti minute-e update hoy
    for _ in range(25):  # Ekbar start hole eta 25 bar (25 minute) cholbe
        try:
            # API theke data ana
            res = requests.post(url, json={"typeid":1,"pageno":1,"pagesize":10,"language":0}).json()
            new_list = res.get('data', {}).get('list', [])
            
            # Puraton data load kora
            data = []
            if os.path.exists("history.json"):
                with open("history.json", "r") as f: data = json.load(f)

            # Notun data jog kora (Duplicate check)
            ids = {str(x.get('issueNumber')) for x in data}
            changed = False
            for i in new_list:
                if str(i.get('issueNumber')) not in ids:
                    data.insert(0, i)
                    changed = True

            if changed:
                # Limit 100
                data = data[:100]
                with open("history.json", "w") as f: json.dump(data, f)

                # HTML update
                rows = "".join([f"<tr><td>{x.get('issueNumber')}</td><td>{x.get('number')}</td><td>{x.get('colour')}</td></tr>" for x in data])
                html = f"<html><head><meta charset='UTF-8'><style>table{{width:100%;border-collapse:collapse;}}td,th{{border:1px solid #ddd;padding:8px;text-align:center;}}th{{background:#007bff;color:white;}}</style></head><body><h2>Latest 100 Results</h2><table><tr><th>Issue</th><th>Number</th><th>Color</th></tr>{rows}</table></body></html>"
                with open("index.html", "w", encoding="utf-8") as f: f.write(html)
                print("Updated!")

        except Exception as e:
            print(f"Error: {e}")

        time.sleep(60) # ১ মিনিট অপেক্ষা করবে

run()
