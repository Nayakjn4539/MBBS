---
status: pending
tags: []
subject:
topic:
up: 201
Date: 2026-04-25
Time: 22:23
video link:
---
# Probability in Biostatistics
Probability is the relative frequency or probable chance of occurrence with which an event is expected to occur on average or in the long run. In biostatistics, probability deals with the element of uncertainty and helps quantify the likelihood of biological events or outcomes.

*   **Symbol and Range:** Probability is expressed by the symbol $p$ and ranges from zero to one ($0 \leq P(A) \leq 1$). 
*   **Extremes:** If $p = 0$, there is no chance of an event happening (it is impossible). If $p = 1$, the event's occurrence is 100% certain (it is inevitable). 
*   **Probability of Non-occurrence:** If the probability of an event happening is $p$, the probability of it not happening is denoted by $q$, calculated as $q = 1 - p$ (or $p + q = 1$).

### Uses and Functions of Probability

*   **Basis for Statistical Inference:** Probability provides the fundamental basis for all tests of significance in biostatistics. 
*   **Comparing Samples to Populations:** It helps determine the relative frequency of sample values (like means and proportions) occurring by chance. This allows researchers to compare sample results with population parameters, rule out chance variability, and draw valid scientific inferences.
*   **Evaluating Diagnostic Tests:** It is used to define key properties of screening and diagnostic tests, such as Sensitivity, Specificity, Positive Predictive Value (the conditional probability that a subject has a disease given a positive test), and Negative Predictive Value.

### Types of Probability

Probability can be classified based on how it is derived and the nature of the events being studied:

*   **Relative Frequency (Empirical) Probability:** Based on the Law of Large Numbers, which states that if an experiment is repeated repeatedly, the relative frequency of an event approaches its actual theoretical probability. If an experiment is repeated $n$ times and an event $A$ is observed $n(A)$ times, the probability is $P(A) = \frac{n(A)}{n(S)}$.
*   **Subjective Probability:** Probability assigned to an event based on subjective judgment, personal experience, information, and belief.
*   **Marginal (Simple) Probability:** The probability of a single event occurring without consideration of any other event.
*   **Joint Probability:** The probability of the intersection of two events occurring together. It is written as $P(A \text{ and } B)$ or $P(A \cap B)$.
*   **Conditional Probability:** The probability that an event will occur given that another specific event has already occurred. It is written as $P(A | B)$ and read as "the probability of $A$ given $B$". It is calculated as:
    $$P(A | B) = \frac{P(A \text{ and } B)}{P(B)}$$ (where $P(B) > 0$).

### Laws of Probability 

Probability estimation in biostatistics is primarily governed by specific mathematical laws and models:

**1. Addition Law of Probability**
This law is applied when determining the probability of either one event *or* another occurring. It uses the word "or".
*   **For Mutually Exclusive Events:** If one event entirely excludes the possibility of the other (e.g., getting a Head excludes a Tail; an Rh-positive birth excludes an Rh-negative birth), the total probability is the sum of their individual probabilities.
    $$P(A \text{ or } B) = P(A) + P(B)$$
*   **General Addition Rule (The Rule of Unions):** If events are not mutually exclusive, you must subtract the probability of them occurring together.
    $$P(A \cup B) = P(A) + P(B) - P(A \cap B)$$

**2. Multiplication Law of Probability**
This law is applied to two or more events occurring together and uses the word "and".
*   **For Independent Events:** Used when events do not affect each other (e.g., the sex of a child and their Rh factor). The total probability is the product of their individual probabilities.
    $$P(A \text{ and } B) = P(A) \times P(B)$$
*   *Note:* If events are dependent/associated (e.g., smoking and lung cancer), the simple multiplication law cannot be used. Instead, conditional probability applies: $P(A \text{ and } B) = P(A) \times P(B|A)$.

**3. Binomial Law of Probability Distribution**
The binomial distribution is used when an experiment consists of $n$ identical and independent trials, each resulting in one of two mutually exclusive outcomes (a "success" or a "failure"). The probabilities are formed by the terms of the expansion of the binomial expression $(p + q)^n$.
*   The probability of exactly $r$ successes in $n$ independent trials is calculated using the formula:
    $$P(X = r) = ^nC_r p^r q^{n-r}$$
    Where $p$ is the probability of success, $q$ is the probability of failure ($1 - p$), and $^nC_r = \frac{n!}{r!(n-r)!}$.

**4. Probability from the Shape of the Normal Distribution (Normal Curve)**
For a normally distributed variable, the total area under the normal curve is taken as exactly 1 (or 100%). The proportional area under any part of the curve indicates the probability or relative frequency of observations falling between those two points. 
*   The range of Mean $\pm 1$ Standard Deviation (SD) covers approximately 68% of the distribution.
*   The range of Mean $\pm 2$ SD covers roughly 95%.
*   The range of Mean $\pm 3$ SD covers 99.7%.
Therefore, the probability of an observation lying outside Mean $\pm 2$ SD by chance is only 5% (0.05).

**5. Probability of Calculated Values from Statistical Tables**
The probability of calculated values occurring by chance in specific statistical tests (like Student's $t$-test or the $\chi^2$ Chi-square test) is determined by referring to standard probability tables. The tables correspond to specific degrees of freedom and yield a $P$-value to determine statistical significance.

**6. The Law of Total Probability**
If $B_1, B_2, \dots, B_n$ are mutually exclusive and collectively exhaustive events, the total probability of an event $A$ is the sum of the intersection probabilities:
$$P(A) = \Sigma [P(B_i) \times P(A|B_i)]$$

**7. Bayes' Theorem**
Derived from conditional probability, Bayes' theorem is used extensively in medical diagnostics to recalculate the probability of an event (like having a disease) after new information (like a positive test result) is obtained.
$$P(\text{Disease} | \text{Test Positive}) = \frac{P(\text{Disease}) \times P(\text{Test Positive} | \text{Disease})}{P(\text{Test Positive})}$$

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
