# Developer Roadmap: Pharmace App Implementation

This roadmap provides a step-by-step, chronological guide to building the Pharmace app. It is designed to be checked off as you progress, ensuring no features are missed while prioritizing the foundational architecture before adding complex layers.

---

## Phase 1: Data Preparation Pipeline (Python Scripts)
*Before writing Flutter code, the raw data must be converted into a format the app can easily ingest.*

- [ ] **Task 1.1: Note Conversion Script**
  - [ ] Write a Python script (using `pandoc` or `mammoth`) to convert the `.docx` files in `Notes Sources` to Obsidian-flavored Markdown `.md`.
  - [ ] Manually convert any crucial flowcharts into `Mermaid.js` syntax and embed them in the `.md` files. Ensure LaTeX formulas are correctly formatted.
- [ ] **Task 1.2: Quiz Extraction Script**
  - [ ] Write a Python script to extract the Anki `.apkg` file (which is a zipped SQLite database).
  - [ ] Parse the SQLite tables into a clean, structured JSON array or SQLite seed file containing: `Question`, `Options`, `Correct Answer`, `Reasoning/Explanation`, and `Tags` the same way as it is in the ANKI app.
- [ ] **Task 1.3: Drug Dictionary Extraction Script**
   - [ ] Write a Python script to extract the drug data from `.apkg` file (which is a zipped SQLite database).
- [ ] **Task 1.4: Vault Packaging & Encryption**
  - [ ] Zip all processed `.md` files and the Quiz JSON into a single `master_vault.zip`.
  - [ ] Write a script to encrypt all `.zip` file using AES-256. Keep the key secure (this key will later be obfuscated within the Flutter app).

---

## Phase 2: App Foundation & Local Architecture (Flutter)
*Setting up the core project, local database, and cloud connections.*

- [ ] **Task 2.1: Project Initialization**
  - [ ] Create the Flutter project.
  - [ ] Set up state management (e.g., Riverpod or Provider) and routing (e.g., GoRouter).
- [ ] **Task 2.2: Firebase Integration**
  - [ ] Connect the app to a Firebase project.
  - [ ] Implement Firebase Authentication: Email/Password and Google Sign-In.
  - [ ] Create a "Terms of Service & EULA" screen during sign-up that users must accept.
- [ ] **Task 2.3: Isar Database Setup**
  - [ ] Install and initialize `isar`.
  - [ ] Define Isar Schemas (Collections) for: `Note`, `QuizQuestion`, `SessionLog` (for analytics), and `UserProgress` (scheduled dates, dirty flags).
- [ ] **Task 2.4: The Vault Downloader**
  - [ ] Upload the encrypted `master_vault.zip` to Firebase Cloud Storage.
  - [ ] Write the Flutter logic to download the `.zip` upon first login (or when a user upgrades to Pro).
  - [ ] Implement in-memory AES-256 decryption.
  - [ ] Write the logic to unzip the payload and populate the Isar database collections.

---

## Phase 3: The Reading Experience (The Note Engine)
*Making the notes look beautiful and interactive.*

- [ ] **Task 3.1: Markdown Rendering**
  - [ ] Implement `flutter_markdown`, `flutter_mermaid` and `flutter_math_fork/latex`.
- [ ] **Task 3.2: Interactive Elements**
  - [ ] Integrate `flutter_mermaid` to render embedded flowchart code.
  - [ ] Integrate `flutter_math_fork` to render LaTeX formulas correctly.
- [ ] **Task 3.3: Wikilinks & Navigation**
  - [ ] WIKILINK the drug names to drug dictionary prepared from anki notes. 
  - [ ] Query Isar for the target note title and push a new reading screen to the navigation stack.
  - [ ] Implement a Drawer or Sidebar for subject/topic navigation.
- [ ] **Task 3.4: User Annotations (Copy-on-Write)**
  - [ ] Allow users to add custom comments or create custom notes.
  - [ ] Save these strictly to the local Isar database with an `isDirty = true` flag (do not modify the base vault notes).

---

## Phase 4: The Quiz & Spaced Repetition Engine
*Building the active recall system.*

- [ ] **Task 4.1: The Quiz UI**
  - [ ] Build the MCQ interface (Question text, selectable options).
  - [ ] Implement the "Submit" action that reveals the correct answer and the detailed reasoning/explanation section.
  - [ ] Add support for rendering Markdown/Mermaid/LaTeX within quiz questions/reasoning.
- [ ] **Task 4.2: The Autoscheduler Logic (Spaced Repetition)**
  - [ ] Implement the core algorithm at the end of a quiz:
    - `Score < 40%`: Reschedule in 3 days.
    - `Score 40-60%`: Reschedule in 7 days.
    - `Score 70-90%`: Reschedule in 14 days.
    - `Score > 90%`: Reschedule in 28 days.
  - [ ] Save these `nextReviewDate` timestamps to the local Isar database.
- [ ] **Task 4.3: Custom Quizzes & Tags**
  - [ ] Allow users to filter quizzes by tags (e.g., "Autonomic Nervous System").
  - [ ] Allow users to create custom quizzes (saved with an `isDirty` flag).

---

## Phase 5: Analytics & Cloud Sync
*Tracking performance and ensuring data isn't lost.*

- [ ] **Task 5.1: The Dashboard UI**
  - [ ] Integrate `fl_chart`.
  - [ ] Query Isar's `SessionLog` to graph "Time Spent Studying" vs "Time Spent on Tests".
  - [ ] Graph user performance across recent tests.
  - [ ] Calculate and display the user's weakest areas based on question tags.
- [ ] **Task 5.2: The Calendar View**
  - [ ] Integrate a `TableCalendar` widget.
  - [ ] Query Isar for scheduled dates and render:
    - Red dots: Upcoming Quizzes.
    - Blue dots: Upcoming/Scheduled Notes (if applicable).
    - Green dots: Completed tasks for the day.
  - [ ] Implement "missed day" logic: If a scheduled task isn't done, push it to the next day.
- [ ] **Task 5.3: Background Cloud Sync (Dirty Flag Engine)**
  - [ ] Write a background worker that checks for internet connectivity.
  - [ ] Query Isar for any user data (scores, custom notes, schedule dates) where `isDirty == true`.
  - [ ] Upload this data to a `UserData` sub-collection in Firestore under the specific User's UID.
  - [ ] On successful upload, set `isDirty = false` in Isar.

---

## Phase 6: AI Tutor & Gamification
*Adding the premium and community layers.*

- [ ] **Task 6.1: The AI Tutor (BYOK - Bring Your Own Key)**
  - [ ] Create a settings page for users to input their own Gemini/OpenAI API key.
  - [ ] Build a chat UI accessible from the reading screen.
  - [ ] Implement local RAG prompt injection: On submit, grab the text of the currently open note, append the user's question, and send it to the LLM API using the user's key.
- [ ] **Task 6.2: The Review Board (Error Flagging)**
  - [ ] Add a "Flag Error" button to Notes and Quizzes.
  - [ ] Build a form allowing the user to describe the error.
  - [ ] Save this to a `FlaggedErrors` collection in Firestore.
- [ ] **Task 6.3: AI Premium Sync (Optional Backend)**
  - [ ] If implementing the paid AI Tier, write Firebase Cloud Functions to securely manage the 10 or 30 queries/day limit and interact with the AI API using *your* server key.
  - [ ] Implement the admin logic to grant "10 AI Credits" when a Review Board flag is approved.

---

## Phase 7: Security, Polish & Launch
*Locking down the app and setting up payments.*

- [ ] **Task 7.1: Secure Process Container**
  - [ ] **Android:** Implement `FLAG_SECURE` via `flutter_windowmanager` or native `MainActivity.kt` to block screenshots and screen recording.
  - [ ] **iOS:** Implement `screen_protector` to blank the UI when recording/screenshots are detected.
- [ ] **Task 7.2: Runtime Application Self-Protection (RASP)**
  - [ ] Integrate `freerasp` to actively detect rooted/jailbroken devices, emulators, and debuggers. Close the app if detected.
- [ ] **Task 7.3: In-App Purchases (IAP)**
  - [ ] Integrate the `in_app_purchase` package.
  - [ ] Set up the Pro Tier (1-Year & 3-Year) and the AI Premium subscriptions in the Google Play Console(if app picks up then plan an IOS app).
  - [ ] Link successful purchases to unlock the "Vault Downloader" and update the user's premium status in Firestore.
- [ ] **Task 7.4: App Settings & Info Pages**
  - [ ] Build the "Contact Support" page.
  - [ ] Build the "About Developer/Creators" page with social links.
  - [ ] Implement the "Referral Code" system (validate codes via Firebase Cloud Functions for discounts).
- [ ] **Task 7.5: Obfuscation & Final Build**
  - [ ] Build the release APK/AAB/IPA using the `--obfuscate` and `--split-debug-info` flags.

---

## Phase 8: Post-Launch (V2 Features)
*Features to add after early beta testing and market validation.*

- [ ] **Task 8.1: Leaderboards**
  - [ ] Use Cloud Functions to aggregate data (Time spent studying, average test scores) across users who opt-in.
  - [ ] Render a competitive Leaderboard UI.
- [ ] **Task 8.2: Server-Side Vector RAG**
  - [ ] Transition the AI from simple "current note injection" to a full Vector Database (like Pinecone) query system for complex, multi-note questions. 
