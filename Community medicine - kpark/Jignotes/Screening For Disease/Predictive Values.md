---
status: pending
tags: []
subject: Community medicine - kpark
topic: Screening For Disease
up: 35
---
# Predictive Values
### Predictive Values (PPV and NPV)
**Predictive values** reflect the diagnostic power of a test. Unlike sensitivity and specificity, which describe the test's intrinsic characteristics, predictive values describe the **probability of having (or not having) the disease** given a specific test result. They are heavily dependent on the disease prevalence in the population.

> [!warning] Diagram Alert
> 2x2 contingency table showing Disease Status (Present/Absent) in columns and Test Result (Positive/Negative) in rows, labeling a(TP), b(FP), c(FN), d(TN)

#### The 2x2 Contingency Table
To calculate predictive values, data is organized as follows:

| **Test Result** | **Disease Present** | **Disease Absent** | **Total** |
| :--- | :--- | :--- | :--- |
| **Positive (+)** | True Positive (**a**) | False Positive (**b**) | **a + b** (Total Test Positives) |
| **Negative (-)** | False Negative (**c**) | True Negative (**d**) | **c + d** (Total Test Negatives) |
| **Total** | **a + c** (Total Diseased) | **b + d** (Total Healthy) | **N** (Total Population) |

---

### 1. Positive Predictive Value (PPV)

*   **Definition:** The ability of a screening test to identify correctly all those who **actually have the disease**, out of all those who test positive.
*   **Clinical Question:** "Doctor, my test is positive. What are the chances I actually have the disease?".
*   **Formula:**
    $$PPV = \frac{\text{True Positives } (a)}{\text{Total Test Positives } (a + b)} \times 100$$
    *   Also expressed as: $\frac{TP}{TP + FP} \times 100$.
*   **Significance:** It represents the **post-test probability** of the disease given a positive result.
*   **Layman:** Possibility of actually having the disease out of total tested positive

### 2. Negative Predictive Value (NPV)

*   **Definition:** The ability of a screening test to identify correctly all those who **do not have the disease**, out of all those who test negative.
*   **Clinical Question:** "Doctor, my test is negative. How sure can we be that I am healthy?".
*   **Formula:**
    $$NPV = \frac{\text{True Negatives } (d)}{\text{Total Test Negatives } (c + d)} \times 100$$
    *   Also expressed as: $\frac{TN}{TN + FN} \times 100$.
*   **Significance:** It provides the probability of being disease-free given a negative result.
*   **Layman:** Possibility of not having disease out of all tested negative

---
### The "Golden Rule": Dependence on Prevalence
Unlike Sensitivity and Specificity (which are fixed properties of a test), **Predictive Values vary according to the prevalence** (pre-test probability) of the disease in the population tested.

> [!warning] Diagram Alert
> Graph showing the relationship between Prevalence (x-axis) and Predictive Values (y-axis). PPV curve rises with prevalence; NPV curve falls with prevalence
```mermaid
%%{init: {"theme": "dark", "themeVariables": {"xyChart": {"plotColorPalette": "#4CAF50, #F44336"}}}}%%
xychart-beta
    title "Prevalence vs Predictive Values: PPV (Green) & NPV (Red)"
    x-axis "Prevalence (%)" ["0", "10", "20", "30", "40", "50", "60", "70", "80", "90", "100"]
    y-axis "Predictive Value" 0.0 --> 1.0
    line [0.00, 0.50, 0.69, 0.79, 0.85, 0.90, 0.93, 0.95, 0.97, 0.98, 1.00]
    line [1.00, 0.98, 0.97, 0.95, 0.93, 0.90, 0.85, 0.79, 0.69, 0.50, 0.00]
```
#### Relationship Dynamics
1.  **PPV and Prevalence:** Directly Proportional.
    *   As prevalence **increases**, the **PPV increases**.
    *   PPV is dependent on
	      - Sensitivity(S<sub>n</sub>)
	      - Specificity(S<sub>p</sub>)
	      - Prevalence (==largest effect on PPV==) #pg
    *   **Clinical Relevance:** If you use a very good test (High Sensitivity/Specificity) on a **low prevalence** population (e.g., mass screening of general population for a rare cancer), the PPV will be **LOW**. This results in a high number of **False Positives**.
2.  **NPV and Prevalence:** Inversely Proportional.
    *   As prevalence **increases**, the **NPV decreases**.
    *   **Clinical Relevance:** In a high-risk setting (high prevalence), a negative test is less reassuring than in a low-risk setting because the chance of a **False Negative** is statistically higher.

#### Bayes' Theorem
This theorem mathematically relates predictive values to sensitivity, specificity, and prevalence:

$$PPV = \frac{\text{Sensitivity} \times \text{Prevalence}}{(\text{Sensitivity} \times \text{Prevalence}) + ((1 - \text{Specificity}) \times (1 - \text{Prevalence}))}$$
$$NPV = \frac{\text{Specificity} \times \text(1 - \text{Prevalence})} {\text{Specificity} \times \text(1 - \text{Prevalence}) + (1 - \text{Sensitivity}) \times \text{Prevalence}}$$
---
### Differences: Reliability vs. Validity vs. Predictive Value

| Parameter | Focus | Dependency |
| :--- | :--- | :--- |
| **[[Sensitivity and Specificity\|Sensitivity]] / Specificity** | **Validity (Accuracy)**. How well the test picks up disease/health. | **Fixed**. Stable properties of the test kit/method. |
| **Reliability (Precision)** | **Reproducibility**. Getting the same result on repeat testing. | Dependent on observer variation and technical errors. |
| **Predictive Values (PPV/NPV)** | **Diagnostic Power**. Usefulness in clinical decision making. | **Variable**. Highly dependent on **Disease Prevalence**. |

---
### Clinical Application Example
**Scenario:** A test has 90% Sensitivity and 90% Specificity.
*   **High Risk Setting (Prevalence 40%):** A patient presents with a breast lump (Diagnostic test).
    *   **PPV = 86%**. A positive result strongly suggests cancer.
*   **Low Risk Setting (Prevalence 1%):** Asymptomatic women screened (Screening test).
    *   **PPV = 8.3%**. A positive result is more likely to be a **False Positive** than cancer.

**Take Home Message:** A positive result in a screening program (low prevalence) is *not* a final diagnosis; it usually requires a confirmatory diagnostic test because of the lower PPV.

---

### Mnemonics

*   **PPV loves P:** **P**ositive Predictive Value moves **P**arallel to **P**revalence. (Prevalence $\uparrow$ = PPV $\uparrow$).
*   **NPV hates P:** **N**egative Predictive Value is **N**ot friendly with Prevalence. (Prevalence $\uparrow$ = NPV $\downarrow$).
*   **P**PV uses **P**ositive results as the denominator (a+b).
*   **N**PV uses **N**egative results as the denominator (c+d).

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
