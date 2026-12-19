---
status: pending
tags: []
subject: Community medicine
topic: Environment And Health
up: 476
---

### **Break Point Chlorination**

**Definition**
**Break-point chlorination** is the point at which the *chlorine demand* of the water is completely met. If any further chlorine is added beyond this specific point, it appears entirely as **free residual chlorine** (HOCl and OCl-), which is a highly potent disinfectant. 

*Note: **Chlorine demand** is the amount of chlorine required to kill bacteria, oxidize organic matter, and neutralize any ammonia present in the water.*

---

### **Mechanism and Principle**
When chlorine is initially added to water containing ammonia and organic matter, it forms **chloramines** (combined chlorine). Chloramines are relatively weak disinfectants and do not have the same efficiency as free chlorine. 

As the dose of chlorine is progressively increased, it paradoxically causes a *reduction* in the residual chlorine. This drop occurs because the added chlorine is actively destroying the previously formed chloramines. Once all combined chlorines have been completely destroyed, the residual chlorine level hits its lowest point—this is the **Break-Point**. Any chlorine added after this point leads to a proportional rise in free residual chlorine.

This method achieves the exact same results as superchlorination but in a highly rational and calculated manner, and is therefore considered a form of **controlled superchlorination**.

---

### **Phases of Chlorination**
The process of break-point chlorination occurs in four distinct phases:

1. **Phase I (Formation):** Formation of chloramines and chloro-organic compounds.
2. **Phase II (Destruction):** Destruction of chloramines by the addition of more chlorine, leading to a sudden drop in residual chlorine.
3. **Phase III (Break-Point):** The exact point where all combined chlorine is destroyed, and the chlorine demand is fully satisfied.
4. **Phase IV (Accumulation):** Accumulation of **free residual chlorine** (which provides a sustained margin of safety).

> [!warning] Diagram Alert
> Line graph demonstrating the phases of chlorination curve, plotting 'Chlorine added (ppm)' on the X-axis against 'Chlorine residual (ppm)' on the Y-axis. The graph should highlight the initial rise, the subsequent distinct dip (destruction phase), the lowest valley representing the 'Break-Point', and the final steady linear rise representing free residual chlorine

---

### **Mnemonic to Remember the Phases**
To easily remember the sequential phases of chlorination: 
**F**at **D**ogs **B**ite **A**lways!
*   **F** – **F**ormation of chloramines (Phase I)
*   **D** – **D**estruction of chloramines (Phase II)
*   **B** – **B**reak-point appearance (Phase III)
*   **A** – **A**ccumulation of free residual chlorine (Phase IV)

---

### **Summary Table: Break-Point Chlorination Dynamics**

| Phase | Added Chlorine Action | Residual Chlorine Level | Disinfectant Quality |
| :--- | :--- | :--- | :--- |
| **Phase I** | Reacts with ammonia | Rises (Combined chlorine) | Weak |
| **Phase II** | Oxidizes chloramines | Falls sharply | Weak |
| **Phase III** | Chlorine demand met | Hits the lowest trough (**Break-Point**) | None |
| **Phase IV** | Remains unreacted | Rises proportionally (**Free chlorine**) | **Highly Potent** |

---

### **Clinical & Public Health Relevance**
*   **Gold Standard for Large Supplies:** Break-point chlorination is the standard and most rational method of chlorination used for large municipal water supplies.
*   **Margin of Safety:** The primary goal of reaching the break-point is to successfully add sufficient chlorine so that at least **0.5 ppm of free residual chlorine** is maintained for a contact period of **1 hour**. 
*   **Epidemic Prevention:** This residual chlorine acts as a sustained protective shield against any subsequent microbial contamination that might occur downstream during storage and distribution, thereby preventing outbreaks of lethal water-borne diseases like *Cholera, Typhoid, and Hepatitis A*.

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
