---
status: pending
tags: []
subject:
topic:
up: 202
Date: 2026-04-25
Time: 23:20
video link:
---
# Binomial Distribution
The binomial probability distribution is one of the most widely encountered discrete probability distributions in applied biostatistics. It is derived from a process known as a **Bernoulli trial**, named in honor of the Swiss mathematician Jacob Bernoulli. 

The binomial distribution applies when a random process or experiment results in only one of two mutually exclusive and collectively exhaustive outcomes. In biostatistical terms, these two outcomes are usually classified as a "success" and a "failure"—for example, whether a patient is dead or alive, sick or well, a child is a boy or a girl, or a treatment passes or fails.

### The Laws and Conditions of the Binomial Distribution

For an experiment or observation to follow a binomial probability distribution, it must strictly satisfy four specific laws or conditions:

*   **Identical Trials:** There must be $n$ identical trials. This means the experiment is repeated $n$ times under exactly the same, identical conditions.
*   **Two Mutually Exclusive Outcomes:** Each trial must result in one of two mutually exclusive and collectively exhaustive outcomes (typically denoted as success and failure).
*   **Constant Probability:** The probability of a success, denoted by $p$, and the probability of a failure, denoted by $q$, must remain constant across every single trial. Because the outcomes are collectively exhaustive, the sum of their probabilities is always one: 
    $$p + q = 1$$.
*   **Independence:** All trials must be completely independent. The outcome of one trial cannot affect or influence the outcome of any another trial. In sampling, this independence is typically ensured by randomly selecting observations from an infinite population, or from a finite population with replacement.

### Mathematical Formula and Parameters

The binomial law of probability distribution is formed by the terms of the expansion of the binomial expression $(p + q)^n$, where $n$ represents the sample size or the number of events. For instance, if $n=2$, the expansion is $p^2 + 2pq + q^2$, which mathematically accounts for all possible combinations of successes and failures.

If a discrete random variable $X$ follows a binomial probability distribution, it is defined by two parameters: the number of trials ($n$) and the probability of success ($p$). This is often expressed using the symbol **$X \sim B(n, p)$**.

To calculate the exact probability of obtaining exactly $r$ successes in $n$ independent trials, the following binomial probability formula is used:

$$P(X = r) = ^nC_r \times p^r \times q^{n-r}$$

Where:
*   $r = 0, 1, 2, \dots, n$
*   $p$ = probability of success in each trial
*   $q = 1 - p$ (probability of failure)
*   $^nC_r = \frac{n!}{r!(n-r)!}$ (the number of combinations).

**Key Statistical Constants for Binomial Distribution:**
When analyzing binomial data, the following summary measures describe the distribution's central tendency and dispersion:
*   **Mean ($\mu$):** $np$
*   **Variance ($\sigma^2$):** $npq$
*   **Standard deviation ($\sigma$):** $\sqrt{npq}$

*An important mathematical rule of the binomial probability distribution is that the variance ($npq$) is always less than the mean ($np$)*.

### Types and Shapes of Binomial Distribution

Depending on the probability of success ($p$), the binomial distribution can take on different shapes or "skewness". There are three main types:

*   **Positively Skewed Binomial Distribution:** When the probability of success $p$ is smaller than 0.5 (e.g., $p = 0.3$), the distribution's tail extends to the right.
*   **Symmetrical Binomial Distribution:** When the probability of success $p$ is exactly 0.5 (meaning success and failure are equally likely), the distribution is perfectly symmetrical, heavily resembling a normal bell curve.
*   **Negatively Skewed Binomial Distribution:** When the probability of success $p$ is larger than 0.5 (e.g., $p = 0.7$), the distribution's tail extends to the left.

### Uses and Applications in Biostatistics

The binomial distribution is broadly used to estimate the probability that a specific outcome will occur exactly $r$ times (ignoring the order of occurrence) in $n$ independent trials. Its primary applications in the medical sciences include:

*   **Genetics and Demography:** It is heavily used to calculate the probability of birth sequences and gender combinations. For example, if the probability of having a boy is 51% ($p = 0.51$) and a girl is 49% ($q = 0.49$), the binomial distribution formula $(p + q)^3$ can accurately calculate the percentage chances of having exactly 3 boys, 3 girls, or any mix of the two across 3 pregnancies.
*   **Public Health and Epidemiology:** It is used to estimate the probability of disease prevalence within a small random sample. For example, if 20% of children in certain projects are severely malnourished ($p = 0.2$), a researcher can use the binomial expansion to calculate the exact probability that 4, 3, 2, 1, or 0 children in a random sample of 4 will be malnourished.
*   **Clinical Diagnostics and Surveys:** Predicting the likelihood of a given number of people in a sample having been tested for a disease (e.g., finding the probability that exactly 5 out of 8 randomly selected adults have been tested for HIV, given a known population baseline) or determining the probability of a specified number of full-term versus premature births in hospital records.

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
