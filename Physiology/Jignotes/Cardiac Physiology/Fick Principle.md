---
status: pending
tags: []
subject: Physiology
topic: Cardiac Physiology
up: 205
---

# Fick Principle

### Definition and Core Concept
The Fick Principle is a fundamental concept in cardiovascular physiology based on the law of conservation of mass. It states that the amount of a substance taken up by an organ (or the entire body) per unit of time is equal to the arteriovenous difference in the concentration of that substance multiplied by the blood flow to the organ. 

In clinical practice, the Fick Principle is primarily used as the gold standard method to calculate [[cardiac output]] (the volume of blood pumped by the heart per minute) by measuring the body's oxygen consumption.

### The Fick Equation
The general mathematical representation of the Fick Principle for determining blood flow is:
**Blood Flow (Q)** = **Amount of substance taken up / Arteriovenous difference**

When applied specifically to determine cardiac output using oxygen as the indicator substance, the formula is:
**Cardiac Output (CO)** = **Oxygen consumption / ($[O_2]_a$ - $[O_2]_v$)**

*   **CO**: Cardiac Output in L/min.
*   **Oxygen consumption ($q_2$)**: The amount of oxygen utilized by the whole body per minute (mL/min).
*   **$[O_2]_a$**: Oxygen concentration in the arterial blood (mL/L).
*   **$[O_2]_v$**: Oxygen concentration in the mixed venous blood (mL/L).

### Clinical Measurement Parameters
To accurately calculate cardiac output using this method, three specific physiological variables must be collected.

| Parameter | Clinical Definition | Method of Measurement / Sampling Site |
| :--- | :--- | :--- |
| **Oxygen consumption** | Total $O_2$ used by the body's tissues per minute. | Calculated by measuring the volume and oxygen content of expired air over a given interval. |
| **Arterial $O_2$ Content ($[O_2]_a$)** | $O_2$ concentration leaving the lungs. | Sampled via peripheral arterial puncture (e.g., radial artery). Peripheral arterial blood is essentially identical in oxygen composition to blood in the pulmonary vein. |
| **Mixed Venous $O_2$ Content ($[O_2]_v$)** | Average $O_2$ concentration returning to the lungs. | Sampled from the right ventricle or pulmonary artery using cardiac catheterization. This ensures the blood is a true "mixed" sample from all systemic veins before it is re-oxygenated. |

> [!warning] Diagram Alert
> diagram illustrating the fick principle showing oxygen consumption in the alveolus and blood flow from the pulmonary artery to the pulmonary vein

### Advantages and Limitations
*   **Advantages:** It is highly accurate and is often considered the reference standard against which other methods of measuring cardiac output (such as the indicator dilution method or thermodilution) are compared.
*   **Limitations:** The procedure is highly invasive. Obtaining a true mixed venous blood sample requires cardiac catheterization (e.g., insertion of a long, flexible catheter through a peripheral vein into the pulmonary artery), which carries inherent clinical risks and restricts its routine use to critical care or diagnostic settings.

***

**Mnemonic to remember the Fick Equation for Cardiac Output:**
**"CO = CO / A-V"**
**C**ardiac **O**utput = **C**onsumption of **O**xygen divided by the **A-V** (Arterio-Venous) oxygen difference!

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
