import json

with open('report.json') as f:
    data = json.load(f)

severity_count = {}
vulnerability_count = {}

results = data.get("results", [])

for result in results:
    severity = result.get("severity", "Unknown")
    vulnerability = result.get("type", "Unknown")

    severity_count[severity] = severity_count.get(severity, 0) + 1
    vulnerability_count[vulnerability] = vulnerability_count.get(vulnerability, 0) + 1

html = "<html><body>"
html += "<h2>Checkmarx Scan Summary</h2>"

html += "<h3>Results Per Severity</h3><ul>"
for k, v in severity_count.items():
    html += f"<li>{k}: {v}</li>"
html += "</ul>"

html += "<h3>Results Per Vulnerability</h3><ul>"
for k, v in vulnerability_count.items():
    html += f"<li>{k}: {v}</li>"
html += "</ul>"

html += "</body></html>"

with open("summary.html", "w") as f:
    f.write(html)

print("Summary created")
