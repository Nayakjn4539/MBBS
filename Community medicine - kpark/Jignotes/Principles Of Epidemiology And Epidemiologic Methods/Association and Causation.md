---
id: 5f7a597a-5616-484d-81e0-c5bd45d34356
status: pending
tags: []
subject: Community medicine - kpark
topic: Principles Of Epidemiology And Epidemiologic Methods
up: 30
---

# Association and Causation

In epidemiology, understanding the relationship between an exposure (risk factor) and an outcome (disease) is fundamental. However, simply observing that two events occur together does not prove that one caused the other.

## I. Concept of Association
Association is defined as the concurrence of two variables more often than would be expected by chance. It means events occur together more frequently than random probability.
*   **Correlation:** Indicates the degree of association between two characteristics (ranges from -1 to +1).
*   **Causation:** Implies that a change in one variable produces a change in the other.
*   **Rule of Thumb:** *Correlation does not imply Causation, but Causation implies Correlation*.

## II. Types of Association
Association is broadly grouped into three categories:

### 1. Spurious Association
This is an observed association that is **not real**. It usually arises due to Bias (systematic error), particularly selection bias.
*   **Example:** A study showing higher perinatal mortality in hospitals compared to home births. This suggests hospitals are unsafe.
*   **Reality:** Hospitals attract high-risk cases and complicated deliveries, while normal deliveries often happen at home. The association is an artifact of selection, not inferior quality of care.

### 2. Indirect Association
This is a statistical association between a characteristic and a disease due to the presence of a third factor, known as a **Confounding Variable** (Common Factor).
*   **Mechanism:** The confounder is related to both the disease and the characteristic.
*   **Example:** [[Goiter|Endemic Goitre]] is associated with High Altitude.
    *   *Observation:* Goitre is common in Himalayan regions.
    *   *Reality:* Altitude does not cause goitre. **Iodine deficiency** (the confounder) is common in high-altitude soil/water. Iodine deficiency causes goitre, not the height itself.

> [!warning] Diagram Alert
> Draw a triangle showing Factor A (Altitude) and Factor B (Goitre) at the base, with a Confounding Factor C (Iodine Deficiency) at the apex connected to both A and B, explaining the indirect link

### 3. Direct (Causal) Association
This implies a true cause-and-effect relationship.
*   **A. One-to-One Causal Relationship:**
    *   Based on **Koch's Postulates** (Germ Theory).
    *   Suggests that Agent A is *Necessary* and *Sufficient* to cause Disease B.
    *   *Limitation:* Rare in biological phenomena and non-communicable diseases. Even in TB, the bacillus is necessary but not sufficient (host immunity matters).
*   **B. Multifactorial Causation:**
    *   Used for non-communicable diseases (e.g., CHD, Cancer).
    *   Multiple factors act cumulatively or synergistically to produce disease.
    *   Concept: Web of Causation (MacMahon and Pugh).

---

## III. Criteria for Judging Causality (Hill's Criteria) 
^hxllpu
Since direct experimentation on humans is often unethical or impossible, epidemiologists use specific criteria (Bradford Hill's Criteria/Surgeon General's Report) to determine if an association is causal. ^ddzx5m

**Mnemonic: "Dr. SCAB is Temporarily Strong"**
*(**D**ose, **R**eversibility, **S**pecificity, **C**onsistency, **A**nalogy/Study Design, **B**iological plausibility, **T**emporality, **S**trength)*

### I. Temporal Association (Temporality)

- **Definition:** The suspected cause _must_ precede the observed effect in time.
- **High-Yield Exam Note:** This is the **most important** and **absolute essential** criterion of causal association.
- **Study Design Choice:** It is best established by a **concurrent (prospective) cohort study**, where exposure is measured at baseline _before_ the disease develops. It cannot be determined from cross-sectional studies because exposure and outcome are measured simultaneously.
- _Clinical Example:_ Lung cancer occurs after decades of smoking, and historical trends show that the rise in cigarette consumption preceded the rise in lung cancer deaths by approximately 30 years.

### II. Strength of Association

- **Definition:** The stronger the statistical association, the more likely it is to be causal, because errors or confounding are unlikely to explain away a very large risk difference.
- **Measurement:** Evaluated using relative risk (RR) in cohort studies or odds ratio (OR) in case-control studies.
- **Mathematical Formulas for Exams:**
    - **Relative Risk (RR):** $$ \text{RR} = \frac{\text{Incidence of disease among exposed}}{\text{Incidence of disease among non-exposed}} $$
    - **Odds Ratio (OR):** $$ \text{OR} = \frac{a \times d}{b \times c} $$ _(where $a = \text{exposed cases}$, $b = \text{exposed controls}$, $c = \text{unexposed cases}$, and $d = \text{unexposed controls}$)_
- _Clinical Relevance:_ An RR or OR of $1.0$ indicates no association. If $\text{RR} > 1$, there is a positive association (e.g., heavy smokers have a 10-to-20-fold increased risk of lung cancer). If $\text{RR} < 1$, the factor is protective (e.g., Vitamin A intake and epithelial cancers).

### III. Specificity of Association

- **Definition:** A specific risk factor leads to a specific disease (one-to-one relationship).
- **High-Yield Exam Note:** This is the **weakest** and **most difficult** criterion to establish in chronic diseases.
- _Clinical Relevance:_ Most modern diseases are multifactorial (e.g., smoking is associated with lung cancer, coronary heart disease, emphysema, and cervical cancer, which shows a lack of specificity). While presence of specificity strongly supports causation, its absence **does not** rule it out.

### IV. Consistency of Association

- **Definition:** The association is consistently observed and replicated by different researchers, using different study designs, in different populations, and at different times.
- _Clinical Relevance:_ The association between smoking and lung cancer was demonstrated in over 50 retrospective (case-control) and at least 9 prospective (cohort) studies across multiple countries.

### V. Biological Plausibility

- **Definition:** There should be a credible biological mechanism to explain how the exposure causes the disease, based on current physiological and pathological knowledge.
- _Clinical Relevance:_ Inhalation of tobacco smoke deposits known chemical carcinogens directly onto bronchial tissues, initiating cellular neoplastic changes over time. However, Bradford Hill warned that this criterion shouldn't be applied too rigidly, as our current biological knowledge may be limited.

### VI. Coherence of Association

- **Definition:** The association must be coherent and compatible with existing epidemiological and historical facts of the disease.
- _Clinical Relevance:_ The historical rise in lung cancer death rates in males occurred first, followed years later by females, aligning perfectly with when women widely adopted cigarette smoking.

### VII. Dose-Response Relationship (Biological Gradient)

- **Definition:** Increasing levels, duration, or intensity of exposure are associated with a progressively higher risk or severity of the disease.
- _Clinical Example:_ The risk of developing lung cancer increases linearly with the number of cigarettes smoked per day. The death rate among moderate smokers sits precisely between light and heavy smokers.

### VIII. Cessation of Exposure (Reversibility)

- **Definition:** If the suspected cause is removed or terminated, the risk of developing the disease should significantly decline.
- _Clinical Relevance:_ In smoking cessation experiments, individuals who stop smoking show a progressive decrease in their relative risk of developing lung cancer compared to those who continue smoking.

### IX. Study Design (Experimental Evidence)

- **Definition:** Causal inference is strengthened when the evidence is backed by strong, well-designed research methodologies.
- **High-Yield Hierarchy of Evidence (Highest to Lowest Capability to Prove Causality):**
    1. **Meta-analysis / Systematic Reviews** _(Gold Standard)_
    2. **Randomized Controlled Trials (RCTs)** _(Strongest primary study design)_
    3. **Cohort Studies** _(Moderate)_
    4. **Case-Control Studies** _(Moderate)_
    5. **Cross-Sectional Studies** _(Weak)_
    6. **Ecological Studies** _(Weakest/Least satisfactory)_


---
## IV. Association vs. Causation Summary Table

| Feature | Association | Causation |
| :--- | :--- | :--- |
| **Definition** | Simultaneous existence of two variables | One variable produces the other |
| **Relationship** | Statistical dependence | Cause and Effect |
| **Direction** | Non-directional (A with B) | Directional (A causes B) |
| **Validation** | P-value (Significance) | Hill's Criteria |
| **Study Design** | Case-Control, Cross-sectional | Cohort, RCT |

---
### Clinical Relevance
Understanding the difference between association and causation prevents "Ecological Fallacy" and helps doctors avoid making treatment decisions based on spurious data. For example, while coffee drinking might be *associated* with pancreatic cancer in some data, further causal analysis often reveals smoking (a confounder common in coffee drinkers) is the true cause.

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
