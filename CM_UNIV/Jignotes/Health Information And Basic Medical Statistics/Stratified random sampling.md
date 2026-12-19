---
status: pending
tags: []
subject: Community medicine
topic: Health Information And Basic Medical Statistics
up: 582
---

### **Stratified Random Sampling**

**Definition and Concept**
*Stratified random sampling* is a probability sampling technique employed when the study population is **not homogeneous** (i.e., heterogeneous). The entire population is deliberately divided into smaller, homogeneous groups or classes known as **strata**. A sample is then drawn randomly from each stratum in exact proportion to its size in the overall population. 

**Key Steps in Stratified Sampling**
1. **Identify the Population:** Determine the heterogeneous population to be studied. 
2. **Create Strata:** Divide the population into homogeneous strata based on specific characteristics such as age, sex, social class, religion (e.g., Hindus, Christians, Muslims), or socioeconomic status.
3. **Random Selection:** Apply simple random sampling to randomly select individuals from *each* stratum.
4. **Proportionate Allocation:** Ensure the number of units sampled from each stratum is strictly proportional to the actual size of that stratum in the universe/population.

> [!warning] Diagram Alert
> Flowchart showing a large heterogeneous population being split into multiple smaller, homogeneous groups (strata), followed by random selection arrows pulling a proportionate number of individuals from each group to form the final sample.

**Classic Example**
If you need to draw a sample of 100 individuals for a hemoglobin estimation survey from a population of 1000 people, and the population consists of 700 males and 300 females:
*   **Step 1:** Convert the non-homogeneous population into two homogeneous strata: Males (700) and Females (300).
*   **Step 2:** Draw 70 males and 30 females randomly from their respective groups to form the final sample of 100. 

**Merits / Advantages**
*   **Proportionate Representation:** Ensures that all strata of the society are perfectly represented in the study. 
*   **Prevents Bias:** Guarantees that no category or minority group is under-represented or over-represented.
*   **Superiority:** It yields a much **more representative sample** and offers **greater accuracy** compared to simple random sampling when dealing with large, diverse populations.

---

### **Mnemonic to Remember**
To remember the core features of Stratified Random Sampling, just remember the word **S-T-R-A-T-A**:
*   **S** – **S**plit the population into groups.
*   **T** – **T**raits define the groups (e.g., age, sex, religion).
*   **R** – **R**andom selection is done within each group.
*   **A** – **A**ccuracy is significantly higher.
*   **T** – **T**otal proportional representation is achieved.
*   **A** – **A**voids under/over-representation of any group.

---

### **Clinical & Public Health Relevance**
In public health surveys (e.g., assessing the prevalence of diabetes or hypertension), populations naturally vary by key demographic factors like age, gender, and socioeconomic status. Because disease patterns often differ drastically across these variables, using stratified random sampling guarantees that researchers can analyze data by these specific characteristics. For instance, it allows health administrators to accurately compare the burden of disease between different religions, occupations, or age groups without the risk of accidentally omitting a smaller subgroup from the sample.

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
