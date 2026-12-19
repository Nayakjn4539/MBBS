---
status: pending
tags: []
subject: Obstetrics
topic: The Fetus
up: 29
---

# The Fetal Circulation

#### **Overview of Fetal Circulation**
The fetal cardiovascular system is uniquely adapted to serve prenatal needs, primarily because the fetal lungs and liver are largely non-functional regarding gas exchange and metabolic processing. The placenta serves as the primary site for oxygenation, nutrient delivery, and waste removal. 
*   **Development:** The beating fetal heart can be visualized as cardiac activity on an ultrasound scan as early as the 4th week after [[fertilization]] (6th week of gestation).
*   **Blood Flow:** The fetoplacental blood flow at term is approximately 400 mL/min.

#### **The Path of Fetal Blood Flow**
The circulation of blood in the fetus involves a series of specialized vessels and shunts that ensure the most oxygenated blood reaches the developing fetal brain and heart. 

**1. From the Placenta to the Fetus**
*   **Oxygenated blood** travels from the placenta to the fetus via a single umbilical vein. 
*   This blood is relatively oxygen-rich, with an oxygen saturation of 70–80% and a PO2 of 30–40 mm Hg.

**2. Bypassing the Liver (Hepatic Circulation)**
*   Upon entering the fetal abdomen, the umbilical vein divides into two pathways: the ductus venosus and the portal sinus.
*   **The Major Pathway:** Most of the highly oxygenated blood flows directly through the ductus venosus, which acts as a shunt to bypass the liver tissue, emptying directly into the inferior vena cava.
*   **The Minor Pathway:** The remaining blood flows through the portal sinus to perfuse the liver and eventually drains into the inferior vena cava via the hepatic vein.

**3. Entering the Heart and Bypassing the Lungs**
*   The inferior vena cava carries a mixture of the oxygen-rich blood (from the ductus venosus) and **deoxygenated blood** returning from the lower half of the fetal body (below the diaphragm).
*   This mixed blood enters the right atrium.
*   *Note: While interpreting the anatomical diagram from the sources, standard medical physiology dictates that most of this oxygenated blood is directed by the Eustachian valve straight across the atrial septum through the foramen ovale into the left atrium. *
*   From the left atrium, blood passes into the left ventricle and is pumped into the ascending aorta to supply the highly oxygen-dependent head, brain, and upper extremities.

**4. Venous Return from the Upper Body**
*   Deoxygenated blood from the head and upper extremities returns to the right atrium via the superior vena cava.
*   This blood primarily flows into the right ventricle and is pumped into the pulmonary trunk.

**5. The Second Pulmonary Bypass**
*   Because the fetal lungs are fluid-filled and collapsed, pulmonary vascular resistance is very high. 
*   As a result, most of the blood in the pulmonary trunk bypasses the lungs by flowing through the ductus arteriosus directly into the descending aorta.

**6. Return to the Placenta**
*   The blood in the descending aorta supplies the lower body and viscera.
*   Finally, the deoxygenated blood is carried back to the placenta for re-oxygenation and waste removal through two umbilical arteries, which branch off the hypogastric arteries.
*   The blood in the umbilical arteries has an oxygen saturation of 50–60% and a PO2 of 20–25 mm Hg.

#### **Key Fetal Shunts**
The [[fetal circulation]] relies on three critical shunts to bypass organs that are not fully functional in utero. 

| Shunt | Function |
| :--- | :--- |
| **Ductus venosus** | Shunts highly oxygenated blood from the umbilical vein directly to the inferior vena cava, bypassing the liver. |
| **Foramen ovale** | An opening in the interatrial septum that allows blood to flow directly from the right atrium to the left atrium, bypassing the right ventricle and pulmonary circulation. |
| **Ductus arteriosus** | A vessel connecting the pulmonary trunk to the aorta, shunting blood away from the high-resistance fetal lungs. |

*Mnemonic to remember the order of the shunts in the direction of blood flow from the placenta:*
**V**ery **O**bvious **A**rrangement
*   **V**enosus (Ductus)
*   **O**vale (Foramen)
*   **A**rteriosus (Ductus)

#### **Changes at Birth**
At birth, the fetal circulation undergoes dramatic changes to adapt to extrauterine life, converting to the adult circulatory pattern. 
*   *Note: The exact physiological mechanisms of these changes (e.g., lung expansion decreasing pulmonary resistance, clamping of the cord increasing systemic resistance, and the functional closure of the shunts) are standard medical knowledge but are not explicitly detailed in the provided sources. You may want to independently verify the exact sequential steps of neonatal circulatory transition.*

> [!warning] Diagram Alert
> Schematic representation of the fetal circulation showing the placenta, umbilical vessels, hepatic circulation, ductus venosus, heart chambers, foramen ovale, and ductus arteriosus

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
