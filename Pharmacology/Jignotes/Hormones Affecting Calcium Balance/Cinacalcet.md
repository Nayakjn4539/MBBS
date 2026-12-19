---
status: pending
tags: []
subject: Pharmacology
topic: Hormones Affecting Calcium Balance
up: 335
---

# Cinacalcet

### Mechanism of Action
*   Cinacalcet is a calcimimetic agent that functions as a positive allosteric modulator (PAM) of the calcium-sensing receptor (CaSR).
*   It binds allosterically to the CaSR located on the chief cells of the [[parathyroid gland]], enhancing the receptor's sensitivity to circulating extracellular calcium.
*   This heightened sensitivity tricks the gland into perceiving higher calcium levels than actually exist, which directly suppresses the secretion of [[Parathyroid Hormone]] (PTH).
*   The reduction in PTH ultimately leads to a decrease in serum calcium levels.

> [!warning] Diagram Alert
> flowchart showing cinacalcet binding to the calcium sensing receptor on parathyroid chief cells leading to decreased parathyroid hormone secretion and reduced serum calcium levels

### Pharmacokinetics
Cinacalcet possesses specific pharmacokinetic traits important for clinical dosing and drug interaction considerations:

| Pharmacokinetic Parameter | Description |
| :--- | :--- |
| **Absorption** | Administered orally. Absolute bioavailability is relatively low at approximately 20%. |
| **Distribution** | Highly bound to [[plasma proteins]] (93–97%). |
| **Metabolism** | It is a chiral molecule; the R-enantiomer is the active and more potent form. Extensively metabolized in the liver primarily by CYP3A4, CYP2D6, and CYP1A2 enzymes. |
| **Half-Life** | Exhibits a long elimination half-life of approximately 34 ± 9 hours. |

### Clinical Indications
Cinacalcet is primarily used for conditions where excessive PTH leads to dangerous calcium imbalances:
*   **[[Secondary hyperparathyroidism]]:** Indicated in adults with [[chronic kidney disease]] (CKD) who are currently undergoing [[dialysis]]. 
*   **[[Parathyroid Gland - Surgical procedures of parathyroid gland and complications#Parathyroid Carcinoma|Parathyroid carcinoma]]:** Used to manage severe [[hypercalcemia]] in patients with parathyroid cancer, especially inoperable cases.
*   **[[Hyperparathyroidism#Primary Hyperparathyroidism|Primary hyperparathyroidism]]:** Used to treat severe hypercalcemia in patients for whom surgical removal of the parathyroid gland (parathyroidectomy) is not a viable option.

### Dosage and Administration
*   **Initial Dose:** Typically started at 30 mg twice daily (BD).
*   **Administration:** Should be taken orally with meals to maximize absorption and gastrointestinal tolerability.
*   **Titration:** Depending on the patient's clinical response and target serum calcium levels, the dose can be progressively increased to 60 mg BD or up to 90 mg BD if needed.

### Adverse Effects & Precautions
*   **Hypocalcaemia:** Because the primary therapeutic goal is lowering plasma calcium, there is a significant inherent risk of over-correction leading to symptomatic hypocalcemia. 
*   **Monitoring Requirement:** Doses must be adjusted carefully, and routine monitoring of serum calcium levels is mandatory during treatment initiation and dose adjustments.
*   **Drug Interactions:** Due to its reliance on multiple cytochrome P450 enzymes for clearance, co-administration with strong inhibitors or inducers of CYP3A4, CYP2D6, and CYP1A2 requires close monitoring.

### Mnemonic
To easily recall the core pharmacological profile of Cinacalcet, use the mnemonic **CINA-CALCET**:

*   **C** - **C**alcium-sensing receptor agonist (calcimimetic agent)
*   **I** - **I**nhibits Parathyroid Hormone (PTH) release
*   **N** - **N**ephropathy application (Secondary hyperparathyroidism in chronic kidney disease)
*   **A** - **A**dminister with meals
*   **C** - **C**arcinoma of the parathyroid (used for hypercalcemia in inoperable cases)
*   **A** - **A**llosteric modulator (Positive)
*   **L** - **L**iver metabolism via CYP3A4, CYP2D6, and CYP1A2
*   **C** - **C**alcium levels drop (Monitor carefully for Hypocalcaemia)
*   **E** - **E**nantiomer R is the active functional form
*   **T** - **T**hirty mg BD is the standard starting dose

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
