---
status: pending
tags: []
subject: Community medicine - kpark
topic: Screening For Disease
up: 34
---
# Sensitivity and Specificity

[[Sensitivity and Specificity|Sensitivity]] and Specificity are inherent properties of a screening test that determine its **Validity** (Accuracy). They measure the ability of a test to distinguish between those who have the disease and those who do not.

#### 1. The 2x2 Contingency Table
To calculate these values, we use a standard 2x2 table comparing the Screening Test results against a **Gold Standard** (Diagnostic Test).

| **Test Result** | **Disease Present** | **Disease Absent** | **Total** |
| :--- | :---: | :---: | :---: |
| **Positive** | **a** (True Positive) | **b** (False Positive) | $a + b$ |
| **Negative** | **c** (False Negative) | **d** (True Negative) | $c + d$ |
| **Total** | $a + c$ (Total Diseased) | $b + d$ (Total Healthy) | $N$ |

---

#### 2. Sensitivity (True Positive Rate)
**Definition:** The ability of a test to identify correctly all those who **have** the disease. It is the probability of a positive test in people with the disease.

*   **Formula:**
    $$Sensitivity = \frac{\text{True Positives (a)}}{\text{Total Diseased (a + c)}} \times 100$$

*   **Interpretation:**
    *   A 90% sensitivity means the test picks up 90% of diseased people.
    *   The remaining 10% are **False Negatives** (Missed cases).
    *   High sensitivity = Low False Negative Rate.

*   **Clinical Relevance:**
    *   Used for **Screening**.
    *   Essential for diseases where early detection is critical (e.g., [[Phenylketonuria]], [[Physiology/Jignotes/Thyroid Gland/Hypothyroidism]]).
    *   Required for diseases that are fatal if missed (e.g., [[HIV  AIDS|HIV]]).
    *   **Statistical Link:** Power of a test = Sensitivity ($1 - \beta$).
---

#### 3. Specificity (True Negative Rate)
**Definition:** The ability of a test to identify correctly all those who **do not** have the disease. It is the probability of a negative test in people without the disease.

*   **Formula:**
    $$Specificity = \frac{\text{True Negatives (d)}}{\text{Total Healthy (b + d)}} \times 100$$

*   **Interpretation:**
    *   A 90% specificity means the test correctly identifies 90% of healthy people as negative.
    *   The remaining 10% are **False Positives** (Healthy people wrongly labeled as sick).
    *   High specificity = Low False Positive Rate.

*   **Clinical Relevance:**
    *   Used for **Confirmation/Diagnosis**.
    *   Essential when the treatment is toxic, invasive, or expensive (e.g., [[Germ cell tumours of ovary#Chemotherapy|Chemotherapy]] for Cancer).
    *   High specificity avoids labeling healthy people as diseased (prevents stigmatization).
    *   **Statistical Link:** Type I Error ($\alpha$) = $1 - \text{Specificity}$.
---
#### 4. Relationship Between Sensitivity and Specificity
They are **inversely proportional**. You cannot increase one without decreasing the other (unless you change the test entirely).

*   **Cut-off Points:**
    *   **Lowering the cut-off** (making criteria "looser"): Increases Sensitivity (catches more cases) but decreases Specificity (more false positives).
    *   **Raising the cut-off** (making criteria "stricter"): Increases Specificity (fewer false positives) but decreases Sensitivity (misses more cases).

> [!warning] Diagram Alert
> Two overlapping bell curves representing 'Healthy' and 'Diseased' populations with a vertical line moving left or right to show changing cut-off points
```mermaid
%%{init: {
  "theme": "dark",
  "themeVariables": {
    "xyChart": {
      "plotColorPalette": "#4CAF50, #F44336, #FFEB3B"
    }
  }
} }%%
xychart-beta
    title "Screening Cut-offs: Healthy vs Diseased"
    x-axis "Test Values" ["60", "70", "80", "90", "100", "110 (Cut-off A)", "120 (Cut-off B)", "130 (Cut-off C)", "140", "150", "160", "170", "180"]
    y-axis "Population Density" 0.0 --> 1.0
    line [0.01, 0.05, 0.24, 0.54, 0.80, 0.54, 0.24, 0.05, 0.01, 0.00, 0.00, 0.00, 0.00]
    line [0.00, 0.00, 0.00, 0.00, 0.01, 0.05, 0.24, 0.54, 0.80, 0.54, 0.24, 0.05, 0.01]
    bar [0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.90, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00]
```
*   **ROC Curve (Receiver Operating Characteristic):**
    *   A graphical plot of **Sensitivity (y-axis)** vs **1 – Specificity (x-axis)**.
    *   Used to determine the optimal cut-off point.
    *   The larger the area under the curve (AUC), the better the test.

---
#### 5. Combination of Tests
Sometimes multiple tests are used to improve accuracy.

| Mode | Procedure | Effect on Sensitivity | Effect on Specificity | Example |
| :--- | :--- | :--- | :--- | :--- |
| **Series** | Test A is done; if positive, Test B is done. | **Decreases** | **Increases** | HIV Testing: [[Enzyme-Linked Immunosorbent Assay\|ELISA]] (Screening) followed by [[HIV  AIDS\|Western Blot]] (Confirmatory). |
| **Parallel**| Test A and Test B are done simultaneously. | **Increases** | **Decreases** | Rapid assessment in emergency triage. |

---
#### 6. Summary Comparison Table

| Feature | Sensitivity | Specificity |
| :--- | :--- | :--- |
| **Focus** | Diseased Population | Healthy Population |
| **Identifies** | True Positives | True Negatives |
| **Formula** | $TP / (TP + FN)$ | $TN / (TN + FP)$ |
| **Errors** | Relates to **False Negatives** | Relates to **False Positives** |
| **Utility** | Rule **OUT** disease (Screening) | Rule **IN** disease (Confirmation) |
| **Statistical** | Power ($1 - \beta$) | $1 - \alpha$ (Type I error) |,,,,,,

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
