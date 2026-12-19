---
status: Exam
tags: []
subject: Community medicine
topic: Health Information And Basic Medical Statistics
up: 559
---

# What is a sampling frame What are the

### **Sampling Frame**

A **<u>sampling frame</u>** is a comprehensive list of all the members or units of the universe (population) from which a sample is to be drawn. 
*   It serves as the foundation for selecting a sample in research. 
*   The *accuracy and completeness* of the sampling frame directly influence the quality, validity, and representativeness of the sample drawn from it. 

***

### **Methods of Sampling Used in Research**

Sampling techniques in medical research and biostatistics are broadly divided into two main categories: **Probability (Random) Sampling** and **Non-Probability (Non-Random/Purposive) Sampling**.

> [!warning] Diagram Alert
> Flowchart illustrating the broad classification of sampling methods into Probability and Non-Probability techniques, with branches showing individual subtypes for each category

#### **1. Probability (Random) Sampling Methods**
In these methods, every unit of the population has an *equal and known chance* of being selected. These techniques minimize selection bias and allow for the calculation of sampling error.

*   **Simple Random Sampling:** 
    *   Every unit has an equal and known chance of selection.
    *   Applicable for small, homogeneous, and readily available populations. 
    *   *Methods used:* Lottery method, table of random numbers, or computer software.
*   **Systematic Random Sampling:**
    *   A predetermined periodicity is used. Every $K^{th}$ unit is chosen from the sampling frame. 
    *   The sampling interval ($K$) is calculated as: **$K$ = Total Population / Desired Sample Size**.
    *   Example: Choosing every 10th patient or 5th house in a community.
*   **Stratified Random Sampling:**
    *   The non-homogeneous population is first divided into homogeneous sub-groups/classes called *strata* (based on age, sex, religion, socioeconomic status, etc.). 
    *   Samples are then drawn randomly from each stratum in proportion to its size. It guarantees that no category is under- or over-represented.
*   **Cluster Random Sampling:**
    *   The population is divided into natural groups or "clusters" (e.g., villages, wards, schools, or slums). 
    *   Clusters are heterogeneous within themselves but homogeneous with respect to each other. 
    *   It is simpler, cheaper, and takes less time. 
*   **Multistage Random Sampling:**
    *   Sampling is carried out in successive stages, where each successive sampling unit is nested within the previous one.
    *   *Example:* In a large national survey, States are chosen first $\rightarrow$ then Districts $\rightarrow$ then Villages $\rightarrow$ then every 10th person. It introduces great flexibility.
*   **Multiphase Random Sampling:**
    *   Conducted in successive phases. Part of the information is collected from the whole sample, and additional specific information is collected from a sub-sample.
    *   *Example:* In a Tuberculosis survey, Phase 1 = Mantoux test for everyone $\rightarrow$ Phase 2 = Chest X-ray only for Mantoux positive cases $\rightarrow$ Phase 3 = Sputum examination only for X-ray positive cases.

> **Mnemonic for Probability Sampling:**
> **S**uper **S**mart **S**tudents **C**an **M**emorize **M**edicine!
> (***S**imple, **S**ystematic, **S**tratified, **C**luster, **M**ultistage, **M**ultiphase*)

#### **2. Non-Probability (Non-Random) Sampling Methods**
In these methods, samples are selected based on the judgment or convenience of the investigator. The chance of any particular unit being selected is *unknown and unequal*.

*   **Convenience Sampling:**
    *   Subjects are selected purely based on the convenience of the researcher.
    *   *Example:* Standing at a shopping mall and asking passing shoppers to fill out a survey.
*   **Quota Sampling:**
    *   The population is first segmented into mutually exclusive sub-groups (quotas), similar to stratified sampling.
    *   However, the investigator then uses *judgment* (non-randomly) to pick subjects from each quota.
*   **Snowball Sampling:**
    *   Existing study subjects are asked to recruit or refer future subjects from among their acquaintances. The sample grows like a rolling snowball.

> **Mnemonic for Non-Probability Sampling:**
> **C**atching **Q**uick **S**nowballs!
> (***C**onvenience, **Q**uota, **S**nowball*)

***

### **Clinical & Public Health Relevance**
*   **Cluster Sampling in Immunization:** Cluster sampling is highly relevant in public health practice. The WHO developed the **30 × 7 cluster sampling technique** (total = 210 children) to efficiently evaluate Universal Immunization Programme (UIP) coverage in India. It offers a low error rate ($\pm$ 5%). 
*   **Snowball Sampling in Vulnerable Populations:** Snowball sampling is the most useful technique for contact tracing and surveying "hidden" or stigmatized populations that are otherwise difficult to access, such as Intravenous Drug Users (IVDUs), commercial sex workers, or patients with HIV/AIDS and STIs.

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
