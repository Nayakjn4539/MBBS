---
status: pending
tags: []
subject: Pharmacology
topic: Pharmacokinetics
up: 13
---

# Bioavailibility

### Bioavailability

**Definition**: Bioavailability is the rate and extent to which an administered drug reaches the systemic circulation in an unchanged form. For intravenous administration, the bioavailability is generally considered to be 100% (or F = 1). For non-intravenous routes (such as oral administration), the bioavailability is typically less than 100% due to incomplete absorption and first-pass metabolism. 

> [!warning] Diagram Alert
> Graph showing plasma drug concentration versus time curve illustrating the three main parameters of bioavailability: Cmax, Tmax, and AUC

**Key Parameters of Bioavailability**,,:
*   **Peak plasma concentration ($C_{max}$)**: The maximum concentration of the drug obtained in the plasma after administration.
*   **Time to peak plasma concentration ($T_{max}$)**: The time required to reach $C_{max}$. It is an indicator of the rate of drug absorption.
*   **Area under the curve (AUC)**: Represents the total extent of drug absorption and overall drug exposure in the systemic circulation.

**Calculation**:
Absolute bioavailability ($F$) is calculated by comparing the AUC of the drug administered via a non-intravenous route (like oral) to the AUC of the same drug given intravenously:

$Bioavailability (F) = \frac{AUC (oral)}{AUC (IV)} \times 100$

**Factors Affecting Bioavailability**:
*   **First-pass metabolism**: High metabolic degradation by hepatic enzymes or gut wall enzymes before the drug reaches the systemic circulation heavily reduces bioavailability.
*   **[[L-Asparaginase#Route of Administration|Route of administration]]**: Dictates the barriers the drug must cross. Intravenous bypasses absorption entirely, while oral routes depend heavily on the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] environment.
*   **Physicochemical properties**: The degree of ionization and lipid solubility determines how readily the drug diffuses across biological membranes.
*   **Pharmaceutical factors**: The rate of disintegration and dissolution of different formulations (e.g., tablet vs. solution) alters absorption rates.

### Bioequivalence

**Definition**: If two different formulations of a drug have the same bioavailability and rate of absorption, they are said to be bioequivalent. 

**Related Terminology**:
*   **Chemical equivalence**: When two dosage forms contain the exact same amount of the active drug, they are chemically equivalent. 

*Note: Chemically equivalent drugs from different manufacturers may NOT be bioequivalent. Variations in excipients, binders, or manufacturing processes can alter the dissolution rate, leading to different plasma concentrations.*

**Clinical Significance**:
*   The study of bioequivalence involves comparing the bioavailability of different formulations (e.g., a brand name vs. a generic formulation).
*   Variation in bioavailability (non-equivalence) can lead to either therapeutic failure (if levels are too low) or drug toxicity (if levels are too high).
*   This variation is particularly dangerous for drugs with a narrow therapeutic index (drugs where the margin between the effective dose and the toxic dose is very small).
*   For these critical drugs, a preparation from a single manufacturer should be consistently prescribed and used by the patient.

**Important Drugs Requiring Strict Bioequivalence**:
*Mnemonic*: **C**areful **P**atients **D**emand **A**ccuracy
*   **C** - Corticosteroids
*   **P** - [[Phenytoin]]
*   **D** - [[Digoxin]]
*   **A** - [[Anticoagulants]]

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
