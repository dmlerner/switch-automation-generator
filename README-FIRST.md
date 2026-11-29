# switch-automation-generator

A 2022 script that generates Home Assistant `automations.yaml` entries for Philips Hue
dimmer switches: `device-registry-parser.py` pulls switch device ids out of Home Assistant's
device registry into `switch-device-ids.csv`, and `hue.py` / `huedriver.py` turn that and
`lights.yaml` into per-switch automations (on/off, dim, daylight color temperature).
The CSV and YAML are one home's example data; replace them with your own.
