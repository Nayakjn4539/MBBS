---
status: pending
tags: []
subject:
topic:
up: 215
Date: 2026-05-03
Time: 21:03
video link:
---
# Statistical Power
Statistical power represents the ability of a study to detect a pre-specified difference or association in the underlying population, assuming that such a difference truly exists. Specifically, statistical power is defined as the probability that a particular study will *not* make a Type II error (a false negative). 

In biostatistics, power serves as a numeric representation of a statistical test's "sensitivity"—meaning it measures the test's ability to successfully demonstrate an association when one is actually present in reality. 

Mathematically, it is expressed using the following formula:
$$ \text{Power} = 1 - \beta $$
where $\beta$ represents the probability of committing a Type II error. 

**How Statistical Power Functions**
The statistical power of a study does not exist in isolation; it is a function of four major characteristics. Manipulating any of these variables will directly impact the power of your statistical test:

*   **Sample Size ($N$):** Statistical power increases as the sample size increases. A larger sample size provides a more representative picture of the underlying population, reducing the standard error. This makes it considerably more likely for the study to detect a statistically significant result if the effect is truly present.
*   **Effect Size ($\mu$):** Power increases dramatically when the true magnitude of the effect or association in the population is large. For example, a small study may have adequate power to detect a massive 50% improvement in survival from a breakthrough cancer drug. Conversely, detecting a very subtle difference between two similar medications requires an extremely large sample size to achieve the same power.
*   **Variability ($\sigma$):** Power increases with decreasing variability of the outcome characteristic. If the data points for a measured outcome are tightly grouped together (indicating a low standard deviation), the study will have greater statistical power than if the data points are widely spread out and heterogeneous.
*   **Significance Level ($\alpha$):** The significance level is the $P$-value threshold used to define statistical significance (typically set at $0.05$). If the significance level is increased (e.g., to $>0.05$), it becomes easier to detect a "statistically significant" result, thereby increasing study power. Conversely, setting a more stringent threshold (e.g., $<0.05$ to correct for multiple comparisons) makes it harder to declare significance, which decreases power. 

**What is Statistical Power Used For?**
*   **Calculating Sample Size:** The most common practical application of statistical power is calculating the required sample size *before* a study is conducted. Researchers pre-specify a "clinically important" difference they want to detect and calculate how many participants are needed to achieve a specific power (usually 80% or 90%) to detect that difference. 
*   **Minimizing False Negatives:** Inadequate study power is the primary reason why studies make Type II errors. By designing a study with high power, researchers ensure they do not miss potentially important medical associations simply due to chance or an insufficient number of participants.
*   **Interpreting Non-Significant Results:** Power helps researchers understand the weight of a negative finding. For example, if a trial had 80% power to detect a difference between two blood pressure medications, a non-significant result means there is still a 20% chance that the study missed a true difference (a Type II error). 

**Types of Statistical Errors Related to [[Errors in P-Value|Power]]** 
To fully grasp statistical power, one must understand the two types of errors it seeks to balance during hypothesis testing:

*   **Type I Error ($\alpha$):** This occurs when a hypothesis test declares a study result to be statistically significant, yet the null hypothesis is actually true. In other words, the study concludes there is a difference or an effect when, in reality, there is no actual difference in the population. The probability of making this error is the $P$-value threshold ($\alpha$).
*   **Type II Error ($\beta$):** This occurs when a hypothesis test declares a study result to be statistically non-significant, yet a true difference or association actually exists in the population. This error results in missing potentially important associations due to chance or an underpowered study. Power is the direct mathematical complement to this type of error ($1 - \beta$).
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
