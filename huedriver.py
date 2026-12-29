from dataclasses import dataclass, field
import csv
import uuid
import random
import itertools
import pyclip
import oyaml as yaml
import hue

# TODO: main
out = ""

room_sets = (
    # 1
    {"piano"},
    {"office", "theatre"},
    {"bedroom"},  # bed
    {"kitchen"},
    # 5
    {"living"},
    {"gym"},
    {"office bathroom"},
    {"office closet"},
    {"bedroom"},
    # 10
    {"living"},
    {"office", "theatre"},  # desk
    {"office", "theatre"},  # chair
    {"hallway", "living"},  # couch side
    {"bedroom bathroom"},
    # 15
    {"bedroom closet"},
    {"hallway"},  # office side
    {"laundry"},
    {"hallway bathroom"},
    {"kitchen"},  # TODO: tea area
)

all_room_shortcut = {"front", "back"}

# remotes = rooms[:]  # TODO: not in use. list of tuples instead? mixed type for default
# remotes[10] = "desk"
# remotes[11] = "chair"
all_rooms = {room for room_set in room_sets for room in room_set}


def build_automation(button, press_type, device_id, light_names):
    name = ", ".join(rooms) + " light switch " + str(button) + " " + press_type
    header = hue.HueSwitchHeader(name, name)
    triggers = [hue.HueTrigger(button, press_type, device_id)]
    actions = [hue.Action(button, press_type, device_id)]
    return hue.Automation(actions, triggers, header)


def get_switches():
    with open("switch-device-ids.csv") as f:
        switches = list(csv.DictReader(f))
    return switches


switch_device_ids = [switch["id"] for switch in get_switches()]

a = automations = []
for i, (device_id, rooms) in enumerate(zip(switch_device_ids, room_sets)):
    # TODO: update entity name in HASS somehow to not need this nonsense
    rooms = {
        r if r.lower() != "office bathroom" else "office bathroom sconces"
        for r in rooms
    }
    # i is useful for device ids, maybe.
    i += 1
    i_str = ("0" * 3 + str(i))[-2:]

    automations.extend(
        [
            build_automation(
                1,
                "short_release",
                device_id,
                rooms,
            ),
            build_automation(
                1,
                "long_release",
                device_id,
                rooms,
            ),
            build_automation(4, "short_release", device_id, rooms),
            build_automation(
                # TODO: pass ["all"] instead of all_rooms, to let pyscripter handle it
                4,
                "long_release",
                device_id,
                all_room_shortcut,
            ),
            build_automation(
                2,
                "short_release",
                device_id,
                rooms,
            ),
            build_automation(
                2,
                "long_release",
                device_id,
                rooms,
            ),
            build_automation(
                3,
                "short_release",
                device_id,
                rooms,
            ),
            build_automation(
                3,
                "long_release",
                device_id,
                rooms,
            ),
        ]
    )

y = automation_suite = hue.AutomationSuite(automations)
out = automation_suite.to_yaml()
pyclip.copy(out)
print(out)

with open("hue.out", "w") as f:
    f.write(out)
f = a[0]
