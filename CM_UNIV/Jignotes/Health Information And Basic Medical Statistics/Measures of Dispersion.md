---
status: pending
tags: []
subject: Community medicine
topic: Health Information And Basic Medical Statistics
up: 567
---

# Measures of Dispersion

# Measures of Dispersion (Variability)

While averages (measures of central tendency like mean, median, and mode) provide a single central value for a dataset, they do not tell us how the individual observations are scattered around that center. **Measures of dispersion** (or variability) quantify this spread or scatter of data points. 

Understanding variability is essential because biological phenomena naturally vary (e.g., no two individuals have the exact same blood pressure or pulse rate).

### 🧠 Mnemonic to Remember Measures of Dispersion
Just remember: **"<u>R</u>adiologists <u>I</u>n <u>M</u>edicine <u>S</u>ee <u>C</u>learly"**
*   **<u>R</u>**ange
*   **<u>I</u>**nterquartile Range
*   **<u>M</u>**ean Deviation
*   **<u>S</u>**tandard Deviation
*   **<u>C</u>**oefficient of Variation

---

### 1. Range
The range is the simplest measure of dispersion. 
*   **Definition:** It is the difference between the highest and lowest figures in a given sample or series.
*   **Formula:** `Highest Value - Lowest Value` (or simply expressed as *Lowest to Highest*, e.g., 71 to 95).
*   **Drawback:** It is heavily influenced by extreme values (outliers) and completely ignores the distribution of all other observations lying between the two extremes.

### 2. Interquartile Range (IQR) & Semi-Interquartile Range
This measure focuses on the core of the dataset, eliminating the extremes.
*   **Definition:** The Interquartile Range represents the spread of the middle 50% of the observations.
*   **Formula:** `IQR = Q3 - Q1` (Where Q3 is the 3rd quartile/75th percentile, and Q1 is the 1st quartile/25th percentile).
*   **Semi-Interquartile Range:** Also known as quartile deviation, it is exactly half of the IQR: `(Q3 - Q1) / 2`.
*   **Significance:** It is the preferred measure of dispersion for **skewed (non-normal) distributions** and is always used alongside the *Median*.

> [!warning] Diagram Alert
> A Box and Whisker plot showing a rectangular box representing the Interquartile Range (Q1 to Q3), a line inside for the Median (Q2), and whiskers extending to the minimum and maximum values.

### 3. Mean Deviation (Average Deviation)
*   **Definition:** It is the average of the absolute deviations of individual values from the arithmetic mean. 
*   **Formula:** `MD = Σ|x - x̄| / n`
*   **Drawback:** While calculating, the plus (+) and minus (–) signs are completely ignored (using absolute values). Because it lacks mathematical validity, it is rarely used in modern medical statistics.

### 4. Standard Deviation (SD)
The Standard Deviation is the most frequently used, reliable, and mathematically sound measure of dispersion. 
*   **Definition:** It is defined as the **"Root-Mean-Square-Deviation"**. 
*   **Formula (for a sample):** `SD (s) = √ [ Σ(x - x̄)² / (n - 1) ]`
    *   *Note:* We divide by `n - 1` (degrees of freedom) for a sample to get an unbiased estimate. If calculating for the entire universe/population, we divide by `n`.
*   **Variance:** The square of the standard deviation ($SD^2$) is known as the **Variance**.
*   **Key Properties in a Normal (Gaussian) Distribution:**
    *   **Mean ± 1 SD** covers **68.27%** of all values.
    *   **Mean ± 2 SD** covers **95.45%** of all values (This defines the **Normal Range**).
    *   **Mean ± 3 SD** covers **99.73%** of all values.

> [!warning] Diagram Alert
> A Standard Normal Curve (Gaussian, bell-shaped curve) showing the mean at the center, with vertical lines marking ±1 SD (68.3%), ±2 SD (95.4%), and ±3 SD (99.7%) areas under the curve.

### 5. Coefficient of Variation (CV)
While SD measures absolute dispersion in the same units as the data, the Coefficient of Variation measures **relative dispersion**.
*   **Definition:** It is the Standard Deviation expressed as a percentage of the Mean.
*   **Formula:** `CV = (SD / Mean) × 100`
*   **Special Feature:** It is a **unit-free** measure.
*   **Major Uses:**
    1.  To compare the variability of *two different characteristics* in the same group (e.g., comparing height in cm vs. weight in kg in the same individuals).
    2.  To compare the variability of the *same characteristic* in two completely different groups (e.g., variability of blood pressure in young children vs. elderly adults).

---

### Summary Table: Comparing Measures of Dispersion

| Measure | Core Concept | Susceptibility to Outliers | Best Used For |
| :--- | :--- | :--- | :--- |
| **Range** | Highest minus lowest | **Extremely High** | Quick, rough estimates |
| **Interquartile Range** | Middle 50% of data | **Low** | Skewed distributions (with Median) |
| **Standard Deviation** | Root-mean-square deviation | **Moderate** | Normal distributions (with Mean) |
| **Coefficient of Variation** | SD as a % of Mean | **Moderate** | Comparing 2 different datasets/units |

---

### 🩺 Clinical Relevance in Community Medicine
*   **Defining "Normal" Biological Limits:** In healthy populations, parameters like fasting blood sugar, blood pressure, and pulse rate fluctuate naturally. Standard Deviation is used to establish the *95% Confidence Interval* (Mean ± 2 SD). A value outside this range (e.g., a highly elevated systolic BP) warrants clinical investigation as it has a <5% chance of being a normal biological variation.
*   **Z-Scores in Pediatrics:** A Z-score translates a child's anthropometric value into Standard Deviation units from the population mean. In malnutrition assessments (WHO Growth Charts), a weight-for-age or height-for-age of **< -2 SD** diagnoses *stunting* or *wasting*, while **< -3 SD** flags *severe acute malnutrition (SAM)*.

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
