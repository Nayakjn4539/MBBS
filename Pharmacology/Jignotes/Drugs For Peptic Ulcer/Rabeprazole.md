---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Peptic Ulcer
up: 767
---

# Rabeprazole

## Overview
*   **Class:** Proton-Pump Inhibitors (PPIs).
*   **Primary Indication:** Treatment of [[Peptic Ulcer Disease]], [[Gastro-oesophageal reflux Disease|Gastroesophageal Reflux Disease]] (GERD), and eradication of [[Helicobacter pylori]].

## Mechanism of Action
*   Rabeprazole is a prodrug that requires an acidic environment for its activation.
*   It is absorbed in the small intestine, enters the bloodstream, and diffuses into the [[parietal cells]] of the stomach.
*   In the highly acidic pH of the secretory canaliculi, it is converted into its active, charged form, a sulfenamide derivative.
*   The active form binds **covalently and irreversibly** to the sulfhydryl (SH) groups of the H+, K+-ATPase enzyme (the proton pump) on the apical membrane of the parietal cell.
*   This causes a profound, long-lasting, and dose-dependent inhibition of both basal and stimulated gastric acid secretion.

> [!warning] Diagram Alert
> mechanism of action of proton pump inhibitors in the parietal cell highlighting the H+, K+-ATPase pump

## Pharmacokinetics
*   **Administration:** Available in Oral (enteric-coated tablets to prevent premature degradation by stomach acid) and Intravenous (IV) formulations.
*   **Timing:** Should be taken 15 to 30 minutes before meals. Food stimulates the secretion of acid into the canaliculi, which is necessary for the maximal activation of the drug.
*   **Half-life & Duration:** The plasma half-life is relatively short (1-2 hours), but the suppression of acid secretion lasts for 24 hours or more because of the irreversible nature of the enzyme inhibition. Secretion gradually resumes over 3-4 days after stopping the drug as new proton pumps are synthesized.
*   **Metabolism:** Extensively metabolized in the liver by the [[cytochrome P450]] system.

## Therapeutic Uses
1.  **Peptic Ulcer Disease (PUD):** Promotes rapid ulcer healing and provides superior symptom relief for both gastric ulcers and [[duodenal ulcers]] compared to [[H2 receptor antagonists]].
2.  **Gastroesophageal Reflux Disease (GERD):** Drug of choice for symptomatic relief, healing of erosive esophagitis, and prevention of complications.
3.  **Helicobacter pylori Eradication:** Used as a core component of triple or quadruple therapy regimens to eradicate the bacteria and prevent ulcer recurrence.
4.  **NSAID-induced Ulcers:** Indicated for the healing and prophylaxis of ulcers in patients who require continuous therapy with NSAIDs.
5.  **[[Zollinger-Ellison Syndrome]]:** High-dose therapy is highly effective in managing this gastric hypersecretory state caused by a gastrinoma.
6.  **Bleeding Peptic Ulcer:** High-dose IV therapy reduces rebleeding after therapeutic endoscopy by significantly raising gastric pH, which facilitates clot formation and retards clot dissolution.
7.  **Stress Ulcer Prophylaxis:** Intravenous rabeprazole is highly effective in critically ill patients in the intensive care unit.
8.  **[[Aspiration Pneumonia]] Prophylaxis:** Given preoperatively to reduce the risk of acid aspiration during general anesthesia.

## Dosage
| Indication | Route | Standard Dose |
| :--- | :--- | :--- |
| **[[Peptic Ulcer Disease\|Peptic Ulcer]] / [[Gastro-oesophageal reflux Disease\|GERD]]** | Oral | 20 mg once daily (OD), |
| **H. pylori Eradication** | Oral | 20 mg twice daily (BD) for 7-14 days (part of triple therapy), |
| **Zollinger-Ellison Syndrome** | Oral | 60 mg/day (dose can be titrated up based on acid output) |
| **Bleeding Peptic Ulcers** | IV | 80 mg bolus injection, followed by 8 mg/hr continuous infusion for 3 days |

## Adverse Effects
Rabeprazole is generally very safe and well-tolerated. 
*   **Common / Mild:** Nausea, loose stools/[[Epidemiology & control of acute diarrheal disease\|diarrhea]], headache, [[Chronic abdominal pain|abdominal pain]], dizziness, and muscle/joint pain.
*   **Long-term use concerns:**
    *   Increased incidence of [[osteoporosis]]-related fractures of the hip, wrist, or spine.
    *   Deficiency of [[Vitamin B12]] (Cyanocobalamin) due to prolonged reduction in gastric acid, which is needed to cleave the vitamin from dietary proteins.
    *   Increased risk of enteric infections, including [[Clostridium difficile]]-associated diarrhea.
    *   [[Glomerulonephritis#Interstitial Nephritis|Interstitial nephritis]].

*Mnemonic for PPI adverse effects:* **"PPIs Can Cause Harm"**
*   **P**neumonia (increased risk of respiratory infections)
*   **P**ain (Headache, abdominal, joint pain)
*   **I**nterstitial nephritis
*   **S**tomach infections (C. difficile)
*   **C**alcium decrease (Fracture risk)
*   **C**obalamin (B12) deficiency
*   **H**ypomagnesemia

## Drug Interactions
*   Requires gastric acidity for the absorption of certain weakly basic drugs; thus, it may decrease the absorption of drugs like [[ketoconazole]] and [[itraconazole]].
*   While it undergoes hepatic metabolism, Rabeprazole has a lower potential for significant drug interactions via the cytochrome P450 enzymes compared to [[Omeprazole]].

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
