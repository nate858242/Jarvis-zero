import json, datetime, urllib.request, xml.etree.ElementTree as ET
from pathlib import Path
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
feeds={"Technology":"https://feeds.bbci.co.uk/news/technology/rss.xml","Science":"https://feeds.bbci.co.uk/news/science_and_environment/rss.xml"}
results=[]
for name,url in feeds.items():
    try:
        with urllib.request.urlopen(url,timeout=15) as response:
            root=ET.fromstring(response.read(2000000))
        items=[{"title":i.findtext("title"),"url":i.findtext("link")} for i in root.findall("./channel/item")[:5]]
        results.append({"agent":name,"status":"ok","items":items})
    except Exception as e:
        results.append({"agent":name,"status":"error","items":[]})
Path("agent-status.json").write_text(json.dumps({"updated":now,"results":results},indent=2))
