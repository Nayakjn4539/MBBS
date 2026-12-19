# Legal & Financial Blueprint for Pharmace

This document outlines the financial management and legal compliance requirements for the Pharmace project. It is designed to help the group make informed decisions on handling revenue, filing taxes, and operating legally within India.

## 1. Handling the Revenue: Joint vs. Individual Account
Given that the group operates on absolute trust and there are no concerns about financial scandals, there are two main ways to handle the influx of subscription money:

### Option A: One Student Handles the Money (Individual Account)
*Since trust is paramount, this is the easiest way to start.*
- **How it works:** All App Store and Google Play payments are routed to one developer's existing personal savings or current account. This person then manually distributes the royalty splits to the other members.
- **Pros:** Zero friction to start. No bank visits, no complex paperwork, and immediate setup.
- **Cons (The Catch - Taxes):** The income tax burden falls entirely on this one individual. If the app makes ₹20 Lakhs in a year, the government sees that as the individual's personal income. They will be pushed into a higher tax bracket and must pay taxes on the whole amount before distributing the rest. (The group must agree to deduct the exact tax amount incurred by this person from the total revenue *before* dividing the net profit).

### Option B: Opening a Business Account (Recommended for Scale)
- **How it works:** Opening a business current account in the name of a registered firm. (Note: A standard "Joint Savings Account" is not meant for commercial business transactions and can be flagged by the bank).
- **Pros:** Clean accounting. It separates "app money" from "personal pocket money." It makes filing taxes and tracking server/AI expenses completely transparent.
- **Cons:** Requires formally registering a business entity (like a Partnership Firm or LLP) and getting a PAN card for the business before opening the account.

**Verdict for the Group:** Start with **Option A (Individual Account)** for the Beta and initial launch to avoid legal friction and upfront costs. Once the app crosses a significant revenue threshold (e.g., ₹5-10 Lakhs) and proves its market fit, immediately transition to registering a formal entity (Option B) to manage taxes efficiently.

## 2. Business Entity Registration (Future Step)
When you are ready to formalize the business:
- **Limited Liability Partnership (LLP):** This is the best structure for a group of friends. It protects your personal assets in the highly unlikely event of a massive lawsuit, and it formalizes the profit-sharing percentages legally.
- **Sole Proprietorship (If staying with Option A):** The developer registers as a sole proprietor (e.g., "Pharmace Education"). Easy to set up via Udyam Registration (MSME).

## 3. Indian Taxation Laws: GST & ITR
### Income Tax Returns (ITR)
- **YES, you must file ITR.** Whoever receives the money in their bank account must declare it as income. 
- Under Indian tax law, software development and educational services can often be filed under **Section 44ADA** (Presumptive Taxation for Professionals), where 50% of the gross receipts are presumed to be the profit, and tax is paid only on that 50%. This is highly beneficial for businesses with low overhead.

### Goods and Services Tax (GST)
- **The Threshold:** You do NOT need a GST registration until your app's annual revenue crosses **₹20 Lakhs** (for service providers in most states). 
- **The App Store Exception:** Google and Apple require a GST number if you want to claim Input Tax Credit or for specific B2B payouts, but for simply receiving B2C In-App Purchase (IAP) payouts, you can usually start without one until you hit the ₹20 Lakh limit.
- *Action Plan:* Ignore GST on Day 1. Register for GST only when you project crossing the ₹20 Lakh annual revenue mark.

## 4. Legal Compliance for Medical Apps in India
Even as a study supplement, you must protect yourselves legally:
- **The Digital Personal Data Protection Act, 2023 (DPDP):** You are collecting user emails and passwords. Your app must have a clear "Privacy Policy" stating how data is stored (Firebase), that it is strictly protected, and that users can request account deletion.
- **Consumer Protection (E-Commerce) Rules, 2020:** Since you are selling a digital subscription, you must have a clear refund policy (which will be "Handled via Google Play / Apple App Store"), pricing transparency, and a functional "Contact Support" email.
- **The Ironclad Medical Disclaimer:** As outlined in the `USER_LICENSE.md`, the app must boldly state it is an "Academic Supplement" and not a "Clinical Diagnostic Tool." This protects you from medical negligence liability under Indian law.

---
**Summary Action Plan for the Meeting:**
1. Pick one trusted person to receive the Apple/Google payouts initially.
2. Agree that any Income Tax incurred by that person on the app's revenue will be deducted from the *total pool* before profits are split.
3. Commit to forming an LLP and opening a formal business account once the app proves successful.
