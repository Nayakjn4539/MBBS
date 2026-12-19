# PRD: The MBBS Obsidian Vault App

## 1. Product Overview

**Tagline:** The ultimate, AI-powered academic supplement for Indian MBBS students.

**Objective:** To provide a lightning-fast, offline-first medical study application featuring interconnected notes, a gamified curriculum tracker, and a localized AI tutor, without exposing the core intellectual property to piracy.

**Target Audience:** Indian MBBS students (~600,000 Total Addressable Market).

## 2. Business & Monetization Strategy

**Model:** Hybrid "Reader App" Strategy (Website for high margin, App Store for convenience).

**Legal/Marketing:** Strictly marketed as an "Academic Supplement," not clinical advice.

|                    |                               |                              |                                  |
| ------------------ | ----------------------------- | ---------------------------- | -------------------------------- |
| **Tier**           | **Access Level**              | **Website Price (Razorpay)** | **App Store Price (IAP Markup)** |
| **Free**           | 3 Chapters for each Subject   | ₹0                           | ₹0                               |
| **Base**           | 5-Year Vault (No AI)          | ₹5,000 (One-time)            | ₹5,999 (One-time)                |
| **Base (Monthly)** | 5-Year Vault (No AI)          | ₹100 / month                 | ₹149 / month                     |
| **AI Premium**     | 5-Year Vault + 30 Prompts/Day | ₹249 / month                 | ₹299 / month                     |

**User Funnel:**

1. Marketing (Social Media/YouTube) drives users to the Website.
    
2. User purchases on the Website.
    
3. Website triggers a Universal Deep Link (e.g., `mbbsnotes://success`).
    
4. Phone opens the app, authenticates via Firebase, and unlocks Premium automatically.
    

## 3. System Architecture & Tech Stack

- **Frontend:** Flutter & Dart.
    
- **Local Database:** Isar (or SQLite) for offline-first, high-speed queries.
    
- **Backend (BaaS):** Firebase.
    
    - _Auth:_ Email/Password, Google Sign-in.
        
    - _Firestore:_ User profiles, sync timestamps, user-edited notes.
        
    - _Cloud Storage:_ Hosting the encrypted master `.zip` files.
        
    - _Cloud Functions:_ Securely handling AI API calls and Webhook payments.
        
- **AI Provider:** Gemini Developer API or OpenAI API (Accessed _only_ via Cloud Functions).
    

## 4. Security & IP Protection

- **The Two-Vault System:** Free users only download `free_vault.zip`. Premium users download `premium_vault.zip`. Free users physically never possess the premium data.
    
- **Code Obfuscation:** Flutter release builds compiled with `--obfuscate` to hide backend logic.
    
- **Runtime Protection:** Integration of RASP (e.g., `freerasp`) to detect rooted/jailbroken devices and block screenshots/screen recordings.
    
- **Encrypted Storage:** The `.zip` is decrypted in memory and saved to an encrypted local database (e.g., SQLCipher/Encrypted Isar).
    

## 5. Core Feature Specifications

### 5.1 The Offline Note Engine (Obsidian Parser)

- **Custom Markdown Rendering:** Extended standard Markdown to support Obsidian syntax.
    
- **Wikilinks:** Tapping `[[Concept]]` queries the local database and pushes the new note to the screen.
    
- **Callouts:** Custom UI containers to render `> [!warning]`, `> [!info]`, etc.
    
- **Sync Engine:** * "Dirty" flag system: Local edits are marked `pending_sync`.
    
    - Background worker pushes edits to Firestore when online.
        
    - App pulls only notes with a `lastEdited` timestamp newer than the device's `lastSync`.
        

### 5.2 The Curriculum Tracker & Index (Dataview Alternative)

- **The Validation Gatekeeper:** * Before a note is saved to the `MainVault`, the app checks the YAML frontmatter.
    
    - The `up:` field must be strictly numerical (e.g., `15.1`).
        
    - If missing or invalid, the note is saved to a `DraftsVault` and will not sync to the cloud.
        
- **The UI:** Uses `ExpansionTile` for Subjects/Topics and `DataTable` for notes, sorted strictly by the `up` numerical value.
    
- **The Template Injection:** Pressing "New Note" automatically inserts this exact string with real-time OS variables:
    

```
---
status: pending
tags: []
subject: 
topic: 
up: 
Date: {{date}}
Time: {{time}}
video link: 
---
```

### 5.3 The AI Tutor (Strict Note-Based RAG)

- **Limitation:** Maximum 30 prompts per day to protect API server costs.
    
- **Mechanism:** * User asks a question on the reading screen.
    
    - App sends the question + the text of the _current note_ to Firebase Cloud Functions.
        
    - Cloud Function prompts the LLM: _"Answer using ONLY the provided note text. Cite the source at the end."_
        
    - Answer streams back to the user.
        

### 5.4 The Gamified Review Board

- **Action:** User taps "Flag Error/Suggest Edit" on a note and submits a correction.
    
- **Routing:** Saved to `FlaggedErrors` collection in Firestore.
    
- **Admin Review:** Admin approves the fix.
    
- **Reward Loop:** A Cloud Function listens for the `approved` status and automatically credits the user's account with 50 AI Credits, sending an in-app thank you notification.
    

## 6. Phased Development Roadmap

### Phase 1: The Local MVP (Weeks 1-2)

- Initialize Flutter project and Isar Database.
    
- Build the base UI (Drawer, Note Reader, Drafts Tab).
    
- Implement the Custom Markdown parser (Wikilinks, Callouts).
    
- Build the Curriculum Tracker (`ExpansionTile` UI and YAML `up` field validation).
    
- Implement the New Note template injector.
    

### Phase 2: Cloud & Subscriptions (Weeks 3-4)

- Connect Firebase Auth and Firestore.
    
- Implement the Two-Vault download system from Cloud Storage.
    
- Build the background Sync Engine (Dirty flags & Timestamp catch-up).
    
- Build the Web Portal for Razorpay checkouts and the Firebase Webhook to upgrade users.
    
- Implement Universal Deep Links (Web-to-App routing).
    

### Phase 3: AI & Gamification (Weeks 5-6)

- Write the secure Firebase Cloud Function for the AI API.
    
- Build the in-app AI Chat UI with the 30-prompt daily counter.
    
- Implement the Gamified Review Board UI and the automated reward Cloud Function.
    
- Add final security layers (Obfuscation, Screen-record blocking).