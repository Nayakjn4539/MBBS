---
status: pending
tags: []
subject: Community medicine
topic: Health Information And Basic Medical Statistics
up: 575
---

# Describe stratified sampling and its purpose

### **Stratified Random Sampling**

**Definition and Concept**
Stratified random sampling is a type of probability sampling technique specifically employed when the study population is **non-homogeneous** (heterogeneous). 

In this method, the entire population is deliberately divided into distinct, well-defined, and **homogeneous groups or classes known as _strata_**. Once the population is compartmentalized, a sample is drawn at random from each individual stratum, strictly **in proportion to its size** within the total population.

**Basis of Stratification**
The strata are created based on specific, pre-defined characteristics of the population, such as:
*   Age groups
*   Sex / Gender
*   Religion (e.g., Hindus, Muslims, Christians)
*   Socioeconomic status or Social class
*   Educational levels.

**Steps to Conduct Stratified Sampling**
1.  Identify the target population and recognize its non-homogeneous nature.
2.  Select the characteristic (e.g., sex) for stratification.
3.  Divide the population into homogeneous *strata* based on the selected characteristic.
4.  Calculate the proportionate size of each stratum relative to the whole population.
5.  Use simple random sampling within each stratum to pick the required number of subjects.

---

### **Purpose and Advantages**

1.  **Exact Representation:** It secures a proportionate and representative sample from every single stratum of the society, ensuring that no category is under-represented or over-represented.
2.  **Increased Precision:** The main objective of stratified sampling is to **increase precision** and yield greater accuracy compared to simple random sampling, particularly in large, non-homogeneous populations.
3.  **Targeted Analysis:** It is incredibly useful when the investigator is specifically interested in analyzing data by a certain characteristic of the population that is not equally distributed in the universe.

---

### **Practical Example**
Imagine you need to draw a sample of 100 individuals to estimate the average hemoglobin levels in a town of 1,000 people. 
*   **The Problem:** The population has 700 males and 300 females. A simple random sample might accidentally pick 90 males and 10 females, skewing the hemoglobin data.
*   **The Stratified Solution:** First, convert the non-homogeneous population into two homogeneous *strata* (Males and Females). Then, draw exactly 70 males and 30 females randomly from their respective groups. The resulting sample is perfectly proportionate.

---

### **Clinical & Public Health Relevance**
In public health surveys, certain diseases predominantly affect specific socio-demographic groups (e.g., cervical cancer screening by socioeconomic class). If a Medical Officer of Health wants to assess the prevalence of a lifestyle disease like hypertension across a district, using stratified sampling (stratifying by rural vs. urban or by age groups) ensures the final data accurately reflects the actual disease burden of the entire community without demographic bias. 

---

### **Mnemonic to Remember**
To remember the key features of Stratified Sampling, remember the word **STRIPES**:
*   **<u>S</u>**eparate into strata
*   **<u>T</u>**raits define the strata (age, sex, religion)
*   **<u>R</u>**andom selection *within* each stratum
*   **<u>I</u>**ncreased precision
*   **<u>P</u>**roportionate to population size
*   **<u>E</u>**xact representation of all groups
*   **<u>S</u>**uperior to simple random sampling for heterogeneous data

---

> [!warning] Diagram Alert
> A flowchart illustrating a large, mixed heterogeneous population (represented by mixed colored dots: red, blue, and green) being divided into three distinct homogeneous boxes (strata) based on color. Arrows then show a proportionate number of dots being randomly extracted from each of the three boxes to form a perfectly representative smaller sample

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
