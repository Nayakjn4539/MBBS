# Product Requirements Document (PRD): Pharmace App

## 1. Product Overview
**Name:** Pharmace
**Target Audience:** 2nd-year MBBS students in India (and beyond for revision).
**Core Value Proposition:** A comprehensive, offline-first Pharmacology study companion combining highly structured Obsidian-style notes, an extensive reasoning-based quiz bank (5,575 questions), intelligent spaced repetition, and an AI tutor.

## 2. Core Architecture
- **Frontend:** Flutter (cross-platform iOS & Android).
- **Backend:** Firebase (Authentication, Cloud Storage, Firestore, Cloud Functions).
- **Local Database:** Isar Database (Offline-first, high-speed text search).
- **Data Delivery:** "Two-Vault" strategy. Encrypted `.zip` master file downloaded upon subscription to minimize Firebase read costs. User-generated data synced via Firestore.

## 3. Key Features
### 3.1. The Note Engine
- **Obsidian-Flavored Markdown:** Support for `[[wikilinks]]`, Mermaid.js (flowcharts), and LaTeX (formulas).
- **Offline First:** All base notes are stored locally in Isar DB.
- **Copy-on-Write Edit System:** Users can add comments or custom notes, which sync to their personal Firestore document without modifying the master vault.

### 3.2. The Quiz & Spaced Repetition Engine
- **Massive Q-Bank:** 5,575 reasoning-based Anki questions integrated natively.
- **Autoscheduler (Spaced Repetition):**
  - Score < 40% ➔ Rescheduled in 3 days.
  - Score 40-60% ➔ Rescheduled in 7 days.
  - Score 70-90% ➔ Rescheduled in 14 days.
  - Score > 90% ➔ Rescheduled in 28 days.
- **Calendar View:** Red dots (upcoming quizzes), Blue dots (upcoming tests), Green dots (completed).

### 3.3. Analytics Dashboard
- Tracks time spent studying vs. testing.
- Visual graphs of test performance over time.
- Tag-based weak area identification.

### 3.4. AI Tutor (RAG Pipeline)
- Context-aware AI using the app's internal notes (Retrieval-Augmented Generation) to prevent medical hallucinations.
- **BYOK (Bring Your Own Key):** Option for students to plug in their own Gemini/OpenAI API key to bypass subscription costs.

### 3.5. Community & Gamification
- **Review Board:** Users flag errors. Approved flags grant 10 AI credits, crowdsourcing Quality Assurance.
- **Leaderboards (V2):** Rank by study time and average test scores.

## 4. Security & IP Protection
- **Secure Process Containerization:** The core application and content rendering are isolated within a hardware-secured process container (utilizing `FLAG_SECURE` and OS-level isolation) to physically prevent screen recording, screenshots, or screen-casting.
- **Complete Flutter Code Obfuscation:** Stripping metadata and renaming classes to prevent decompilation.
- **RASP Integration (`freerasp`):** Real-time monitoring for root/jailbreak, debuggers, and emulators.
- **AES-256 Encryption:** Master `.zip` payload is encrypted at rest and decrypted only in-memory within the secure container.

## 5. Monetization Strategy
- **In-App Purchases (IAP):** Native billing via Google Play Store and Apple App Store for all subscriptions and credit top-ups.
