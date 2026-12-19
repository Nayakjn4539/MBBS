---
status: Exam
tags: []
subject: Community medicine
topic: Principles Of Epidemiology And Epidemiological Methods
up: 44
---

# Sullivan index

### **Sullivan's Index**

**Sullivan's Index** (also widely known as **<u>Disability-Free Life Expectancy</u>** or **DFLE**) is a highly advanced indicator used in epidemiology and public health to measure the quality of life, rather than just the quantity of years lived. 

#### **Definition & Formula**
It is defined as the expectation of life *free of disability*. It is calculated by subtracting the probable duration of bed disability and inability to perform major activities from the overall life expectancy.

**Formula:**
> **Sullivan's Index = Total Life Expectancy – Probable Duration of Disability**

#### **Key Characteristics and Significance**
1. **Incorporates Both Morbidity and Mortality:** It is considered the simplest index of health that successfully incorporates both morbidity (sickness/disability) and mortality (death) into a single measurement.
2. **Measures Healthy State:** It calculates the number of remaining years, at a particular age, which an individual can expect to live in a *healthy, independent state*.
3. **Advanced Indicator:** It is currently regarded as one of the most advanced indicators available to assess the true health status of a population.
4. **Direct Measurement:** It acts as a direct indicator of the health and well-being of a community.
5. **Age Structure Independent:** It reflects the current health adjusted for mortality levels, making it independent of the population's age structure.

#### **Example**
In the USA in 1965:
*   Total Expectation of Life = 70.2 years
*   Expectation of Life Free of Disability (Sullivan's Index) = 64.9 years.
*(This means that an average person was expected to spend approximately 5.3 years living with a disability).*

---

### **Comparative Table: Life Expectancy vs. Sullivan's Index**

| **Feature** | **Life Expectancy** | **Sullivan's Index (DFLE)** |
| :--- | :--- | :--- |
| **What it measures** | Quantity of life (Total years lived) | Quality of life (Years lived in good health) |
| **Nature of Indicator** | Mortality indicator | Morbidity & Mortality indicator |
| **Includes Disability?** | Yes, years lived with disability are counted | No, years lived with disability are subtracted |

---

### **Mnemonics to Remember Sullivan's Index**

**Funny Mnemonic:** *"**SULLIVAN** **S**ubtracts **S**ick days to **S**ee **S**uper **S**eniors!"*

**Feature Mnemonic: SULLIVAN**
*   **S**ubtracts disability from life expectancy
*   **U**seful for measuring morbidity and mortality
*   **L**ife expectancy is the base parameter
*   **L**eaves you with healthy years
*   **I**ndependent of age structure
*   **V**ery advanced community indicator
*   **A**ssesses quality, not just quantity 
*   **N**et Disability-Free Life Expectancy (DFLE)

---

### **Clinical & Public Health Relevance**
As modern medicine advances, people are living longer, but this increased lifespan often comes with chronic non-communicable diseases (like diabetes, stroke, or osteoarthritis) that cause long-term disability. Sullivan's Index is highly relevant for policymakers and health administrators because it shifts the focus from simply **"adding years to life"** to **"adding life to years."** It helps governments allocate resources toward rehabilitation, geriatric care, and tertiary prevention to ensure the aging population remains functional and independent. 

> [!warning] Diagram Alert
> A horizontal timeline or bar chart representing "Total Life Expectancy". The bar should be divided into two distinct colored sections: a large green section labeled "Sullivan's Index (Healthy Years)" and a smaller red section at the end labeled "Duration of Bed Disability / Inability to perform activities".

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
