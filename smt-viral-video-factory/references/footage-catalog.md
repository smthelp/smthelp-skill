# Footage catalog schema

`[{"file":"m001.mp4","orig":"<Drive name>","drive_id":"…","duration":20.0,"w":720,"h":1280,"desc":"4-head inserter, gripper places relay, close-up",
   "tags":["insertion-head","relay","4-head"],"issues":"htwy logo on window 0-3s; face at 12s","quality":3,
   "windows":[{"start":4.0,"end":9.5,"crop":[0,0.1,1,0.85],"note":"clean after crop"}]}]`

- Window ≥ 1.5 s; crop = fractions of the *detected picture* (engine runs cropdetect first, so letterbox bars are removed automatically).
- quality 1–3; engine uses ≥ min_quality (default 2).
- Tags are free vocabulary but must match what specs.py asks for. Machine set used so far: overview, insertion-head, gripper, nozzle, bowl-feeder, tape-feeder, tube-feeder, tray-feeder, reel-terminal, bulk, conveyor, clinch, ccd-vision, touch-screen, pcb-closeup, finished-board, terminal-faston, pin, eyelet, tact-switch, relay, buzzer, connector, capacitor, safety-cap, radial-taped, axial, loader-unloader, line, multi-head, 2-head, 4-head. Nozzle set: nozzle-closeup, vacuum-nozzle, gripper, connector, assortment, machining, laser-marking, measurement, vacuum-test, function-test, inventory, packaging, brand-juki/fuji/yamaha/panasonic/samsung.
- After planning, ALWAYS run `catalog_sheets.py --check-plan` and look at every clip actually used — the catalog pass misses logos (m111 htwy, m103–m105 blue badge were caught only here).
