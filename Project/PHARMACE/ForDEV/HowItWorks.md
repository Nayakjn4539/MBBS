# How It All Works: Technical Implementation Plan

This document maps out the logical flow and code architecture for Pharmace, serving as the master blueprint for your development.

## 1. Data Ingestion & Transformation (Python)
Before the app can run, raw data must be converted into a structured format.
- **Notes:** `.docx` files are converted to Obsidian-flavored `.md` using Python (`mammoth` + custom regex). Images are replaced with Mermaid.js flowchart code where possible.
- **Quizzes:** The Anki `.apkg` is extracted. The SQLite database inside is parsed into a JSON array of `Question` objects (with `text`, `options`, `answer`, `explanation`, `tags`).
- **Packaging:** All `.md` files and the quiz JSON are compressed into a master `vault.zip` and encrypted using AES-256.

## 2. The App Lifecycle (Flutter)
### 2.1. Initial Setup
1.  **Auth:** User logs in via Firebase Auth.
2.  **Vault Check:** App checks local storage for the decrypted database. If missing/outdated, it downloads `vault.zip` from Firebase Cloud Storage.
3.  **Bootstrap:** Decrypts zip in memory, unzips, and populates the **Isar Database** with Note and Quiz records.

### 2.2. The Reading Engine
- **Parser:** Uses `flutter_markdown` with custom `SyntaxExtensions`.
- **Wikilinks:** On tap, the app queries Isar for a Note with that title and pushes a new route.
- **Interactive Elements:** Mermaid flowcharts are rendered via `flutter_mermaid`. LaTeX is rendered via `flutter_math_fork`.

### 2.3. The Quiz & Autoscheduler Engine
- **Session:** User selects a topic. App fetches questions from Isar.
- **Feedback:** After each question, the reasoning is shown.
- **Spaced Repetition (The Logic):**
    - On quiz completion, the `scorePercentage` is calculated.
    - The app updates the `nextReviewDate` in Isar for that topic/quiz:
        - `< 40%`: `DateTime.now().add(Duration(days: 3))`
        - `40-60%`: `DateTime.now().add(Duration(days: 7))`
        - `70-90%`: `DateTime.now().add(Duration(days: 14))`
        - `> 90%`: `DateTime.now().add(Duration(days: 28))`
- **Calendar:** The Dashboard queries Isar for all `nextReviewDate` entries and plots them on the `TableCalendar`.

### 2.4. Cloud Sync (The "Dirty Flag" Strategy)
- User-generated data (Notes edits, Quiz scores, Scheduled dates) are stored in Isar with a `isDirty` boolean.
- A background worker detects internet, finds all `isDirty == true` records, and pushes them to the user's Firestore sub-collection.
- Upon success, `isDirty` is set to `false`.

## 3. The AI Tutor (RAG Implementation)
### 3.1. Phase 1: BYOK (Client-Side)
- User enters API Key. 
- When a question is asked, the app fetches the current Note text.
- It sends a prompt to Gemini/OpenAI: *"Using the following note: [Note Text], answer the question: [User Question]"*.

### 3.2. Phase 2: Server-Side RAG (Future)
- Cloud Functions receive the query.
- They query a Vector Database (Pinecone or Firestore Vector Search) for the most relevant note chunks.
- The context + question is sent to the LLM, and the answer is returned to the app.

## 4. Performance & Analytics
- **Analytics:** Every study/quiz session writes a `SessionLog` to Isar (Duration, Score, Topic).
- **Dashboard:** Uses `fl_chart` to aggregate `SessionLog` data into daily/weekly performance graphs.
- **Weak Areas:** The app identifies tags from questions with the lowest average scores and highlights them in the Analytics tab.
