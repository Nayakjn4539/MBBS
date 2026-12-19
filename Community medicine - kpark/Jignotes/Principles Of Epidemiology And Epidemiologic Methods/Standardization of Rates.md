---
status: pending
tags: []
subject: Community medicine - kpark
topic: Principles Of Epidemiology And Epidemiologic Methods
up: 19
---

# Standardization of Rates

Standardization is a statistical technique used to compare the health status (usually mortality or morbidity) of two or more populations that differ in their age structure, sex composition, or other characteristics.

**Why is it needed?**
[[Indicators of Health|Crude Death Rate]] (CDR) is not a good yardstick for comparison. A developed country with a large elderly population might have a higher CDR than a developing country with a younger population, even if the health services in the developed country are better. Standardization removes these **confounding effects** (like age) to allow valid comparisons.

---

### 1. Direct Standardization

This method applies the **age-specific rates** of the study population to a **Standard Population**.

*   **Requirement:** You must know the **Age-Specific Death Rates (ASDR)** of the population you are studying.
*   **Concept:** It answers the question: *"What would be the death rate in the Standard Population if it were exposed to the mortality risks of our Study Population?"*
*   **Standard Population:** A defined population with known age-sex distribution (e.g., Segi World Population, European Standard Population). The choice is arbitrary but must be consistent.

**Procedure:**
1.  Select a Standard Population.
2.  Multiply the **Age-Specific Death Rates** of the *study* population by the number of people in the corresponding age groups of the *standard* population to get "Expected Deaths".
3.  Sum the expected deaths.
4.  Divide the total expected deaths by the total Standard Population.

**Formula:**
$$ \text{Standardized Rate} = \frac{\text{Total Expected Deaths}}{\text{Total Standard Population}} \times 1000 $$

---

### 2. Indirect Standardization

This method applies the **age-specific rates** of a Standard Population to the **age distribution** of the study population.

*   **When to use:**
    *   When age-specific rates of the study population are **not available**.
    *   When the study population is **small** (unstable rates due to small numbers).
    *   Commonly used in occupational health studies (e.g., comparing factory workers to the general public).
*   **Concept:** It answers the question: *"How many deaths would occur in our Study Population if they had the same mortality risks as the Standard Population?"*

**Key Metric: Standardized Mortality Ratio (SMR)**
This is the most common form of indirect standardization. It compares observed deaths to expected deaths.

**Formula for SMR:**
$$ SMR = \frac{\text{Observed Deaths}}{\text{Expected Deaths}} \times 100 $$

**Interpretation of SMR:**
*   **SMR = 100:** The risk in the study population is the **same** as the standard population.
*   **SMR > 100:** The risk is **higher** (e.g., SMR 130 means 30% excess mortality).
*   **SMR < 100:** The risk is **lower**.

> [!warning] Diagram Alert
> Flowchart showing the decision tree: Do you have ASDR of study population? Yes -> Direct. No/Small Sample -> Indirect -> Calculate SMR

---
### Direct vs. Indirect Standardization (Comparison Table)

| Feature | Direct Standardization | Indirect Standardization |
| :--- | :--- | :--- |
| **Rates Used** | Uses ASDR of the **Study** Population | Uses ASDR of the **Standard** Population |
| **Population Used** | Applied to **Standard** Population structure | Applied to **Study** Population structure |
| **Prerequisite** | ASDR of study group must be known | ASDR of study group is unknown or unstable |
| **Accuracy** | More accurate for comparing two groups | Less accurate (gives an estimate of risk) |
| **Outcome Metric** | Age-Adjusted Death Rate | Standardized Mortality Ratio (SMR) |
| **Utility** | Comparing vital statistics of countries/cities | Occupational hazard studies |

---

|**Criteria / Scenario**|**Direct Standardization**|**Indirect Standardization**|
|:--|:--|:--|
|**Availability of ASDR**|When Age-Specific Death Rates (ASDR) of the study population are **available**.|When ASDR of the study population are **unavailable**.|
|**Stability of Data**|When the study population is large enough to yield **stable** specific rates.|When specific rates are **unstable** or fluctuate widely because of a small population size or a small number of events.|
|**Data Requirements**|Requires knowing both the **number of events (deaths)** and the **population size** in each specific age subgroup.|Does not require actual subgroup events. Needs only the **age structure** of the study group and the **ASDR** of the national/standard population.|
|**Method of Application**|Applies the **actual ASDRs** of the study population to the age structure of a **Standard Population**.|Applies the **standard ASDRs** of a reference population to the **actual age structure** of the study population.|
|**Typical Result/Output**|Yields a Standardized or Age-Adjusted Rate.|Yields an Index rate or Standardized Mortality Ratio (SMR).|

### Clinical & Public Health Relevance

*   **Resource Allocation:** Governments use SMR to allocate funds. Regions with high SMR (higher than expected mortality) receive more healthcare funding.
*   **Occupational Health:** Determining if coal miners have a higher risk of lung disease compared to the general population using SMR.
*   **Evaluation:** Comparing the success of health interventions across different states with different demographics.

---

### Mnemonics

**To remember the difference:**

*   **D**irect = **D**ata of **S**pecific rates is available (Study Rates $\rightarrow$ Standard Pop).
*   **I**ndirect = **I**ndex rates (Standard Rates) are used because study data is **I**nsufficient (Standard Rates $\rightarrow$ Study Pop).

**SMR Interpretation:**
*   **O**ver **E** = **O**bserved / **E**xpected.
    *   (Think: "Oh! Everyone" calculates SMR).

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
