# Streamware / appchat - TODO
 
 ## Legend
 - [x] Done
 - [ ] Not done / planned
 
 ## Done (recent)
 - [x] Integrate `apply_app_workflow` into all command entry points (WS/REST/shell) (`backend/main.py`)
 - [x] Remove duplicated maps-specific context handling after workflow integration
 - [x] Improve sales view month/year filters (`ViewGenerator._generate_sales_view`)
 - [x] Attach `active_app` metadata to unrecognized intents (`backend/app_workflow_router.py`)
 - [x] Convert `TODO.md` into a structured list with statuses
 
 ## In progress
 - [ ] Refine unknown command handling inside active app context (maps/media first)
   - [ ] Store per-session `pending_options` (SessionManager `data_cache`)
   - [ ] Allow selecting an option by sending just a number (WS/REST/shell)
   - [ ] Keep active app context (do not reset to system) when intent is unrecognized
   - [ ] Update `ResponseGenerator` / `ViewGenerator` to show clarifying question + numbered suggestions
   - [ ] Manual test checklist for maps/media unknown command + numeric selection
 
 ## Documentation / repo hygiene
 - [ ] Add `CHANGELOG.md`
 - [ ] Update `README.md` (architecture + links to key modules + how to add apps)
 - [ ] Add `README.md` inside each `apps/*` folder (purpose + commands + examples)
 
 ## Planned improvements (near-term)
 - [ ] Voice “barge-in” / interruption: allow user to interrupt TTS and continue with context-relevant command
 - [ ] App-context suggestions while inside apps (contextual hinting)
 - [ ] Maps UX: support pan commands (`przesuń w lewo/prawo/góra/dół`), zoom percent, and navigation of POIs
 - [ ] Ensure each app exposes its important commands via Makefile targets (and/or `apps/<app>/workflow.py`)
 - [ ] Reduce hardcoded command mapping in `data/apps_config.json` by extracting from `apps/*/Makefile` via `services/text2makefile`
 - [ ] Refactor project structure: isolate app-specific code in `apps/<app>/...` vs system code in `backend/` + `services/`
 
 ## New apps / roadmap (bigger features)
 
 ### Media / device files
 - [ ] Extend media browsing: device folder vs user folder selection policy, quick navigation, better filtering
 - [ ] Media scan/index: scan all supported media (photos/videos) and build local index
 - [ ] Video summarization: extract a few frames (start/middle/end) and caption/summarize with LLaVA 7B (via Ollama)
 
 ### Movies / streaming platforms
 - [ ] Add “VOD / Movies” app:
   - [ ] Choose platforms (YouTube is easiest without auth; Netflix/Prime usually need auth/API)
   - [ ] Browse/search + preview metadata
   - [ ] Summarize available content (text + optional visual summaries if allowed)
 
 ### PDF browser
 - [ ] Add PDF browser app:
   - [ ] Search for PDFs on computer (restricted roots)
   - [ ] Preview PDFs in browser (viewer)
   - [ ] Search inside PDF text (optional OCR)
 
 ### Electronics assistant
 - [ ] Parts & schematics search app:
   - [ ] Search marketplaces / vendor APIs (DigiKey/Mouser/Octopart/TME/etc.) — requires choosing sources + API keys
   - [ ] Show package, pinout, images, datasheet links
 
 ### Email suite
 - [ ] Email config/diagnostics app
 - [ ] Email inbox app (browse recent mail + attachments, save to disk)
 - [ ] Email editor app (LLM assisted drafting + reuse text)
 
 ### Developer / Ops suite
 - [ ] Safe shell app (Makefile-defined allowed commands)
 - [ ] Voice-driven editor app (text/code editing)
 - [ ] Cross-app “share sheet” (share data/actions like Android)
 - [ ] App generator app (create new apps under `apps/<name>` with manifest/Makefile scaffold)
 - [ ] Docker/Podman/Kubernetes app (build/run images, logs, self-heal)
 - [ ] Remote servers management app
 - [ ] Plesk integration app
 - [ ] WordPress management app
 - [ ] json2html converter
 - [ ] openapi2html converter
 - [ ] Linux GUI control layer (OS API driven)
 
 ## Notes / repro logs
 - Unknown command example (should stay inside app and suggest options):
   - USER: `mapa Bojano`
   - USER: `przycisz`
   - BOT: currently says “Nie rozumiem…” and loses context