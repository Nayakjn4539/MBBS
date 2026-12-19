---
status: pending
tags: []
subject: Community medicine
topic: Health Information And Basic Medical Statistics
up: 570
---

# Enlist the probability sampling methods. Elaborate on any

### **Probability (Random) Sampling Methods**

Probability sampling ensures that every unit of the population has a **known and equal chance** of being selected, eliminating selection bias and allowing for the calculation of sampling error. 

**List of Probability Sampling Methods:**
1. **S**imple Random Sampling
2. **S**ystematic Random Sampling
3. **S**tratified Random Sampling
4. **C**luster Random Sampling
5. **M**ultistage Random Sampling
6. **M**ultiphase Random Sampling

💡 *Mnemonic to remember the types of Probability Sampling:* 
**S**ome **S**mart **S**tudents **C**an **M**emorize **M**icrobiology! 
*(**S**imple, **S**ystematic, **S**tratified, **C**luster, **M**ultistage, **M**ultiphase)*

> [!warning] Diagram Alert
> A flowchart classifying Sampling Methods into Probability and Non-Probability, further branching Probability into the 6 types mentioned above

---

### **Elaboration on Two Major Methods**

#### **1. Simple Random Sampling**
This is the most basic and unrestricted form of random sampling.
*   **Principle:** Every individual (sampling unit) in the population has an *equal and known chance* of being selected.
*   **Prerequisites:** The population must be **small, homogeneous, and readily available**, and a complete, numbered list of the population (sampling frame) must exist.
*   **Techniques Used:**
    *   *Lottery Method:* E.g., picking numbered chits blindly from a well-shuffled bowl.
    *   *Table of Random Numbers:* Using published random number tables (e.g., Tippett's table) to pick subjects without bias.
    *   *Computer Software:* Generating random sequences digitally.
*   **Advantages:** Completely eliminates selection bias.
*   **Disadvantages:** Impractical for very large or geographically scattered populations.

> **Clinical Relevance:** 
> It is the gold standard method used in **Clinical Trials** (e.g., testing the efficacy of a new drug on patients in a hospital ward) where subjects are randomly allocated to experimental or control groups to ensure comparability.

#### **2. Cluster Random Sampling**
This method is incredibly useful when the population is large, scattered, and a complete sampling frame is unavailable.
*   **Principle:** Instead of selecting individuals, the population is divided into natural, readily identifiable groupings or **"clusters"** (e.g., villages, wards, slums, or schools). A random sample of these *clusters* is selected, and all or a specified number of individuals within the chosen clusters are surveyed.
*   **Nature of Clusters:** Clusters are generally **heterogeneous within** themselves (containing diverse individuals) but **homogeneous with respect to each other**.
*   **Advantages:**
    *   Highly practical, simpler, and less time-consuming for large populations.
    *   Saves cost and administrative labor compared to simple random sampling.
*   **Disadvantages:** Has a slightly higher standard error than simple random sampling; individual clusters cannot be directly compared with each other.

> **Clinical Relevance:** 
> **WHO 30 × 7 Technique:** Cluster sampling is the method of choice for evaluating **Universal Immunization Programme (UIP)** coverage. The WHO protocol involves randomly selecting **30 clusters** in a region and surveying **7 children** (aged 12–23 months) in each cluster, totaling 210 children. This method has a remarkably low error rate of only ± 5%.

---

### **Summary of Other Probability Sampling Methods**

| **Sampling Method** | **Key Characteristic** | **Best Used For** |
| :--- | :--- | :--- |
| **Systematic Random** | Every *K*th unit is selected (where K = Total Population / Sample Size). | Large, non-homogeneous populations where a complete registry exists. |
| **Stratified Random** | Population is divided into homogeneous strata (e.g., by religion, SES); sample is drawn proportionally from each. | Populations with distinct sub-groups to ensure no category is under-represented. |
| **Multistage Random** | Sampling is done in successive stages (e.g., State ➔ District ➔ Village ➔ Household). | Nationwide large-scale demographic or health surveys. |
| **Multiphase Random** | Part of info is gathered from the whole sample, and specific info from sub-samples in subsequent phases. | Tuberculosis surveys (Phase 1: Mantoux for all ➔ Phase 2: X-ray for positives ➔ Phase 3: Sputum for X-ray positives). |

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
