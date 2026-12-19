---
status: pending
tags: []
subject: Community medicine
topic: Health Information And Basic Medical Statistics
up: 577
---

# Compare and contrast meaning of ‘p’ value and

### **The 'p' Value**

**Definition:** The *p*-value is defined as the probability of observing a particular sample result, or a more extreme result, due to sampling variation alone, assuming the <u>null hypothesis</u> is true. 

1. **Purpose:** It evaluates whether an association or difference is likely to have occurred by chance, testing statistical significance.
2. **Interpretation:** It ranges from 0 to 1. A common threshold is set at 0.05. If *p* < 0.05, the result is considered *statistically significant*, meaning there is less than a 5% chance that the observed difference is due to chance alone, and the null hypothesis is rejected.
3. **Limitation:** The *p*-value provides no direct information regarding the *possible size* (magnitude) of the association or effect. It only provides a binary "yes or no" regarding statistical significance, and large sample sizes can yield tiny *p*-values even for clinically irrelevant effects.

### **Confidence Interval (CI)**

**Definition:** A Confidence Interval (CI) gives an estimated range of plausible values for a characteristic in the underlying population. 

1. **Concept:** If a particular experiment were repeated an infinite number of times, and a 95% confidence interval was constructed for each, then 95% of these intervals would contain the true population value.
2. **Purpose:** It estimates the magnitude of the effect and the <u>precision</u> of the study. 
3. **Interpretation:** We can be "95% confident" that the true relative risk, mean difference, or proportion in the underlying population lies within this range. 
4. **Impact of Sample Size:** A larger sample size and smaller standard deviation (SD) will generate a <u>narrower CI</u>. A narrow CI is always preferable because it indicates higher precision regarding where the true population mean lies.

### **Comparison: 'p' Value vs. Confidence Interval**

| Feature | 'p' Value | Confidence Interval (CI) |
| :--- | :--- | :--- |
| **Core Meaning** | Probability of obtaining the result by chance alone if the null hypothesis is true. | A range of values likely to contain the true population parameter. |
| **What it Tells Us** | Assesses statistical significance (A binary Yes/No outcome). | Assesses magnitude, direction, and precision of the effect. |
| **Clinical Usefulness**| Limited; does not show if the effect is clinically meaningful or relevant. | Highly useful; shows the upper and lower limits of actual clinical benefit or harm. |
| **Values** | Displayed as a single probability score ranging from 0 to 1. | Displayed as a range (e.g., 0.65 – 0.98) bounded by lower and upper limits. |
| **Sample Size Effect**| Large samples can yield significant *p*-values even for meaningless, tiny effects. | Large samples yield a <u>narrower CI</u>, displaying higher certainty and precision. |

### **Relationship Between the Two**

*   **Complementary Information:** They provide complementary information about a population. 
*   **Null Value Exclusion:** If a 95% CI *excludes* the null value (e.g., 1.0 for a relative risk or odds ratio, or 0 for a mean difference), then the *p*-value is automatically < 0.05, indicating that the result is statistically significant. 

### **Clinical Relevance**

Imagine a large randomized clinical trial comparing a new antihypertensive medication to a standard one. The study detects a 0.03 mmHg drop in end-of-study systolic blood pressure between the two drugs with a *p*-value of 0.01 and a 95% CI of +0.01 to +0.05 mmHg. 

*   **Statistical vs. Clinical Significance:** The *p*-value (0.01) is statistically significant, proving the new drug technically works better. However, the CI reveals that the *maximum* possible blood pressure drop in the population is only 0.05 mmHg. This effect is <u>clinically inconsequential</u> and would never justify changing medical practice. This clearly demonstrates why CI is vastly superior to the *p*-value for making clinical decisions. 

> [!warning] Diagram Alert
> A side-by-side visual comparison flowchart showing how a P-value gives a simple binary "Significant/Not Significant" decision while a Confidence Interval graph shows a plotted range of effect size with a line either crossing or avoiding the null value line.

### **Mnemonic**

**P**igs **P**anic over **S**tatistics, **C**ows **I**nvestigate **M**eaty **P**ortions!

*   **P**-value = **P**robability & **S**tatistical significance (Did the result happen by chance alone?)
*   **C**onfidence **I**nterval = **M**agnitude & **P**recision (How big and reliable is the "meaty portion" or clinical effect?)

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
