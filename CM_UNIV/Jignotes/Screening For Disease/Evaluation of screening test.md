---
status: pending
tags: []
subject: Community medicine
topic: Screening For Disease
up: 106
---

# Evaluation of a Screening Test

The evaluation of a screening test is based on comparing its performance against a definitive diagnostic "gold standard". This determines the test's validity (accuracy), reliability (precision), and overall diagnostic power. 

To evaluate a screening test, we use a standard 2x2 contingency table that cross-tabulates the screening test results against the true disease status (confirmed by the gold standard).

### The 2x2 Contingency Table

| Screening Test Result | Disease Present (Gold Standard +) | Disease Absent (Gold Standard -) | Total |
| :--- | :--- | :--- | :--- |
| **Positive** | **a** (True Positive - TP) | **b** (False Positive - FP) | a + b |
| **Negative** | **c** (False Negative - FN) | **d** (True Negative - TN) | c + d |
| **Total** | a + c | b + d | a + b + c + d |

*Table Reference Data*

### 1. Measures of Validity
Validity expresses the ability of a test to accurately distinguish those who have the disease from those who do not. It consists of two main components:

*   **<u>Sensitivity (True Positive Rate)</u>**: The ability of a test to correctly identify all those who *have* the disease. 
    *   **Formula:** $TP / (TP + FN) \times 100$ OR $a / (a + c) \times 100$.
    *   *Clinical Relevance:* A highly sensitive test has very few false negatives. This is crucial for lethal diseases (like cervical or breast cancer) where missing a case could mean losing the window for life-saving treatment.
*   **<u>Specificity (True Negative Rate)</u>**: The ability of a test to correctly identify all those who *do not* have the disease.
    *   **Formula:** $TN / (TN + FP) \times 100$ OR $d / (b + d) \times 100$.
    *   *Clinical Relevance:* A highly specific test yields very few false positives. This is essential to prevent healthy individuals from undergoing expensive, invasive, or anxiety-inducing follow-up diagnostic procedures.

> **Mnemonic for Sensitivity and Specificity:**
> **SN-OUT** and **SP-IN**
> *   A highly **S**e**N**sitive test, when negative, rules **OUT** the disease (because false negatives are rare).
> *   A highly **SP**ecific test, when positive, rules **IN** the disease (because false positives are rare).

### 2. Diagnostic Power (Predictive Values)
While sensitivity and specificity are inherent properties of the test, predictive values reflect the diagnostic power in a real-world clinical setting and are highly dependent on the disease prevalence.

*   **<u>Positive Predictive Value (PPV)</u>**: The probability that a patient with a positive test result actually has the disease.
    *   **Formula:** $TP / (TP + FP) \times 100$ OR $a / (a + b) \times 100$.
    *   *Key Rule:* PPV is *directly proportional* to the prevalence of the disease. As disease prevalence increases, the PPV increases.
*   **<u>Negative Predictive Value (NPV)</u>**: The probability that a patient with a negative test result is truly free of the disease.
    *   **Formula:** $TN / (TN + FN) \times 100$ OR $d / (c + d) \times 100$.
    *   *Key Rule:* NPV is *inversely proportional* to the prevalence of the disease.

### 3. Advanced Evaluation Concepts

**Likelihood Ratios (LR)**
Likelihood ratios combine both sensitivity and specificity to estimate how much a test result will change the odds of having the disease.
*   **Positive Likelihood Ratio (LR+)**: Tells you how much the odds of disease increase when the test is positive. 
    *   Formula: $Sensitivity / (1 - Specificity)$.
*   **Negative Likelihood Ratio (LR-)**: Tells you how much the odds of disease decrease when the test is negative.
    *   Formula: $(1 - Sensitivity) / Specificity$.

**Receiver Operating Characteristic (ROC) Curve**
*   The ROC curve is a graphical representation drawn between **Sensitivity (True Positive Rate)** on the Y-axis and **1 - Specificity (False Positive Rate)** on the X-axis.
*   It illustrates the trade-off between sensitivity and specificity for continuous test variables (e.g., blood sugar levels).
*   The point on the curve closest to the upper-left corner represents the mathematically optimal cut-off value.
*   **C-Statistic:** The area under the ROC curve. A value >0.8 indicates a generally good overall predictive capacity.

> [!warning] Diagram Alert
> Line graph representing an ROC curve, plotting Sensitivity (True Positives) on the Y-axis against 1-Specificity (False Positives) on the X-axis. A diagonal line represents a completely uninformative test, while curves arching towards the top-left indicate varying degrees of test validity.

**Yield**
The "yield" represents the total amount of previously unrecognized disease that is diagnosed directly as a result of the screening program. It is dependent on the test's sensitivity and specificity, the prevalence of the disease, and the level of community participation.

### 4. Precision Versus Accuracy
When evaluating tests in Community Medicine, students must distinctly differentiate between a test's precision and its accuracy:

| Feature | Precision (Reliability) | Accuracy (Validity) |
| :--- | :--- | :--- |
| **Definition** | Repeatability, reliability, consistency, and reproducibility of a test. | Degree of closeness of a measured/calculated quantity to its actual/true value. |
| **Monitored via** | Range chart, R-chart. | Mean chart, Levy Jennings (LJ) chart. |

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
