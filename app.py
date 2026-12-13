from flask import Flask, jsonify, request, render_template_string
import json, os

app = Flask(__name__)
DATA_FILE = "data.json"

DEFAULT_MEMBERS = [
    {"id": 1, "name": "Monika P", "role": "Frontend Developer", "available": True},
    {"id": 2, "name": "Priya S", "role": "Backend Developer", "available": True},
    {"id": 3, "name": "Kavitha R", "role": "UI Designer", "available": False},
    {"id": 4, "name": "Anitha M", "role": "Project Manager", "available": True},
    {"id": 5, "name": "Divya K", "role": "Tester", "available": False},
    {"id": 6, "name": "Suresh V", "role": "DevOps Engineer", "available": True},
]

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE) as f:
            return json.load(f)
    return DEFAULT_MEMBERS

def save_data(members):
    with open(DATA_FILE, "w") as f:
        json.dump(members, f)

HTML = """
<!DOCTYPE html>
<html><head><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Team Availability Tracker</title>
<style>
body{font-family:Arial;background:#f0f2f5;margin:0;padding:20px}
.card{background:white;max-width:600px;margin:auto;padding:20px;border-radius:15px;box-shadow:0 2px 10px #ccc}
h1{text-align:center}
.count{background:#e8f5e9;padding:15px;border-radius:10px;text-align:center;font-size:20px;font-weight:bold}
.member{display:flex;justify-content:space-between;align-items:center;padding:12px;border-bottom:1px solid #eee}
.role{color:gray;font-size:13px}
.switch{position:relative;width:55px;height:28px;background:#ccc;border-radius:20px;cursor:pointer}
.switch.on{background:#4CAF50}
.knob{position:absolute;top:3px;left:3px;width:22px;height:22px;background:white;border-radius:50%;transition:0.2s}
.switch.on .knob{left:30px}
.badge{font-size:12px;padding:4px 8px;border-radius:10px}
.badge.on{background:#d4edda;color:green}
.badge.off{background:#f8d7da;color:red}
</style></head><body>
<div class="card"><h1>👥 Team Availability Tracker</h1>
<div class="count" id="count">Loading...</div><div id="list"></div></div>
<script>
async function load(){
  let res = await fetch('/api/members');
  let members = await res.json();
  let avail = members.filter(m=>m.available).length;
  document.getElementById('count').innerText = avail + ' / ' + members.length + ' Available ✅';
  let html='';
  members.forEach(m=>{
    html += `<div class="member"><div><b>${m.name}</b><br><span class="role">${m.role}</span><br><span class="badge ${m.available?'on':'off'}">${m.available?'Available':'Unavailable'}</span></div>
    <div class="switch ${m.available?'on':''}" onclick="toggle(${m.id},${!m.available})"><div class="knob"></div></div></div>`;
  });
  document.getElementById('list').innerHTML=html;
}
async function toggle(id, val){
  await fetch('/api/members/'+id, {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify({available:val})});
  load();
}
load();
</script></body></html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

@app.route("/api/members")
def get_members():
    return jsonify(load_data())

@app.route("/api/members/<int>(member_id)", methods=["POST"])
def update_member(member_id):
    members = load_data()
    data = request.get_json()
    for m in members:
        if m["id"] == member_id:
            m["available"] = data.get("available", m["available"])
    save_data(members)
    return jsonify({"success": True})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
