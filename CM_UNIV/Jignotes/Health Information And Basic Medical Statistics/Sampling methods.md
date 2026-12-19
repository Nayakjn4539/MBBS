---
status: Exam
tags: []
subject: Community medicine
topic: Health Information And Basic Medical Statistics
up: 563
---

# Sampling methods

### **Concept of Sampling**
A **sample** is a subset of the population, selected to be representative of the entire population under study. **Sampling** is the process of selecting this subset to estimate population parameters and test hypotheses while saving time, money, and manpower. 

A good sample must have two main characteristics: **Precision** (adequate sample size) and an **Unbiased character** (representativeness).

> [!warning] Diagram Alert
> Flowchart classifying sampling methods into Probability (Random) and Non-Probability (Non-Random) techniques with their respective subtypes

---

### **Classification of Sampling Methods**
Sampling methods are broadly classified into two categories:
1.  **Probability (Random) Sampling**
2.  **Non-Probability (Non-random/Purposive) Sampling**

#### **1. Probability (Random) Sampling**
In these methods, every unit of the population has a known and equal chance of being selected, which helps in eliminating selection bias.

*   **Simple Random Sampling:**
    *   Applicable for small, homogeneous, and readily available populations.
    *   Every unit has an equal and known chance of selection.
    *   **Methods:** Lottery method (sampling with or without replacement) and the use of Random Number Tables or computer software.
*   **Systematic Random Sampling:**
    *   Based on a sampling fraction: Every **Kth unit** is chosen from the population list.
    *   **Sampling Interval (K)** = Total number of units in population ÷ Total number of units in the sample.
    *   *Example:* If K = 50, every 50th person is selected (1st, 51st, 101st...). The very first unit is chosen randomly.
    *   Useful for large, scattered, but completely listed populations.
*   **Stratified Random Sampling:**
    *   The non-homogeneous population is first divided into homogeneous groups or classes called **strata** (e.g., based on religion, age, socioeconomic status).
    *   A random sample is then drawn from each stratum *in proportion to its size*.
    *   Yields a more accurate and representative sample than simple random sampling.
*   **Multistage Random Sampling:**
    *   Sampling is done in successive stages, and each successive unit is nested within the previous one.
    *   *Example:* In a national survey, states are chosen randomly $\rightarrow$ then districts $\rightarrow$ then villages $\rightarrow$ then households.
    *   **Advantage:** Introduces flexibility and saves extra labor.
*   **Multiphase Sampling:**
    *   Data is collected in successive phases. Part of the information is obtained from the whole sample, and part from a sub-sample.
    *   *Example:* In a TB survey, a Mantoux test is done on the entire sample (Phase 1) $\rightarrow$ Chest X-ray only on Mantoux-positive cases (Phase 2) $\rightarrow$ Sputum microscopy only on X-ray-positive cases (Phase 3).
*   **Cluster Random Sampling:**
    *   Used when population units form natural groups or "clusters" (e.g., villages, slums, wards).
    *   *Public Health Application:* Used extensively for the evaluation of immunization coverage via the **WHO 30 × 7 technique** (30 clusters selected, and 7 children aged 12-23 months examined per cluster, giving a total of 210 children).

#### **2. Non-Probability (Non-Random) Sampling**
The selection is based on the investigator's convenience or judgment rather than a random process. It is prone to selection bias but useful in specific difficult scenarios.

*   **Convenience Sampling:**
    *   Subjects are selected purely based on the convenience of the researcher, with no attempt to ensure accurate representation.
    *   *Example:* Surveying random shoppers as they walk through a mall.
*   **Quota Sampling:**
    *   The population is segmented into mutually exclusive subgroups (quotas). The investigator then uses personal judgment to select units non-randomly until the quota is filled.
*   **Snowball Sampling:**
    *   Existing study subjects recruit or refer future subjects from among their acquaintances.
    *   The sample grows like a "rolling snowball".
    *   *Application:* Used for hidden or stigmatized populations that are difficult to access (e.g., drug abusers, commercial sex workers, HIV-positive patients).

---

### **Probability vs. Non-Probability Sampling**

| **Feature** | **Probability Sampling** | **Non-Probability Sampling** |
| :--- | :--- | :--- |
| **Selection Method** | Random (Known & equal chance) | Non-random (Judgment/Convenience) |
| **Representativeness** | Highly representative of the population | Not representative (high selection bias) |
| **Common Types** | Simple, Systematic, Stratified, Cluster | Convenience, Quota, Snowball |
| **Use Case** | Large epidemiological field surveys | Hard-to-reach or hidden populations |

---

### **Mnemonics**

**To remember Probability Sampling Methods:**
* **<u>S</u>**uper **<u>S</u>**mart **<u>S</u>**tudents **<u>M</u>**emorize **<u>M</u>**edical **<u>C</u>**oncepts*
  * **S**: **S**imple random
  * **S**: **S**ystematic random
  * **S**: **S**tratified random
  * **M**: **M**ultistage
  * **M**: **M**ultiphase
  * **C**: **C**luster

**To remember Non-Probability Sampling Methods:**
* *No **Q**uestions, **C**onveniently **S**nowball!*
  * **Q**: **Q**uota sampling
  * **C**: **C**onvenience sampling
  * **S**: **S**nowball sampling

---

### **Clinical & Public Health Relevance**
*   **Vaccine Coverage:** The WHO 30 × 7 **Cluster Sampling** technique is the global gold standard for assessing the success of the Universal Immunization Programme (UIP) rapidly with an acceptable error margin of ± 5%. 
*   **Disease Screening:** **Multiphase sampling** drastically reduces the cost and diagnostic burden on laboratories. Instead of performing expensive Sputum CBNAAT on 10,000 people, we screen sequentially and perform it only on highly suspicious subgroups.
*   **Stigmatized Disease Control:** For tracking outbreaks in socially marginalized groups (e.g., injecting drug users or sex workers avoiding the health system), **Snowball sampling** is the only practical way to penetrate the community and offer treatment/interventions.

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
