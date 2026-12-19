# User License Agreement & Terms of Service (TOS)

This document outlines the standard Terms of Service (TOS) and End User License Agreement (EULA) that must be presented to every student upon account creation. Its goal is to define what the user is paying for, protect the Developer's intellectual property, and limit legal liability.

## 1. Description of Service
Pharmace is a digital "Academic Supplement" for Pharmacology. A paid subscription grants the user a **personal, non-transferable, and non-exclusive license** to access:
- **Pro Plan:** 5-Year MBBS Pharmacology Notes, 5,575+ Quiz Questions, and Analytics Dashboard.
- **AI Premium (Optional):** Access to an AI-powered tutor using RAG (Retrieval-Augmented Generation) based on the app's internal notes.

## 2. No Medical Advice (The Ironclad Disclaimer)
**CRITICAL:** This app is a study aid for educational purposes only. 
- It is **NOT** a clinical decision-support tool.
- Information (including drug dosages, indications, and contraindications) must be verified against primary medical literature and official clinical guidelines.
- The Developer and Content Creators are not liable for any clinical outcomes or medical errors resulting from the use of this app.

## 3. Intellectual Property & Prohibited Uses
Users are strictly prohibited from:
- **Extraction:** Attempting to decompile, reverse-engineer, or "scrape" the notes/quizzes from the app's local database.
- **Sharing:** Sharing account credentials with other students. The license is for **one user across a maximum of [X] devices**.
- **Redistribution:** Copy-pasting, screenshotting, or screen-recording content for the purpose of redistribution on Telegram, WhatsApp, or other platforms.
- **AI Abuse:** Attempting to "jailbreak" the AI tutor or use the AI credits for non-medical/non-educational queries.

## 4. Subscriptions & Refunds
- **Native Billing:** All payments are processed through the Google Play Store or Apple App Store.
- **Refund Policy:** Refunds are subject to the policies of the respective App Stores. The Developer does not process direct refunds.
- **Tier Changes:** Users can upgrade from 1-Year to 3-Year plans via the app store's subscription management interface.

## 5. Gamified QA (The Review Board)
- By submitting a flag/correction via the Review Board, the user grants Pharmace a perpetual, royalty-free license to use that suggestion to improve the vault.
- Reward credits (AI credits) are granted solely at the discretion of the Admin after the flag is verified and approved.

## 6. Termination of Access
The Developer reserves the right to terminate or suspend access to the app without refund if a user is found to be in violation of the "Prohibited Uses" (e.g., detected screen-recording or multiple simultaneous logins from different IP addresses).

---

**Implementation Tip:**
*In your Flutter app, this text should be shown in a scrollable "Terms & Conditions" dialog during the Sign-Up process. The user must tap "I Agree" before the account is created in Firebase.*
