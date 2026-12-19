---
status: pending
tags: []
subject: Pharmacology
topic: Androgens And Related Drugs
up: 289
---

# 5-Alpha Reductase Inhibitors

## Overview
5-Alpha reductase inhibitors are a class of medications primarily used in the management of androgen-related disorders, acting as key therapeutic agents to modify the hormonal environment of the [[prostate gland]]. 

## Mechanism of Action
*   **Target Enzyme:** These drugs act by competitively inhibiting the enzyme 5-alpha reductase.
*   **Hormonal Blockade:** By blocking this enzyme, they prevent the conversion of [[testosterone]] into its highly potent active metabolite, [[dihydrotestosterone]] (DHT).
*   **End Result:** The overall reduction in systemic and tissue-level DHT decreases androgenic stimulation in target organs like the prostate, halting further glandular enlargement.

> [!warning] Diagram Alert
> flowchart showing the conversion pathway of testosterone to dihydrotestosterone mediated by the enzyme 5-alpha reductase and the specific blockade of this enzymatic pathway by 5-alpha reductase inhibitors

## Pharmacological Agents and Dosing
The two primary agents in this category are administered orally and are highly effective for long-term therapy. 

| Drug Name | Route of Administration | Typical Daily Dosage |
| :--- | :--- | :--- |
| **[[5-Alpha Reductase Inhibitors\|Finasteride]]** | Oral | 5.0 mg |
| **Dutasteride** | Oral | 0.5 mg |

*Note: Both medications are predominantly available as oral tablets for daily dosing.*

## Clinical Indications
*   **[[Benign Prostatic Hyperplasia]] ([[Geriatric Health Problems|BPH]])**: These agents are considered a cornerstone in the medical management of BPH. By decreasing the physical size of the enlarged prostate, they significantly improve obstructive urinary symptoms and lower the risk of acute urinary retention.

## Adverse Effects
Because 5-alpha reductase inhibitors fundamentally alter the male sex hormone profile, their adverse effect profile is predominantly sexual and reproductive in nature:
*   **Impotence / [[Erectile dysfunction]]**: This is a well-documented and highly tested adverse effect resulting from the use of finasteride and dutasteride. 
*   **Loss of Libido**: Directly secondary to the suppression of the potent androgen dihydrotestosterone.

### Mnemonic
To easily remember the drugs, mechanism, and the main side effect, think of the acronym **FADE**:
*   **F**inasteride
*   **A**lpha-reductase enzyme inhibition (5-alpha)
*   **D**utasteride
*   **E**rectile dysfunction (Impotence)

*Alternatively: **F**inasteride and **D**utasteride **F**reeze **D**ihydrotestosterone!*

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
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
