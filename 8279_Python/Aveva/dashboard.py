"""
Written by: Jose-Claudio
Date: 02 Dec 2026

CST8279 | Final Assignment

Exploring Python to make a dashboard
"""

import os
from flask import Flask, jsonify, render_template, request
from pi_client import PIEmulatorClient

dashboard = Flask(__name__)
pi = PIEmulatorClient(base_url=os.environ.get("PI_API_URL", "http://127.0.0.1:5050/piwebapi"))

def collect_equipment_list():

    equipment_items = []
    for site in pi.get_root_elements("db_nugreen"):
        for area in pi.get_child_elements(site["WebId"]):
            for folder in pi.get_child_elements(area["WebId"]):
                for equip in pi.get_child_elements(folder["WebId"]):
                    equipment_items.append({
                        "webid": equip["WebId"],
                        "name": equip["Name"],
                        "template": equip.get("TemplateName", ""),
                        "site": site["Name"],
                        "area": area["Name"],
                        "path": equip.get("Path", ""),
                    })
    return equipment_items

@dashboard.route("/")
def home():
    return render_template("index.html")

@dashboard.route("/api/equipment")
def api_equipment():
    try:
        return jsonify({"items": collect_equipment_list()})
    except Exception as exc:
        return jsonify({"error": str(exc)}), 502

@dashboard.route("/api/equipment/<equip_webid>/telemetry")
def api_telemetry(equip_webid):
    start_time = request.args.get("startTime", "*-30m")
    end_time = request.args.get("endTime", "*")
    try:
        attrs = pi.get_attributes(equip_webid)
        payload = []
        for attr in attrs:
            attr_webid = attr["WebId"]
            current = pi.get_current_value(attr_webid)
            recorded = pi.get_recorded(attr_webid, start_time=start_time, end_time=end_time)
            uom = current.get("Units Abbreviation") or current.get("UnitsAbbreviation") or attr.get("UOM", "")
            payload.append({
                "webid": attr_webid,
                "name": attr["Name"],
                "uom": uom,
                "current": current,
                "recorded": recorded,
            })
        return jsonify({"attributes": payload})
    except Exception as exc:
        return jsonify({"error": str(exc)}), 502

if __name__ == "__main__":
    dash_port = int(os.environ.get("DASH_PORT", 5051))
    dashboard.run(host="127.0.0.1", port=dash_port, debug=True)