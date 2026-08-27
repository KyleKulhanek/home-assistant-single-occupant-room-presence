# Single-Occupant Room Presence for Home Assistant

A lightweight Home Assistant blueprint that infers one person's last-known room from ordinary occupancy/motion sensors—without cameras, BLE tracking, or a probabilistic service.

## How it works

When a room becomes occupied, it becomes the current room and the old current room is remembered. When the current room clears, the automation returns to the previous room if that sensor is still active; otherwise it selects another active room. A timestamp helper records the most recent positive detection.

This is deliberately a **single-occupant heuristic**. Multiple occupants can make “last known room” ambiguous.

## Setup

Create:

- `input_select` for current room
- `input_select` for previous room
- `input_datetime` with date and time enabled

Put the same room choices in both selects. For every selected occupancy sensor, set its Home Assistant friendly name to exactly the corresponding option (for example, `Kitchen`). Including an `Unknown` option is recommended.

[![Open your Home Assistant instance and show the blueprint import dialog](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2FKyleKulhanek%2Fhome-assistant-single-occupant-room-presence%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fkylekulhanek%2Fsingle_occupant_room_presence.yaml)

## Design limits

- Sensor clear times should overlap enough to preserve transitions between adjacent rooms.
- A sensor's friendly name is the room key. Renaming it requires updating both helpers.
- The fallback order follows the selected entity list after preferring the previous room.
- No-presence does not mean absence; this intentionally retains the last known room.

## License

MIT
