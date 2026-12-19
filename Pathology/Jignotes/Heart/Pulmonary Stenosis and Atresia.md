---
status: pending
tags: []
subject: Pathology
topic: Heart
up: 402
---

# Pulmonary Stenosis and Atresia

**Overview**
[[Pulmonary stenosis]] and pulmonary atresia are major forms of **Obstructive Congenital Heart Disease**. Together, these anomalies account for approximately **5-7%** of all cases of [[congenital heart disease]] (CHD). 

#### 1. Pulmonary Stenosis
*   **Pathology:** Characterized by a narrowing of the outflow tract from the right ventricle, which restricts the physiological flow of blood to the [[Anantomical development of lungs|lungs]].
*   **Epidemiology:** It is the **commonest form** of obstructive CHD.
*   **Clinical Context:** 
    *   It can present as an **isolated defect**.
    *   It frequently occurs as a primary structural component of **[[Pathology/Jignotes/Heart/Tetralogy of Fallot|Tetralogy of Fallot]]** (TOF).

#### 2. Pulmonary Atresia
*   **Pathology:** A more severe morphological defect where there is **no communication** between the right ventricle and the lungs due to an imperforate or absent pulmonary valve.
*   **Hemodynamic Alteration:** Because the normal forward flow of blood is completely obstructed, the [[blood]] bypasses the right ventricle entirely. 
*   **Compensatory Mechanism:** Survival depends on the blood shunting from the right side of the heart to the left side through an **interatrial defect** (such as an atrial septal defect or [[patent foramen ovale]]) to enter the systemic circulation.

> [!warning] Diagram Alert
> anatomical illustration comparing normal right ventricular outflow with pulmonary stenosis showing a narrowed valve, and pulmonary atresia showing a completely closed valve with compensatory right-to-left shunting through an interatrial defect

#### Comparative Summary

| Feature | Pulmonary Stenosis | Pulmonary Atresia |
| :--- | :--- | :--- |
| **Morphological Defect** | Narrowed but patent outflow tract | Completely closed/imperforate outflow tract |
| **Right Ventricle to Lung Communication** | Present, but restricted | Absent |
| **Hemodynamic Consequence** | Reduced flow to pulmonary arteries | Blood completely bypasses the right ventricle via an interatrial defect |
| **Clinical Association** | Often part of Tetralogy of Fallot | Requires an obligatory shunt for viability |

> **Mnemonic for Obstructive Congenital Heart Diseases:**
> Remember that a **CAP** blocks the flow:
> *   **C** - [[Coarctation of aorta]]
> *   **A** - [[Aortic stenosis]] and atresia
> *   **P** - **Pulmonary stenosis** and **pulmonary atresia**

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
