# Privacy Policy (DPDP Act 2023 Compliance)

*Note to Developer: You do not need to display the entire 30+ page legal text of India's Digital Personal Data Protection (DPDP) Act, 2023 to your users. Instead, you must display a **Privacy Policy** that complies with the Act's core requirement: giving users clear, plain-language notice of what data you collect and why.*

---

## What the User Sees (To be displayed in the App)

**Privacy Policy & Data Notice**
*Last Updated: [Insert Date]*

Welcome to Pharmace. To provide you with seamless cross-device syncing, AI features, and secure access to our study materials, we need to collect a minimal amount of personal data. Under India’s Digital Personal Data Protection Act, 2023, you have the right to know how your data is handled.

**1. What Data We Collect**
- **Account Information:** Your email address, name, and profile picture (if logging in via Google Auth).
- **Study Data:** Your quiz scores, custom notes, study schedules, and error flags submitted to the Review Board.
- **Device Information:** Basic device identifiers necessary to enforce our anti-piracy policies and limit simultaneous logins.
- **API Keys (Optional):** If you use the "Bring Your Own Key" (BYOK) AI feature, your API key is stored locally on your device and is never uploaded to our servers.

**2. Why We Collect It (Purpose)**
- To authenticate your account securely.
- To sync your reading progress and quiz scores across your devices.
- To analyze overall app performance (e.g., average quiz scores) to improve our content.
- To manage your subscription status via Apple or Google App Stores.

**3. How We Store & Protect Your Data**
Your personal data is encrypted and stored securely on Google Firebase cloud servers. We do not sell, rent, or share your personal data with third-party advertisers or marketing agencies.

**4. Your Rights (Data Deletion)**
You own your data. You have the right to request a complete deletion of your account and all associated data at any time. You can do this directly within the app by navigating to **Settings -> Account -> Delete Account**, or by emailing our support team at [Insert Support Email].

By clicking "I Agree", you consent to the collection and processing of your data as outlined above.

---

## Developer Implementation Guide

### How to display this in the Flutter App:
The DPDP Act emphasizes **"freely given, specific, informed and unambiguous consent."**
1. **The UI:** Do not hide this in a tiny link at the bottom of the screen. When a user clicks "Sign Up" or "Login with Google" for the first time, intercept the action and show a `showModalBottomSheet` or an `AlertDialog`.
2. **The Content:** Place the text above inside a scrollable `SingleChildScrollView`.
3. **The Action:** At the bottom of the scroll view, place an unchecked `Checkbox` next to the text "I have read and agree to the Privacy Policy and User License Agreement". 
4. **The Gateway:** The "Create Account" button must remain disabled/grayed out until that checkbox is explicitly ticked by the user.

### Where to find the official DPDP Act, 2023:
If you need to reference the actual legal gazette for future legal consultations, the official English PDF is hosted by the Ministry of Electronics and Information Technology (MeitY) on their official website (meity.gov.in).
