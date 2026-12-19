---
status: pending
tags: []
subject: Community medicine
topic: Screening For Disease
up: 107
---

# Sensitivity and Specificity

### **Validity of a Screening Test**
Validity refers to the extent to which a test accurately measures what it purports to measure. In screening, validity expresses the ability of a test to accurately separate or distinguish those who truly have the disease from those who do not. 

Validity has two primary components: **Sensitivity** and **Specificity**.

### **The 2x2 Contingency Table**
To calculate sensitivity and specificity, the results of a screening test are always plotted against the true disease status (often determined by a gold-standard diagnostic test) in a classic 2x2 table. 

| Screening Test Result | Disease Present (Sick) | Disease Absent (Healthy) | Total |
| :--- | :--- | :--- | :--- |
| **Positive** | **a** (True-Positive, TP) | **b** (False-Positive, FP) | a + b |
| **Negative** | **c** (False-Negative, FN) | **d** (True-Negative, TN) | c + d |
| **Total** | a + c | b + d | a + b + c + d |

*   **True Positives (a):** People who *have* the disease and test *positive*.
*   **True Negatives (d):** People who *do not have* the disease and test *negative*.
*   **False Positives (b):** People who *do not have* the disease but erroneously test *positive*.
*   **False Negatives (c):** People who *have* the disease but erroneously test *negative*.

---

### **1. Sensitivity**
*   **Definition:** The ability of a screening test to identify correctly all those who *have* the disease. It reflects the "true-positive" rate.
*   **Formula:** 
    $$\frac{a}{(a + c)} \times 100$$  OR  $$\frac{True Positives (TP)}{True Positives (TP) + False Negatives (FN)} \times 100$$
*   **Interpretation:** A 90% sensitivity means that out of 100 diseased people, 90 will be correctly identified as positive, while 10 will be missed (False Negatives). 
*   **Key Trait:** A highly sensitive screening test has very few false negatives. It ensures that cases do not escape detection.

### **2. Specificity**
*   **Definition:** The ability of a test to identify correctly those who *do not have* the disease. It reflects the "true-negative" rate.
*   **Formula:** 
    $$\frac{d}{(b + d)} \times 100$$  OR  $$\frac{True Negatives (TN)}{False Positives (FP) + True Negatives (TN)} \times 100$$
*   **Interpretation:** A 90% specificity means that out of 100 healthy people, 90 will be correctly identified as negative, while 10 will be wrongly classified as having the disease (False Positives).
*   **Key Trait:** A highly specific screening test has very few false positives. It ensures that healthy people are not burdened with unnecessary diagnostic workups.

---

### **Mnemonics for Exams**
*   **SnNout & SpPin:** 
    *   **S**n**Nout**: A highly **S**e**n**sitive test, when **N**egative, rules **OUT** the disease.
    *   **S**p**Pin**: A highly **Sp**ecific test, when **P**ositive, rules **IN** the disease.
*   *Funny Mnemonic for Formulas:* 
    *   **S**en**SICK**tivity = Focuses on the **SICK** column (a and c).
    *   **S**peci**FIT**city = Focuses on the **FIT** (healthy) column (b and d).

---

### **The Inverse Relationship: The Problem of the Borderline**
Sensitivity and specificity are *inversely related*. For continuous variables (like blood pressure or blood sugar), there is overlapping of distributions between "normal" and "diseased" persons, making it impossible to separate everyone correctly. 

*   **Lowering the cut-off point** (e.g., declaring diabetes at a blood sugar of >120 mg/dl instead of >180 mg/dl): 
    *   *Increases Sensitivity* (misses fewer cases).
    *   *Decreases Specificity* (yields more false positives).
*   **Raising the cut-off point** (e.g., declaring diabetes at >180 mg/dl):
    *   *Increases Specificity* (reduces false positives).
    *   *Decreases Sensitivity* (yields more false negatives).

> [!warning] Diagram Alert
> Two overlapping bell-shaped curves representing normal and diseased populations. A vertical line intersects them acting as the diagnostic cut-off point. Shaded overlapping regions highlight False Positives and False Negatives, demonstrating how shifting the vertical line left or right trades Sensitivity for Specificity.

---

### **Clinical Relevance & Application**

1.  **When to maximize Sensitivity:**
    *   For diseases that are very **lethal** (e.g., breast cancer, cervical cancer) where early detection markedly improves prognosis. 
    *   Here, a few false-positives are tolerable, but false-negatives are dangerous because the patient might delay life-saving treatment. 
    *   Generally used for the *initial screening test* to cast a wide net.

2.  **When to maximize Specificity:**
    *   For prevalent diseases where treatment doesn't drastically alter the outcome, or when the treatment itself is dangerous.
    *   When the health system would be severely overburdened by investigating too many false-positives. 
    *   Generally used for the *diagnostic or confirmatory test* to definitively rule-in the disease.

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
