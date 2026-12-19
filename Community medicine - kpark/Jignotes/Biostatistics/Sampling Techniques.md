---
status: pending
tags: []
subject:
topic:
up: 208
Date: 2026-04-28
Time: 23:31
video link:
---
# Sampling Techniques
In biostatistics, a **population** refers to an entire group of people, things, or measurements for which we have an interest at a particular time. Because a population can be infinite or extremely large, it is rarely possible to examine every single unit. 

**Sampling** is the process of selecting a **sample**—a subset or part of a population—generally selected to be representative of the entire population whose variables are under study. 

### What are they Used For?
Sampling is utilized because covering an entire population is costly, time-consuming, laborious, and practically impossible in most medical and epidemiological studies. 
The two main objectives of sampling are:
1. **Estimation:** To estimate population parameters (such as mean and proportion) from the sample statistics.
2. **Hypothesis Testing:** To test statistical hypotheses about the population from which the sample is drawn.

### How do they Function?
To yield valid statistical inferences, a sample must function by fulfilling two primary characteristics:
*   **Unbiased Character (Representativeness):** The sample must be chosen in such a way that selection bias is avoided, ensuring the sample reflects the true nature of the population.
*   **Precision:** Precision depends on the sample size. A sample must be large enough (typically $n \ge 30$) to be statistically valid. Precision is directly proportional to the square root of the sample size and inversely proportional to the standard deviation ($s$), expressed as:
    $$Precision = \frac{\sqrt{n}}{s}$$

To estimate the optimal sample size ($n$) required for an allowable error ($E$) at a 5% risk (95% confidence limits):
*   **For quantitative data (means):** $$n = \frac{4\sigma^2}{E^2}$$ (where $\sigma$ is the standard deviation).
*   **For qualitative data (proportions):** $$n = \frac{4pq}{E^2}$$ (where $p$ is the positive character percentage and $q = 1-p$).

---

### Types of Sampling Techniques
Sampling methods are broadly divided into two major categories: **Probability (Random) Sampling** and **Non-Probability (Non-Random/Purposive) Sampling**.

#### 1. Probability (Random) Sampling Methods
In these methods, every unit of the population has a definite, known, and equal chance of being selected. This removes selection bias and enables the calculation of chance error.
*   **Simple Random Sampling:** Every unit of the population has an equal and known chance of being selected. It is best suited for small, homogeneous, and readily available populations (e.g., patients in a specific ward). It functions using the lottery method, published tables of random numbers, or computer software.
*   **Systematic Random Sampling:** This method is used for large, non-homogeneous populations where a complete list of individuals is available. It functions by picking every $K^{th}$ unit at regular intervals. The sampling interval ($K$) is calculated as:
    $$K = \frac{\text{Total Population}}{\text{Desired Sample Size}}$$ 
    If you need a sample of 20 from a population of 1000, $K = 50$. You randomly pick a starting number between 1 and 50, then select every 50th person thereafter.
*   **Stratified Random Sampling:** Used when a population is non-homogeneous. The population is deliberately divided into homogeneous groups or classes (strata) based on characteristics like age, sex, religion, or socioeconomic status. A sample is then drawn from each stratum randomly in proportion to its size, ensuring no category is under- or over-represented.
*   **Multistage Random Sampling:** Sampling is carried out in several successive stages, with each sampling unit nested in the previous one. For example, in a country-wide survey, states are chosen first, followed by districts, then villages, and finally individuals. It introduces flexibility and saves labor by utilizing existing administrative divisions.
*   **Cluster Random Sampling:** Used when population units are grouped in natural clusters (like villages, slums, or schools). A predefined number of clusters are chosen randomly, and subjects within those clusters are surveyed. Clusters are internally heterogeneous but homogeneous with respect to each other. **Use:** The WHO specifically recommends the $30 \times 7$ technique (30 clusters of 7 children each = 210 children) for evaluating Universal Immunization Programme (UIP) coverage.
*   **Multiphase Random Sampling:** Information is gathered in successive phases. Part of the information is collected from the whole sample, and more specific information is collected from a sub-sample. For example, in a tuberculosis survey, all subjects undergo a Mantoux test (Phase 1); only those testing positive get a chest X-ray (Phase 2); and only those with positive X-rays provide sputum samples (Phase 3).

#### 2. Non-Probability (Non-Random / Purposive) Sampling Methods
These methods do not rely on randomization. Instead, subjects are selected based on predefined criteria, convenience, or referrals. While they carry a risk of selection bias, they are necessary for certain study designs.
*   **Convenience Sampling:** Patients are selected purely based on their availability and convenience to the researcher, without any attempt to ensure the sample accurately represents the general population. An example is surveying shoppers as they casually walk by in a mall.
*   **Quota Sampling:** Similar to stratified sampling, the population is first segmented into mutually exclusive subgroups (quotas). However, unlike stratified sampling, the researcher then uses personal judgment to select the required number of units from each group non-randomly.
*   **Snow-ball Sampling:** In this technique, existing study subjects provide referrals to recruit future subjects from among their acquaintances, making the sample grow like a rolling snowball. **Use:** It is exceptionally useful for accessing "hidden" or stigmatized populations that researchers cannot easily find, such as intravenous drug users, HIV patients, or commercial sex workers.
*   **Clinical Trial Sampling:** A specific form of purposive sampling used primarily to select eligible participants for experimental clinical drug trials based on strict inclusion and exclusion criteria. 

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
