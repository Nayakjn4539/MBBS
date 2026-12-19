# 📚 Coding Skills Checklist: The MBBS App

To build the MBBS Obsidian Vault App as outlined in your PRD, you will need to learn a specific set of tools, languages, and frameworks. This list is organized from the absolute basics to the advanced cloud features.

## 1. Core Programming Languages

- [ ] **Dart (The foundation of Flutter):**
    
    - [ ] Variables, Data Types, and Collections (Lists, Maps).
        
    - [ ] Object-Oriented Programming (Classes, Methods, Inheritance).
        
    - [ ] **Asynchronous Programming:** `Future`, `async/await`, and `Stream` (Crucial for database queries and downloading files without freezing the app).
        
    - [ ] Regular Expressions (Regex) in Dart (Essential for your custom Markdown parser, identifying `[[Wikilinks]]`, and extracting the YAML frontmatter).
        
- [ ] **TypeScript / JavaScript (For the Backend):**
    
    - [ ] Basic syntax and functions (You need this to write Firebase Cloud Functions for the AI pipeline and Razorpay webhooks).
        

## 2. Frontend Development (Flutter)

- [ ] **UI Fundamentals:**
    
    - [ ] Building layouts with `Column`, `Row`, `Container`, `Stack`.
        
    - [ ] Mastering specific data widgets: `ListView.builder`, `ExpansionTile`, and `DataTable` (For your Curriculum Tracker).
        
    - [ ] Styling and Theming (Colors, Fonts, Dark/Light mode).
        
- [ ] **State Management (Crucial for performance):**
    
    - [ ] Pick one modern state management solution (Highly recommend **Riverpod** or **Provider**). You need this to manage whether the user is Free or Premium across the whole app.
        
- [ ] **Navigation & Routing:**
    
    - [ ] Basic pushing and popping screens.
        
    - [ ] Implementing Deep Links / Universal Links (To open the app from your website after a successful payment).
        
- [ ] **File Handling & Storage:**
    
    - [ ] Using `path_provider` to find hidden directories on the phone.
        
    - [ ] Using the `archive` package to unzip the master `.zip` file on the device.
        

## 3. Local Database Management (Offline-First)

- [ ] **Isar Database (or SQLite/sqflite):**
    
    - [ ] Defining database schemas (Collections, Fields, Indexes).
        
    - [ ] Writing queries (e.g., _Find all notes where subject = ENT and sort by 'up' column_).
        
    - [ ] CRUD operations (Create, Read, Update, Delete notes).
        
    - [ ] Setting up database encryption (e.g., Encrypted Isar) to protect the MBBS files from being extracted via USB.
        

## 4. Backend-as-a-Service (Firebase)

- [ ] **Firebase Authentication:**
    
    - [ ] Email & Password sign-up/login.
        
    - [ ] Google Sign-In integration.
        
- [ ] **Cloud Firestore (NoSQL Database):**
    
    - [ ] Structuring Collections and Documents securely.
        
    - [ ] Reading and writing data (Saving the user's flagged errors, syncing the 'dirty' notes).
        
    - [ ] Setting up Firestore Security Rules (Ensuring User A cannot read User B's edits).
        
- [ ] **Firebase Cloud Storage:**
    
    - [ ] Uploading your encrypted `free_vault.zip` and `premium_vault.zip`.
        
    - [ ] Generating secure download URLs via Flutter.
        
- [ ] **Firebase Cloud Functions (Node.js/TypeScript):**
    
    - [ ] Creating HTTP triggers (To receive webhooks from Razorpay when a student pays).
        
    - [ ] Creating Callable functions (To securely send the student's question + note text to the Gemini/OpenAI API without exposing your API keys in the app).
        

## 5. Third-Party Integrations & APIs

- [ ] **AI Integration:**
    
    - [ ] Connecting to the Gemini Developer API or OpenAI API via HTTP requests (in your Cloud Functions).
        
    - [ ] Prompt Engineering logic (Injecting context and strict boundaries into the API call).
        
- [ ] **Markdown Packages:**
    
    - [ ] Implementing packages like `flutter_markdown`.
        
    - [ ] Writing custom `MarkdownElementBuilder` classes to intercept `> [!warning]` and draw a yellow box instead of a standard quote.
        

## 6. Security & Advanced Native Features

- [ ] **Code Obfuscation:**
    
    - [ ] Learning how to build the release APK/AAB with `--obfuscate` and `--split-debug-info` flags.
        
- [ ] **Runtime Application Self-Protection (RASP):**
    
    - [ ] Integrating packages like `freerasp` to block the app on rooted/jailbroken phones.
        
    - [ ] Implementing packages like `flutter_windowmanager` (Android) to block screenshots and screen recording.
        

## 7. The Web Funnel (For the "Netflix Loophole")

- [ ] **Basic Web Development:**
    
    - [ ] HTML/CSS/JS or basic Flutter Web to build your landing page.
        
- [ ] **Payment Gateway Integration:**
    
    - [ ] Integrating the **Razorpay Standard Checkout** on your website.
        
    - [ ] Setting up Webhooks in the Razorpay dashboard to ping your Firebase Cloud Functions upon successful payment.