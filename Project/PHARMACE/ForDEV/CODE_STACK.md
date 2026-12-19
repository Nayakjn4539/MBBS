# Pharmace Developer Code Stack

To build Pharmace successfully, you need to master specific tools across the frontend, backend, and data-processing pipelines. Since you are already learning Flutter and Dart, you have a head start.

## 1. Frontend (Mobile App)
*   **Language:** Dart
*   **Framework:** Flutter
*   **State Management:** Riverpod or Provider (Crucial for handling complex states like the Autoscheduler and Sync engine).
*   **Markdown Parsing:** `flutter_markdown` (You will need to learn how to write custom syntax builders using Regex for Obsidian tags).
*   **Visuals:** `flutter_math_fork` (LaTeX), `flutter_mermaid` (Flowcharts), `fl_chart` (Analytics Dashboard graphs).
*   **Billing:** `in_app_purchase` package for native store payments.
*   **Secure Container/Isolation:** `flutter_windowmanager` (for Android hardware-level window protection) and `screen_protector` (for iOS recording/screenshot detection and UI blanking).

## 2. Local Database (Offline First)
*   **Database:** Isar Database (Highly recommended over SQLite for Flutter. It is blazingly fast and supports full-text search out of the box).
*   **Concept to Learn:** NoSQL local storage and querying by indexing (e.g., querying all notes where `status == 'pending'`).

## 3. Backend (Firebase)
*   **Authentication:** Firebase Auth (Google Sign-In, Email/Password).
*   **Database:** Cloud Firestore (To sync user progress, custom notes, and the Review Board flags).
*   **Storage:** Firebase Cloud Storage (To host the encrypted `.zip` vaults).
*   **Serverless Logic:** Firebase Cloud Functions (Written in **TypeScript/Node.js**). *Required later for the AI Tutor credit system and secure RAG queries.*

## 4. Security
*   **Obfuscation:** Flutter's native `--obfuscate` build flags.
*   **RASP:** `freerasp` package (Root detection, emulator detection).
*   **Encryption:** `encrypt` package in Dart (AES-256 for decrypting the `.zip` in memory).
*   **Process Isolation:** Understanding native `MainActivity` (Android) and `AppDelegate` (iOS) life-cycles to apply secure window flags immediately upon app launch.

## 5. Data Processing Pipeline (Python)
*You will need basic Python skills to convert your existing data before it ever touches the app.*
*   **Word to Markdown:** Python script using `mammoth` or `pandoc` to convert `.docx` to `.md`.
*   **Anki Extraction:** Python script to extract the `.apkg` (which is just a zipped SQLite DB) into a clean JSON array that your app can easily inject into Isar DB.
