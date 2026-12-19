---
status: pending
tags: []
subject:
topic:
up: 212
Date: 2026-05-03
Time: 19:24
video link:
---
# Confidence Intervals
A confidence interval (CI) is a statistical tool that reports an estimated range of plausible values for a characteristic in the underlying population based on sample data. Because human research studies rarely evaluate entire populations, researchers use samples to estimate population parameters. The confidence interval provides the range that is likely to contain the true population mean (or other parameters) as revealed by repeated sampling. 

*   **Confidence Limits:** The upper and lower boundaries that define the ends of the confidence interval are known as confidence limits.
*   **Confidence Level:** The degree of assurance that the interval contains the value of the parameter. It is expressed as $1 - \alpha$, where $\alpha$ is the maximum tolerable probability of a Type I error. 

## How Confidence Intervals Function
Confidence intervals function based on the known mathematical properties of sampling distributions. 

*   **The Concept of Repeated Sampling:** The fundamental idea is that if a particular experiment were repeated an infinite number of times, and a 95% confidence interval was constructed for each experiment, then 95% of these intervals would contain the true population value.
*   **Proper Interpretation:** It is technically incorrect to look at a single calculated 95% confidence interval and say, "There is a 95% chance that the true population mean is between these two numbers". Because the true population mean is an unknown constant, it is either entirely inside the interval or entirely outside of it. Instead, the correct interpretation is: "We are 95% confident that the true population mean falls within this interval" because the procedure used to create the interval will successfully capture the true mean 95% of the time.
*   **Factors Affecting Interval Width:** 
    *   **Sample Size ($N$):** A larger sample size generates a narrower, more precise confidence interval because larger samples are more representative of the underlying population. 
    *   **Variance ($\sigma^2$ or $SD$):** A smaller variance or standard deviation in the characteristic being measured yields a narrower confidence interval.

## Mathematical Formulation
The general formula for calculating a confidence interval for a sample mean involves the sample mean ($\bar{X}$), the critical value for the chosen confidence level ($Z$), and the standard error ($SE$). 

The formula is expressed as:
$$CI = \bar{X} \pm (Z \times SE)$$

Where the Standard Error ($SE$) is calculated using the Standard Deviation ($SD$) and the sample size ($n$):
$$SE = \frac{SD}{\sqrt{n}}$$

## Types of Confidence Intervals (Levels of Confidence)
The "types" of confidence intervals refer to the different confidence levels chosen by the researcher, which correlate with different $Z$-scores (critical values) from the standard normal distribution. It is important to note that there is no way to achieve 100% confidence. 

The most common types of confidence intervals include:
*   **90% Confidence Interval:** Uses a critical value of $Z_{90} = 1.645$.
*   **95% Confidence Interval:** The internationally acceptable and most commonly used confidence level. It uses a critical value of $Z_{95} = 1.96$. In practice, this is often estimated simply as the sample mean $\pm 2 SE$. 
*   **98% Confidence Interval:** Uses a critical value of $Z_{98} = 2.33$.
*   **99% Confidence Interval:** Uses a critical value of $Z_{99} = 2.575$ (or roughly $2.58$).

## Uses and Applications
Confidence intervals provide complementary information to p-values and are highly useful in biostatistics:
*   **Estimating Population Parameters:** They allow researchers to estimate the true location of a population mean, relative risk, or proportion from a single sample statistic. 
*   **Assessing Statistical Significance:** You can use a confidence interval to determine significance without looking at a p-value. For example, if a 95% confidence interval for a relative risk or odds ratio excludes the value $1.0$ (which represents no association), you can be 95% confident that a true association exists between the exposure and the outcome.
*   **Evaluating Precision:** A narrow confidence interval is always preferable as it tells the researcher more precisely what the population parameter might be. By analyzing the upper and lower limits, clinicians can appraise whether the magnitude of a treatment's effect is clinically relevant.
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
