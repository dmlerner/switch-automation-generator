import json

with open("../.storage/core.device_registry") as f:
    j = json.load(f)
devices = j["data"]["devices"]
devices_by_id = {d["id"]: d for d in devices}
id_by_name = {d["name"].lower(): d["id"] for d in devices}
# models =
switches = list(filter(lambda d: d["model"] and "switch" in d["model"], devices))
switches.sort(key=lambda switch: int(switch.get("name").split()[-1]))
with open("switch-device-ids.csv", "w") as f:
    field_names = "id,name"
    f.write(field_names + "\n")
    for switch in switches:
        fields = (switch.get(field_name) for field_name in field_names.split(","))
        f.write(",".join(map(str, fields)) + "\n")
