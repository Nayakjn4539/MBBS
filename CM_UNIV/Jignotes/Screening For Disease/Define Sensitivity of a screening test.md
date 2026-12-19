---
status: pending
tags: []
subject: Community medicine
topic: Screening For Disease
up: 110
---

# Define Sensitivity of a screening test

### **Sensitivity of a Screening Test**

**Definition**
<u>*Sensitivity*</u> is defined as the ability of a screening or diagnostic test to correctly identify all individuals who *actually have the disease*. In other words, it is the probability of a positive test result in a person with the disease (the proportion of "True Positives"). 

The concept was introduced by Yerushalmy in the 1940s as a statistical index of a test's diagnostic accuracy. 

**Formula and Calculation**
To calculate sensitivity, we use a standard 2x2 contingency table comparing the screening test results against a gold-standard diagnostic tool.

| Screening Test Result | Disease Present | Disease Absent |
| :--- | :--- | :--- |
| **Positive** | True Positive (a) | False Positive (b) |
| **Negative** | False Negative (c) | True Negative (d) |
| **Total** | **a + c** | **b + d** |

**Sensitivity = $\frac{\text{True Positives (a)}}{\text{True Positives (a)} + \text{False Negatives (c)}} \times 100$**

*(Note: The denominator "a + c" simply represents the **Total Diseased Population**)*.

**Interpretation**
If a screening test for breast cancer has a sensitivity of 90%, it means that out of 100 women who truly have breast cancer, the test will correctly identify **90** of them as diseased (True Positives). The remaining **10** women will be wrongly told they do not have the disease (False Negatives).

**Clinical Relevance**
*   **When to use highly sensitive tests:** A highly sensitive test is chosen when detecting the disease is critical, such as for lethal but treatable conditions (e.g., cervical cancer, HIV, breast cancer). In these diseases, missing a case (a false negative) could lead to delayed treatment and poor prognosis, so a higher proportion of false positives is clinically tolerable just to ensure no true cases slip through the cracks.
*   **Inverse Relationship:** Sensitivity and specificity are inversely related. If you adjust the cut-off point of a test to increase its sensitivity, its specificity will naturally decrease (yielding more false positives).
*   **False Negatives:** The higher the sensitivity of a test, the fewer "false negative" results it produces. 

**Mnemonics to Remember**
*   **SnNOut**: A highly **S**e**n**sitive test, when **N**egative, rules **Out** the disease. *(Since highly sensitive tests rarely miss the disease, a negative result means you are almost certainly disease-free!)*
*   **Funny way to remember the formula:** *"Sensitivity is catching **T**he **P**enguins (True Positives) out of the entire flock, even the **F**lying **N**injas (False Negatives) that tried to escape!"* -> **TP / (TP + FN)**

> [!warning] Diagram Alert
> A flowchart or 2x2 contingency table showing the relationship between Screening Test Results (Positive/Negative) and Gold-Standard Disease Status (Present/Absent), highlighting the True Positive and False Negative cells used to calculate Sensitivity.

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
