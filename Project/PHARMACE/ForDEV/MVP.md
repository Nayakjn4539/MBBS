# Minimum Viable Product (MVP) Roadmap

To get Pharmace into the hands of your faculty and early beta testers quickly, we must strip away complex features (like the RAG AI pipeline and Leaderboards) and focus purely on the core reading and testing loops.

## Phase 1: Core Content Delivery (Weeks 1-2)
**Goal:** Build the offline reading experience and the database architecture.
- Set up Flutter project and Isar Database.
- Implement Firebase Auth (Email/Password, Google).
- Build the "Vault Downloader": App authenticates, downloads `base_notes.zip` from Cloud Storage, unzips, and populates Isar DB.
- **Markdown Engine:** Implement standard Markdown parsing, plus custom Regex for `[[wikilinks]]`, `>[!warning]` callouts, Mermaid, and LaTeX.

## Phase 2: The Quiz Engine (Weeks 3-4)
**Goal:** Integrate the 5,575 questions and basic scoring.
- Convert Anki `.apkg` data to a JSON/SQLite format that the Flutter app can ingest.
- Build the Quiz UI (Question, Options, Reasoning reveal).
- Implement local score tracking (store results in Isar).
- Basic Tag filtering (e.g., "Show me all questions for Autonomic Nervous System").

## Phase 3: The Tracker & Sync (Weeks 5-6)
**Goal:** Allow users to track progress and sync their custom data.
- Build the "Mark as Done" functionality for notes.
- Implement the basic Dashboard (Time spent studying, simple performance graph).
- Build the background Firestore sync engine for user-specific data (test scores, custom notes) using the "Dirty Flag" strategy.

## Phase 4: Polish & Beta Launch (Week 7)
**Goal:** Secure the app and prepare for the initial pitch.
- **Implement Secure Process Container:** Establish a hardware-level secure window/process (Android `FLAG_SECURE` + iOS `ScreenProtector`) to isolate the UI from recording and capture.
- **Implement App Security:** Integrate `freerasp` for real-time threat detection (root, emulator, debug).
- **Implement Native IAP:** Set up the In-App Purchase flow for subscription tiers.
- UI Polish (Ensure it looks premium, matching the "Academic Supplement" brand).

*Note: The Autoscheduler, AI RAG Tutor, and Leaderboards are strictly slated for Version 1.5 or 2.0. The BYOK (Bring Your Own Key) AI feature can be added in V1.1 as it doesn't require cloud RAG infrastructure.*
