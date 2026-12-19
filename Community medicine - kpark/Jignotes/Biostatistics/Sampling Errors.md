---
status: pending
tags: []
subject:
topic:
up: 209
Date: 2026-05-03
Time: 18:10
video link:
---
# Sampling Errors
In biostatistics, if you take repeated samples from the exact same population or universe, the statistical results (such as the mean or proportion) obtained from one sample will naturally differ to some extent from the results of another sample. This type of inherent variation from one sample to another is called a **sampling error** (or sampling variability). 

Sampling error occurs simply because data is being gathered from a *fraction* (a sample) of the population rather than from the entire population (a census). It represents a "divergence due to chance alone" of an observation on a sample from the true population value. 

**How Do Sampling Errors Function?**
Sampling error is a natural, chance, or biological variability that is inevitable in statistical studies. Because it is a random error, it leads to a lack of precision in measurements but **cannot be completely eliminated**. However, its magnitude can be predicted and controlled. 

The extent to which sampling error functions and affects your data depends on two primary factors:
*   **The size of the sample ($n$):** As the size of the sample increases, the sampling error automatically decreases. A larger sample is far more representative of the underlying population.
*   **The natural variability of the individual readings (Standard Deviation, $SD$):** If the individual readings within the population vary widely from one another, there will be more variability from one sample to another, leading to a higher sampling error.

**How are Sampling Errors Measured and Used?**
Sampling error is mathematically measured using a parameter known as the **Standard Error (SE)**. If the standard deviation ($SD$ or $\sigma$) of the sample is known, the standard error is calculated using the following formula:

$$SE = \frac{SD}{\sqrt{n}}$$
*(where $SD$ is the standard deviation and $n$ is the sample size).*

**Uses of measuring the sampling error (Standard Error):**
*   **Defining Confidence Limits:** It enables statisticians to judge whether the mean of a given sample falls within the acceptable confidence limits of the true population mean ($\mu$). For example, 95% of sample means will lie within the limits of $\mu \pm 1.96 SE$.
*   **Testing Significance:** It acts as a yardstick to determine if the difference observed between two sample means is due to natural sampling error (chance) or if it is a "real" difference caused by an external factor (e.g., a drug's effect).
*   **Calculating Sample Size:** By deciding on an allowable sampling error beforehand, researchers use SE formulas to determine the minimum sample size needed for valid conclusions. 

### Types of Errors in a Study
In biostatistical and epidemiological studies, errors or variabilities are broadly classified into **Sampling Errors** and **Non-Sampling Errors**.

**1. Sampling Errors**
These are errors strictly related to the act of sampling. They are divided into:
*   **Chance Variability (Random Error):** The natural biological variability that occurs purely by statistical chance. It is measured by the Standard Error and can be reduced by simply increasing the sample size ($n$).
*   **Sampling Defects or Errors of Bias (Selection Bias):** This occurs when a sample is drawn inappropriately, making it unrepresentative of the whole population. For example, drawing a sample exclusively from a hospital patient population and trying to extrapolate those findings to the general healthy community creates a severe sampling bias. Unlike chance variability, this cannot be fixed simply by increasing the sample size; it requires proper randomized sampling techniques.

**2. Non-Sampling Errors**
To fully understand sampling errors, they must be distinguished from non-sampling errors. Non-sampling errors arise from defects in the methods, materials, or procedures used in the experiment, rather than the sampling process itself. They include:
*   **Observer Error:** Can be subjective (e.g., an untrained investigator asking leading or embarrassing questions, altering the respondent's information) or objective (e.g., parallax error when reading a thermometer or faulty recording of blood pressure).
*   **Instrumental Error:** Arises from defective or inadequately calibrated tools, such as a faulty weighing machine or a blood pressure cuff of inappropriate size.
*   **Conceptual Errors & Incomplete Coverage:** Arising from misclassification, poor conceptual definitions of the study parameters, or failing to examine the subjects completely.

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
