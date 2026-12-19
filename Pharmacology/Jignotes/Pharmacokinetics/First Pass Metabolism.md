---
status: pending
tags: []
subject: Pharmacology
topic: Pharmacokinetics
up: 22
---

# First Pass Metabolism

### First-Pass Metabolism (Presystemic Elimination)

**Definition and Mechanism**
*   First-pass metabolism, also known as presystemic elimination, refers to the biotransformation of a drug that occurs before it reaches the systemic circulation.
*   When a drug is administered orally and absorbed from the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]], it enters the portal circulation and is delivered directly to the liver.
*   If the drug is rapidly metabolized in the liver or the gut wall during this initial passage, the fraction of unchanged drug that successfully enters the systemic circulation is significantly decreased.

> [!warning] Diagram Alert
> flowchart showing the pathway of an orally administered drug from the gastrointestinal tract, through the portal vein, undergoing biotransformation in the liver, and the remaining fraction entering the systemic circulation

**Impact on Bioavailability**
*   This physiological process is a major determinant of a drug's bioavailability, which is the percentage of the administered drug that is detected in the systemic circulation.
*   If the metabolic or excretory capacity of the liver and intestine is substantial for a specific agent, its bioavailability will be substantially reduced (first-pass effect).
*   Drugs that undergo extensive first-pass metabolism must be administered in much higher oral doses compared to their intravenous doses to ensure that an adequate concentration of the active drug reaches the target site of action.

**Strategies to Bypass First-Pass Metabolism**
To maximize the efficacy of medications heavily affected by this phenomenon, alternative routes of administration are frequently utilized.

| [[L-Asparaginase#Route of Administration\|Route of administration]] | Impact of First-pass metabolism |
| :--- | :--- |
| **Oral** | High impact; drug passes through portal circulation and liver before reaching systemic circulation. |
| **Intravenous (IV)** | 0% impact; bypasses hepatic metabolism entirely and yields 100% bioavailability. |
| **Sublingual** | Bypasses hepatic metabolism; allows direct absorption into the systemic circulation. |
| **Transdermal** | Bypasses hepatic metabolism; delivers drug across the skin directly into the systemic circulation. |

**Drugs with High First-Pass Metabolism**
Several important pharmacological agents are characterized by high first-pass metabolism, directly impacting their clinical dosing and administration routes.

*   **Nitroglycerin**: More than 90% of the drug is cleared during its first pass through the liver; therefore, it is primarily administered via the sublingual, transdermal, or intravenous routes to maintain efficacy.
*   **Propranolol**: Requires a much smaller dose when given intravenously compared to the oral route because IV administration completely bypasses hepatic metabolism.
*   **[[Barbiturates and Benzodiazepines|Midazolam]]**: Undergoes extensive first-pass metabolism by intestinal and hepatic cytochrome P450 3A (CYP3A), resulting in variable, dose-dependent bioavailability.
*   **[[Lidocaine]]**: Due to significant first-pass metabolism (primarily by CYP1A2 and CYP3A4), its oral bioavailability is drastically reduced (around 37%), making it unsuitable for oral administration.

> **Mnemonic for Drugs with High First-Pass Metabolism:**
> *Think:* "**P**lease **N**ote **M**y **L**iver"
> *   **P**ropranolol
> *   **N**itroglycerin
> *   **M**idazolam
> *   **L**idocaine

**Factors Influencing First-Pass Metabolism**
*   **Enzyme Induction/Inhibition**: If a drug inhibits its own metabolism or if an external agent inhibits the involved CYP isoenzymes, the oral bioavailability of a high first-pass drug is likely to increase. 
*   **Hepatic Disease**: In elderly patients or those with hepatic cirrhosis or renal insufficiency, prolonged half-lives and reduced first-pass clearance can rapidly lead to drug toxicity if doses are not meticulously adjusted.

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
        nav += "** &emsp; | &emsp; **";

        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }

        nav += "**";
        dv.paragraph(nav);

    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
