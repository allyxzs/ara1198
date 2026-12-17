
DEMO=[
 {"name":"Emergency contact — Ana","kind":"contact","days":365,"done":True},
 {"name":"Local emergency number saved","kind":"contact","days":365,"done":True},
 {"name":"First-aid course (adult)","kind":"course","days":20,"done":True},
 {"name":"CPR refresher","kind":"course","days":-10,"done":False},
 {"name":"Home drill — evacuation","kind":"drill","days":15,"done":False},
 {"name":"Workplace drill","kind":"drill","days":90,"done":True}]
def classify(e):
    days=int(e.get("days",0));done=bool(e.get("done"))
    if days<0:return {"name":e["name"],"status":"critical","value":0}
    if not done and days<=30:return {"name":e["name"],"status":"attention","value":40}
    if done and days<=30:return {"name":e["name"],"status":"attention","value":60}
    return {"name":e["name"],"status":"ok","value":100}
def analyze(entries):
    items=[classify(e) for e in entries]
    score=round(sum(i["value"] for i in items)/len(items)) if items else 0
    return {"score":score,"total":len(items),
            "alerts":sum(1 for i in items if i["status"]!="ok"),"items":items}
