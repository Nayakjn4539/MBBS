---
status: pending
tags: []
subject: Community medicine
topic: Principles Of Epidemiology And Epidemiological Methods
up: 69
---

# Define spot map. Discuss its use in epidemiology

### **Definition of Spot Map**

A **<u>spot map</u>** (also known as a map diagram or shade map) is a graphical epidemiological tool prepared to visually depict the *geographical distribution* of the frequencies of a specific characteristic, such as disease cases or deaths, within a defined area. 

In a spot map, a single dot or mark represents a specific number of events (e.g., one dot may equal 1 case, or 1 dot may equal 10 attacks/deaths). 

> [!warning] Diagram Alert
> A spot map of a city street layout showing clustering of disease cases represented by colored dots heavily concentrated around a central environmental source, such as a water pump

### **Uses of Spot Maps in Epidemiology**

Spot maps are primarily used in **Descriptive Epidemiology** to analyze the *place distribution* of a disease. Their key applications include:

1. **Identifying Case Clustering:** If a spot map shows a "clustering" of cases in a specific geographic area, it strongly suggests a *common source of infection* or a shared environmental risk factor (e.g., contaminated water supply, food source, or air pollution). 
2. **Pinpointing the Index Case:** Spot maps are extremely useful in tracing the geographical origin of an outbreak to locate the index case (the first case to come to the attention of the investigator).
3. **Visualizing Local Variations:** They show at a glance the areas of high or low disease frequency, defining the exact boundaries and patterns of inner and outer city disease distribution.
4. **Formulating Etiological Hypotheses:** By analyzing the geographic distribution in relation to environmental factors, epidemiologists can derive clues about the source of the disease and its mode of spread.
5. **Differentiating Disease Variables:** The relative frequency of different disease outcomes can be indicated by utilizing different colors or marks (like O, X, +, or –) on the same map to distinguish between attacks and deaths.

---

### **Clinical Relevance & Classic Example**

The most famous application of the spot map was by **John Snow** (the Father of Modern Epidemiology) during the **1854 Cholera Epidemic** in the Golden Square district of London. 
* By placing a dot on a map for every fatal cholera case, he noticed a massive clustering of deaths around the **Broad Street water pump**. 
* This visual evidence allowed him to hypothesize that cholera was a water-borne disease long before bacteria were even discovered microscopically, leading to the removal of the pump handle and the abortion of the outbreak.

---

### **Key Features of a Spot Map**

| **Feature** | **Description** |
| :--- | :--- |
| **Primary Variable** | Place / Geographical location |
| **Data Type** | Qualitative or Quantitative (Discrete events) |
| **Visual Representation** | Dots, marks, or shading over a geographical map |
| **Main Epidemiological Use** | Detecting local variations, clustering, and common-source epidemics |

---

### **Mnemonic to Remember Uses of Spot Map**

To easily remember the uses of a spot map, just remember you need **MAPS** to find your way!

* **M** – **M**arks local variations and geographical distribution
* **A** – **A**nalyzes **C**lustering to find common sources of infection
* **P** – **P**inpoints the Index case
* **S** – **S**now’s classic Cholera investigation in Broad Street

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
