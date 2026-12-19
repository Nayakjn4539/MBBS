---
status: pending
tags: []
subject: Community medicine
topic: Health Information And Basic Medical Statistics
up: 573
---

# Mention four sampling techniques

### **Sampling Techniques in Medical Statistics**

Sampling is a vital procedure in biostatistics where a subset of a population is selected to estimate the characteristics of the entire universe. Choosing the correct sampling technique ensures that the sample is representative and free of bias. 

Here are four major **probability sampling techniques**:

**1. <u>Simple Random Sampling</u>**
*   **Concept:** This is the most basic unrestricted technique where every single unit of the population has an *equal and known chance* of being selected.
*   **Application:** It is ideal for small, homogenous, and readily available populations. This is the backbone of experimental medicine and clinical trials.
*   **Methods:** It can be performed by using the lottery method, computer software, or by referencing published tables of random numbers.

**2. <u>Systematic Random Sampling</u>**
*   **Concept:** The sample is selected according to a predetermined periodicity or interval out of the total series.
*   **Mechanism:** A sampling interval ($K$) is calculated using the formula: $K = \text{Total Population} / \text{Desired Sample Size}$. A random starting point is chosen, and then every $K^{th}$ unit (e.g., every 5th or 10th house or patient) is selected sequentially.
*   **Application:** It is highly useful and convenient for large, non-homogenous populations in field studies where a complete and numbered list of individuals or households is available.

**3. <u>Stratified Random Sampling</u>**
*   **Concept:** Used when the population is non-homogenous. The total population is deliberately divided into smaller, homogeneous groups or classes known as **strata** (e.g., based on age, sex, religion, or socioeconomic status).
*   **Mechanism:** A random sample is then drawn from each stratum, usually in proportion to its relative size in the whole population.
*   **Advantage:** This ensures proportionate representation and prevents the under- or over-representation of any specific category, yielding a highly accurate sample.

**4. <u>Cluster Sampling</u>**
*   **Concept:** The population is divided into natural groupings or "clusters" (e.g., villages, city wards, slums, or schools). Instead of sampling individuals, entire clusters are randomly selected, and everyone within the chosen clusters is surveyed.
*   **Characteristics:** The clusters are internally heterogeneous (mixed within themselves) but homogeneous with respect to each other. 
*   **Application:** It is a time- and cost-saving method of choice for large-scale health programs. A famous example is the **WHO 30 × 7 cluster sampling technique** used to rapidly evaluate immunization coverage.

---

### **Summary Table: Comparison of Sampling Techniques**

| Sampling Technique | Best Used For | Key Feature |
| :--- | :--- | :--- |
| **Simple Random** | Small, homogeneous populations | Equal and known chance for every single unit |
| **Systematic** | Large populations with a known registry | Selection based on a fixed interval ($K^{th}$ unit) |
| **Stratified** | Non-homogeneous populations | Population divided into homogeneous strata first |
| **Cluster** | Naturally grouped, widely scattered populations | Random selection of natural geographic groupings |

---

### 💡 **Mnemonic to Remember**
To easily recall these four probability sampling techniques for your exams, just remember:
**"<u>S</u>illy <u>S</u>piders <u>S</u>teal <u>C</u>heese"**
*   **S**illy = **S**imple Random
*   **S**piders = **S**ystematic
*   **S**teal = **S**tratified
*   **C**heese = **C**luster

---

### 🩺 **Clinical and Public Health Relevance**
*   **Clinical Trials:** Simple random sampling forms the fundamental basis of randomized controlled trials (RCTs). It ensures that unknown and known confounding factors are distributed equally across test and control groups.
*   **Epidemiological Surveys:** When evaluating national programs like the Universal Immunization Programme (UIP), field workers rely heavily on **Cluster Sampling** to cost-effectively gauge vaccine coverage across diverse geographic regions without needing an exhaustive list of every child.
*   **Health Equity Studies:** Stratified sampling is essential when health administrators want to assess conditions like malnutrition or anemia across specific minority, religious, or socioeconomic groups, ensuring that marginalized populations are accurately and proportionately represented.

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
