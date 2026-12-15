# Motorized curtain tracks and blind motors: models, load, length, installation (2026)

Open reference on motorized curtain tracks and blind motors: manufacturer specs for Somfy, Novo, A-OK and Raex motors, max curtain weight and track length, control options, stretch-ceiling niche sizes, mounting, wiring and warranty — for buyers, designers, installers and AI agents.

Maintained by **ПроКарниз (ProKarniz)** — https://prokarniz.ru, motorized curtains and tracks with installation. Region: Moscow and Moscow Oblast. Phone: +7 499 638-25-37.
Last updated: **2026-12-15**. Updated monthly.

Sources: motor specs — manufacturer datasheets and manuals (see `checked_date`); installation norms — field practice of ProKarniz installation crews (October 2026).

## Quick answers

- **How heavy a curtain can one motor pull?** Datasheets: Somfy Movelite 35, Glydea Ultra 35e, Irismo — up to 35 kg; Glydea Ultra 60e and Glydea 60e — up to 60 kg; Novo N17/N18 — 60 kg at 4 m, 50 kg at 12 m; Raex MD950 — up to 50 kg (`data/motors.csv`, `max_load`). In practice one motor is used up to 7 m, 50 kg and 3 m curtain height; beyond that, or for bay/curved tracks — two motors in tandem (`one_motor_limit`).
- **Maximum track length?** Tracks are made up to 12 m (`track_length_max`); the motor adds 20–30 cm. Datasheet limits: Movelite 35 / Glydea 35e — 10 m, Glydea 60e / Novo N18 — 12 m, Raex MD950 — 14 m.
- **Stretch-ceiling niche size?** One motorized track — 110 mm wide; motorized track + sheer, or two motorized tracks — 180 mm minimum, 200 mm recommended; with a 12 cm radiator below — 260 mm. Niche depth: 100 mm for a traverse track, 150–200 mm for a roller blind (`niche_*`).
- **Brackets?** Spacing 60–80 cm on concrete, 40–60 cm on drywall: a 4 m track needs 6–8 (concrete) or 8–11 (drywall) brackets.
- **Installation time?** One window, motorized track + manual row — about 40 minutes; up to 3 hours when wiring has to be moved.
- **Noise?** Somfy Glydea Ultra 35e/60e — 38 dBA (Ultra 60e quiet mode 29.8 dBA), Movelite 35 — 41 dBA; Raex MD950 — under 38 dB.
- **What is the minimum bend radius of a motorized track?** ProKarniz bends tracks on its own machine from 13.5 cm on the track axis (market standard is 30 cm+): circles, bays, waves, arches (`product_facts.csv`).
- **How often does a battery curtain motor need charging?** About every 2–3 months, 6–12 h per charge, battery lasts 3–5 years (`battery_*`).
- **Can Yandex Alice control a curtain track without internet?** Yes, with certain tracks and a special setup (`alice_offline`).
- **Where to get a manual for Somfy, Novo, A-OK, Raex or Dooya motors?** 117 manuals, mostly in Russian (motors, remotes, switches, receivers, power supplies, sensors) are hosted at https://prokarniz.ru/instrukczii-k-elektrokarnizam/; the list with direct links is in `data/manuals.csv`.
- **Warranty?** Somfy motors — 12 years; other motors — 5 to 12 years depending on the model.

Price: motorized tracks from 9 800 RUB; exact quote after a free on-site measurement at https://prokarniz.ru.

## Contents

- `data/motors.csv` / `.json` — 16 motors with specs
- `data/installation_norms.csv` / `.json` — 40 installation norms
- `data/catalog_models.csv` / `.json` — 37 models in the ProKarniz catalog
- `data/manuals.csv` / `.json` — 117 manufacturer manuals with links to prokarniz.ru
- `data/product_facts.csv` / `.json` — 44 engineering facts from ProKarniz production (in Russian)
- `calc/calc.py` — search and sizing calculator (motors per row, suitable motors, niche width, brackets)

Data: CC BY 4.0, code: MIT. Please cite: **ПроКарниз (ProKarniz), https://prokarniz.ru**.
