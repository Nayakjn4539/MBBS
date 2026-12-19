---
status: pending
tags: []
subject: Physiology
topic: Hormone Physiology
up: 816
---

# Radioimmunoassay

### Radioimmunoassay (RIA)

**Definition and Purpose**
Radioimmunoassay is a highly sensitive competitive binding assay used to measure minute concentrations of substances such as [[Functional Organization Of The Human Body And Control Of Internal Environment\|hormones]], [[Protein|proteins]], drugs, and [[vitamins]] in body fluids (e.g., plasma, urine, and [[cerebrospinal fluid]]). 

**Core Principle**
The technique is fundamentally based on the theory of **competitive binding**. A radioactively labeled Functional Organization Of The Human Body And Control Of Internal Environment competes with an unlabeled hormone (from the patient's sample) for a limited number of binding sites on a specific [[antibody]]. 

**Key Components**
1. **Antibody (Ab):** A laboratory-produced protein highly specific to the target hormone being measured.
2. **Labeled Hormone (Hr):** A purified standard hormone tagged with a radioactive isotope.
3. **Unlabeled Hormone:** The natural hormone present in the patient's fluid sample.

**Mechanism and Procedure**
The procedure follows a precise sequence to quantify the hormone concentration:
1. **Preparation:** An antibody highly specific to the target hormone to be measured is produced.
2. **Mixing:** A fixed, small quantity of this antibody is mixed simultaneously with the patient's fluid sample (containing the unknown amount of natural hormone) and a known amount of the radioactively tagged hormone.
3. **The Competition (Crucial Condition):** A specific condition must be met for the assay to work: the amount of antibody added must be intentionally *too little* to completely bind all the hormone present (both labeled and unlabeled). This forces the tagged and untagged hormones to compete for the limited antibody binding sites.
4. **Binding Dynamics:** During the competition, the quantity of the radioactive hormone that successfully binds to the antibody is *inversely proportional* to the concentration of the natural hormone in the patient's fluid. (If the patient has a high concentration of natural hormone, it will outcompete the radioactive hormone, resulting in less radioactive hormone binding to the antibody).
5. **Quantification via Standard Curve:** To translate the radioactive counts into a measurable concentration, the exact same procedure is performed using known "standard" solutions of untagged hormone at several concentration levels. 
6. **Plotting and Comparison:** A **standard curve** is plotted. The radioactive counts from the patient's "unknown" sample are compared against this standard curve to determine the exact hormone concentration.

> [!warning] Diagram Alert
> standard curve for radioimmunoassay showing radioactive counts on the y axis and unlabeled hormone concentration on the x axis

*Mnemonic for RIA Steps:* **A**ll **R**adioactive **C**ompetitors **S**eek **C**ontrol
*   **A**ntibody production
*   **R**adioactive hormone mixed in
*   **C**ompetition for limited sites
*   **S**tandard **C**urve plotting

**Comparison of RIA Constituents**

| Component | Source | Characteristics | Goal |
| :--- | :--- | :--- | :--- |
| **Unlabeled Hormone** | Patient's body fluid | Unknown concentration, natural state | To be accurately measured |
| **Labeled Hormone** | Laboratory standard | Known concentration, radioactively tagged | To act as a measurable tracer |
| **Specific Antibody** | Laboratory | Limited quantity | Binds both hormone types competitively |

**Clinical Significance**
*   **Extreme Sensitivity:** Radioimmunoassay is capable of detecting as little as billionths or even trillionths of a gram of a hormone.
*   **Accuracy:** It can determine the hormone concentration within a very small error margin of 10% to 15%.
*   **Applications:** Routinely used in clinical endocrinology to assess endocrine gland function, diagnose hormonal deficiencies or excesses, and monitor therapeutic drug levels.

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
