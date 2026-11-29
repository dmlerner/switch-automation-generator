from dataclasses import dataclass, field
import uuid
import random
import itertools
import pyclip
import yaml

"""
lights.yaml is an AutomationSuite
1 AutomationSuite has
    many AutomationGroups (~light switch)
1 Automation
    1 header (done)
    many Actions (done)
    many Triggers
Trigger
1 action has (done)
    one data
    one service

"""

indent = " " * 2

# TODO: confirm v1 switch works the same
press_types = "initial_press repeat short_release long_release"
press_subtypes = (1, 2, 3, 4)  # button number, top to bottom


class YamlDict:
    def to_dict(self):
        return {}

    def to_yaml(self):
        return yaml.dump(self.to_dict())

    def __str__(self):
        return str(self.to_dict())


@dataclass
class Action(YamlDict):
    brightness: float = None
    brightness_change: float = None
    color_temp: float = None
    color_temp_change: float = None
    light_names: list = field(default_factory=list)
    remote: str = None

    def get_data(self):
        return {
            "data": {
                "light_names": self.light_names,
                "brightness": self.brightness,
                "brightness_change": self.brightness_change,
                "color_temp": self.color_temp,
                "color_temp_change": self.color_temp_change,
                "remote": self.remote
            }
        }

    def get_service(self):
        return {"service": f"pyscript.batched_set_lights"}

    def to_dict(self):
        return {
            **self.get_service(),
            **self.get_data(),
        }


@dataclass
class HueTrigger(YamlDict):
    def __init__(self, button, press_type, device_id, domain="hue", platform="device"):
        assert button in press_subtypes
        assert press_type in press_types

        self.button = button
        self.press_type = press_type
        # TODO: mapping from entity_id or friendly name
        self.device_id = device_id
        self.domain = domain
        self.platform = platform

    def to_dict(self):
        return {
            "device_id": self.device_id,
            "domain": self.domain,
            "platform": self.platform,
            "type": self.press_type,
            "subtype": self.button,
            "unique_id": str(uuid.uuid4()),  # TODO: appears to be same within button #?
        }


@dataclass
class Header(YamlDict):
    alias: str = ""
    description: str = ""
    mode: str = "single"

    def to_dict(self):
        return {
            "id": str(uuid.uuid4()),
            "alias": self.alias,
            "description": self.description,
            "mode": self.mode,
        }


class HueSwitchHeader(Header):
    pass
    # def __init__(self, alias, description):
    #     super().__init__(alias, description)
    #     self.domain = "hue"
    #     self.platform = "device"

    # def to_dict(self):
    #     return {**super().to_dict(), "domain": self.domain, "platform": self.platform}


@dataclass
class Automation(YamlDict):
    actions: list = field(default_factory=list)
    triggers: list = field(default_factory=list)
    header: Header = None
    # TODO: condition

    def to_dict(self):
        return {
            **self.header.to_dict(),
            "trigger": list(map(HueTrigger.to_dict, self.triggers)),
            "action": list(map(Action.to_dict, self.actions)),
        }


@dataclass
class AutomationSuite:
    # TODO: could this also extend YamlDict? YamlCollection?
    automations: list = field(default_factory=list)

    def to_list(self):
        return list(map(Automation.to_dict, self.automations))

    def to_yaml(self):
        return yaml.dump(self.to_list())


# TODO: sort by something
