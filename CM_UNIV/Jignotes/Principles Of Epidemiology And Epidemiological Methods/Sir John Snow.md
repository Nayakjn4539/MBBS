---
status: pending
tags: []
subject: Community medicine
topic: Principles Of Epidemiology And Epidemiological Methods
up: 49
---

# Sir John Snow

### **Sir John Snow (1813–1858)**

Sir John Snow is one of the most celebrated figures in the history of medicine and public health. He is universally recognized as the **Father of Epidemiology**, the **Father of Modern Epidemiology**, and the **Father of Field Epidemiology**. 

#### **Key Contributions to Epidemiology & Public Health**
His most notable work revolves around the study of the **Asiatic Cholera Epidemic in London (1848–1854)**, where he established the link between cholera and contaminated drinking water long before the birth of the bacteriological era or the discovery of the germ theory.

**1. The Use of Spot Maps (Descriptive Epidemiology)**
*   During the 1854 cholera outbreak in the Golden Square district of London, Snow pioneered the use of the **Spot Map** to record the geographical distribution of fatal cases.
*   By plotting the cases, he observed a clear *clustering* around a specific common water source: the **Broad Street Pump**.
*   He also noted that people residing in areas obtaining water from alternative sources had remarkably fewer cases, strengthening his hypothesis.

**2. The "Grand Experiment" (A Natural Experiment)**
*   Snow conducted a classic **Natural Experiment** by studying two randomly mixed populations in London who were identical in all socio-economic respects, differing *only* in their source of household water supply.
*   This experiment conclusively proved that cholera was a water-borne disease.

| **Water Supply Company** | **Water Source** | **Cholera Mortality** |
| :--- | :--- | :--- |
| **Lambeth Company** | River Thames, *well above* London (Unpolluted) | Very Low (37 per 10,000 houses) |
| **Southwark & Vauxhall Co.** | Sewage-polluted water basin | Extremely High (315 per 10,000 houses) |

**3. The Public Health Intervention**
*   Based on his findings, Snow took a simple yet highly effective public health action: **he removed the handle of the incriminated Broad Street pump**. 
*   This single action successfully aborted the explosive propagated outbreak. 

#### **Other Medical Contributions**
*   **Anesthesia:** Apart from his epidemiological work, John Snow was a prominent physician who studied and calculated the precise dosages for the use of **ether and chloroform** as surgical anesthesia.

---

> [!warning] Diagram Alert
> Spot map of Asiatic cholera in London showing the clustering of fatal cholera cases around the Broad Street pump

---

#### **Epidemiological & Clinical Relevance**
Sir John Snow's methodology laid the exact foundation for modern field epidemiology. He practically demonstrated how to investigate an epidemic by measuring disease frequency, mapping its distribution (Place distribution), formulating a hypothesis, and testing it via a natural experiment without even knowing the causative agent (*Vibrio cholerae* was discovered much later by Robert Koch in 1885). 

#### **Mnemonic to Remember Sir John Snow's Achievements**
Just remember the word **SNOW**:
*   **S** - **S**pot maps used for the first time.
*   **N** - **N**atural experiment (The Grand Experiment).
*   **O** - **O**utbreak aborted by removing the pump handle.
*   **W** - **W**ater-borne transmission of Cholera established.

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
