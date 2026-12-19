---
status: pending
tags: []
subject: Community medicine
topic: Health Information And Basic Medical Statistics
up: 562
---

# Normal distribution

### **Normal Distribution (Gaussian Distribution)**

**Normal distribution** (also known as the *Gaussian* or *Standard distribution*) is the most important continuous probability distribution in biostatistics. It describes how the frequencies of measurements of a biological characteristic (e.g., height, blood pressure) naturally cluster around a central mean value, with fewer observations tapering off symmetrically toward the extremes.

#### **Characteristics of a Normal Curve**
A normal curve is obtained when the number of observations is extremely large and the class intervals are very small. 

1. **Shape**: It is perfectly smooth, **bell-shaped**, and *bilaterally symmetrical*.
2. **Central Tendency**: The **Mean, Median, and Mode all coincide** perfectly at the center of the distribution.
3. **Asymptotic Tails**: The two ends (tails) of the curve extend to infinity in both directions and *never touch the baseline*.
4. **Total Area**: The total area under the curve (AUC) is exactly **1 (or 100%)**.
5. **Points of Inflection**: The central portion of the curve is convex. At the specific points where the curve changes from convexity to concavity (points of inflection), a perpendicular line dropped to the baseline will always fall at exactly **1 Standard Deviation (SD)** from the mean.

> [!warning] Diagram Alert
> A standard bell-shaped Normal Distribution Curve showing the Mean=Median=Mode at the center, with vertical lines demarcating the areas for ±1 SD (68%), ±2 SD (95%), and ±3 SD (99.7%)

#### **Area Under the Curve (The Empirical Rule)**
The proportional area enclosed between the mean and multiples of the Standard Deviation (SD or $\sigma$) remains constant and dictates the probability of observing a certain value. 

| Standard Deviation Limits | Exact Area Covered | Approximate Area | Interpretation |
| :--- | :--- | :--- | :--- |
| **Mean $\pm$ 1 SD** ($\mu \pm 1\sigma$) | 68.27% | **~68%** | Captures the bulk of the population. |
| **Mean $\pm$ 2 SD** ($\mu \pm 2\sigma$) | 95.45% | **~95%** | Represents the universally accepted **"Normal Range"**. |
| **Mean $\pm$ 3 SD** ($\mu \pm 3\sigma$) | 99.73% | **~99.7%** | Covers almost the entire biological range. |

*Note: Observations falling beyond $\pm 2$ SD are rare (occurring <5 times in 100), and values beyond $\pm 3$ SD are extremely rare (0.27%).*

---

#### **Standard Normal Curve & Z-Score**
To easily estimate the area under any normal curve (since every dataset has a different mean and SD), statisticians use the **Standard Normal Curve**. 
*   In this standardized curve, the **Mean = 0** and **Standard Deviation = 1**.

**Standard Normal Deviate (Z-Score):**
The Z-score specifies exactly how many standard deviations a particular observation lies above or below the mean. 
*   **Formula:** **$Z = \frac{X - \bar{X}}{\sigma}$** 
    *(Where X = Individual value, $\bar{X}$ = Mean of the sample, $\sigma$ = Standard deviation)*.
*   A Z-score of +2.0 means the observation is exactly 2 SDs *above* the mean. Any value $\ge$ 2 SDs away is considered too far to be statistically "normal".

---

#### **Mnemonic to Remember Normal Distribution**
Remember that a Normal Curve is mathematically **B-SMART**:
*   **B** – **B**ell-shaped
*   **S** – **S**ymmetrical bilaterally
*   **M** – **M**ean = **M**edian = **M**ode
*   **A** – **A**symptotic (tails never touch the bottom)
*   **R** – **R**ule of 68-95-99.7
*   **T** – **T**otal area under curve is 1

---

#### **Clinical Relevance & Public Health Application**
*   **Defining Normalcy:** In clinical medicine, physiological variables like pulse rate, birth weight, and blood pressure naturally exhibit biological variation. A single elevated reading cannot inherently be declared "pathological". The normal distribution helps establish critical limits. 
*   **Disease Cut-offs:** The clinical "normal range" is defined as Mean $\pm$ 2 SD (capturing 95% of healthy individuals). If a patient's systolic blood pressure falls beyond the upper 95% confidence limit (i.e., $>$ Mean + 2 SD), the chance of that reading belonging to a healthy individual is $<2.5\%$. This statistically justifies a diagnosis of hypertension.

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
