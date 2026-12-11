# 💡 DualSense

[← Back](../README.md) · [Português](pt-br/dualsense.md)

> [!NOTE]
> Tried on a real controller: the heavier L2, the light following your health, and the damage sound and the
> chimes from the speaker. The rest has not been tried yet.

<img src="images/dualsense-en.jpg" alt="The DualSense page in the menu" width="720">

All of it is in *Settings > DualSense*, each with its own switch.

| | What it does | At first |
| --- | --- | :---: |
| 💡 **Light** | Shows Banjo's health, and flashes when you find something | On |
| 🎯 **Adaptive triggers** | L2 takes a push to crouch; eggs and flying are felt in both | On |
| 🔔 **Speaker** | Chimes from the controller for notes, Jiggies and other finds | On |
| 🧭 **Gyroscope** | In first person, the view follows the controller | On |
| 👣 **Haptics** | Steps, landings and hits | Off |

## 🌈 What the light means

| Color | When |
| --- | --- |
| 🟢 Green | Health is fine |
| 🟠 Orange | Health is getting low |
| 🔴 Red, pulsing | Almost out |
| 🔵 Blue | Underwater |
| 🟡 Gold | Wonderwing, or a Jiggy just found |
| 🟣 Purple | A Mumbo Token just found |

Each Jinjo flashes its own color.

## Good to know

- The chimes are made by the port, not taken from the game, which keeps its own sounds on the TV.
- With **Egg Aim** (*Enhancements > Tooie Backports*), the gyroscope aims the eggs too.
- **Haptics is experimental**, and takes the place of the game's own rumble while it is on.

## 🛟 If the game closes

The triggers, the speaker, the gyroscope and the haptics each leave a file in `/data/lighthouse/` while they
start for the first time. If the game closes then, that feature stays off from the next time on. To try it
again, delete the file:

| File | Feature |
| --- | --- |
| `.dualsense-triggers` | Adaptive triggers |
| `.dualsense-speaker` | Speaker |
| `.dualsense-motion` | Gyroscope |
| `.dualsense-haptics` | Haptics |
