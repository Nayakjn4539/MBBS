---
status: pending
tags: []
subject:
topic:
up: 207
Date: 2026-04-28
Time: 23:21
video link:
---
# Population
In biostatistics, accurately distinguishing between a population and a sample is fundamental to conducting research and drawing valid conclusions. Here is a comprehensive overview of populations and samples, their differences, functions, uses, and types.

#### 1. What is a Population?
A **population** (or universe) refers to all people, elements, things, or measurements in the world that fit a particular description or criteria for which we have an interest at a specific time. Because human research studies rarely evaluate entire populations, a population usually serves as the theoretical standard we want to understand.

**Types of Populations:**
*   **Finite Population:** A population that consists of a fixed, limited number of values or individuals that can easily be counted.
*   **Infinite Population:** A population consisting of an endless succession of values or an infinitely large group of people.
*   **Reference (or Target) Population:** The broad population to which the findings of a study (e.g., a new drug or vaccine) are expected to be applicable.
*   **Study (or Experimental) Population:** The actual population derived from the reference population that participates in the experimental study.

#### 2. What is a Sample?
A **sample** represents a subset or a part of a given population, often selected at random, and is typically a small fraction of the entire population. By definition, a sample is completely contained within its given population. 

**Key Characteristics of a Representative Sample:**
*   **Precision:** Depends on the sample size. Generally, a sample size of 30 or more is considered statistically large enough to provide precision and reduce error.
*   **Unbiased Character:** The sample must differ from the universe in composition solely by chance, meaning every member of the universe had an equal opportunity of being selected.

#### 3. How Populations and Samples Differ
The primary difference between a population and a sample lies in their size, scope, and the terminology used to describe their summary measures:

*   **Parameters vs. Statistics:**
    *   **Parameter:** A summary value or constant calculated from the entire **population**.
    *   **Statistic:** A summary value calculated from a **sample**, which is often used to estimate the population parameter.
*   **Mathematical Notations:** By convention, Greek letters are used for population parameters, while Roman letters are used for sample statistics.
    *   **Mean:** Population = $\mu$ | Sample = $\bar{X}$
    *   **Standard Deviation:** Population = $\sigma$ | Sample = $s$
    *   **Variance:** Population = $\sigma^2$ | Sample = $s^2$
    *   **Proportion:** Population = $P$ or $\pi$ | Sample = $p$

#### 4. Functions and Uses
**Why use a sample instead of a population?**
Studying an entire population (like all millions of people in a country) is practically impossible, extremely costly, laborious, and time-consuming. Taking a representative sample saves time, money, and materials while providing reliable information that can be generalized to the entire population.

**Main Objectives of Sampling:**
1.  **Estimation:** To estimate population parameters (such as the population mean $\mu$ or proportion $P$) based on the calculated sample statistics.
2.  **Hypothesis Testing:** To test statistical hypotheses about the population from which the sample is drawn (e.g., testing if a new drug is significantly more effective than a placebo).

#### 5. Types of Sampling Methods
The way a sample is drawn from a population determines its validity. Sampling techniques are divided into two main categories: Probability (Random) and Non-Probability (Non-random) sampling.

**A. Probability (Random) Sampling Methods**
In these methods, every unit of the population has an equal and known chance of being selected, eliminating selection bias.
*   **Simple Random Sampling:** The easiest method where each unit has an equal chance of selection. This is often done using a lottery method, random number tables, or computer software.
*   **Systematic Random Sampling:** Taking every $K^{th}$ unit from a complete population list. The sampling interval ($K$) is calculated by the formula: $K = \frac{\text{Total population}}{\text{Desired sample size}}$.
*   **Stratified Random Sampling:** The non-homogeneous population is divided into homogeneous strata (e.g., by age, sex, religion). Samples are then randomly drawn from each stratum in proportion to its size.
*   **Multistage Random Sampling:** Conducted in successive stages. For instance, in large country surveys, one might randomly select states, then districts, then villages, and finally individuals.
*   **Cluster Random Sampling:** Used when population units are naturally grouped into clusters (e.g., villages or slums). A common example is the WHO 30×7 cluster sampling technique used to evaluate immunization coverage in India.
*   **Multiphase Sampling:** Data collection occurs in phases. For example, in a tuberculosis survey, the entire sample gets a Mantoux test (Phase 1); only those who test positive get a chest X-ray (Phase 2); and only those with positive X-rays get a sputum examination (Phase 3).

**B. Non-Probability (Non-Random) Sampling Methods**
In these methods, units are chosen based on the researcher's judgment or convenience rather than mathematical probability.
*   **Convenience Sampling:** Patients or subjects are selected at the convenience of the researcher (e.g., selecting shoppers walking by in a mall). It makes no attempt to accurately represent the population.
*   **Quota Sampling:** The population is segmented into subgroups (quotas), and the researcher uses their own judgment to select subjects non-randomly to fill these quotas.
*   **Snowball Sampling:** Existing study subjects recruit future subjects from among their acquaintances. The sample grows like a rolling snowball. This is highly useful for accessing hidden or stigmatized populations (e.g., commercial sex workers, drug abusers, or HIV patients).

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
