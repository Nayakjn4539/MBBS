---
status: pending
tags: []
subject: Physiology
topic: Cardiac Physiology
up: 232
---

# Fetal Circulation

### Fetal Circulation Overview

The fetal circulation is fundamentally different from postnatal circulation. The primary distinction is that the fetal lungs are functionally inactive; therefore, the [[Human Chorionic Gonadotropin|fetus]] derives its oxygen and vital nutrients exclusively from the maternal circulation via the placenta. This necessitates specific anatomical adaptations to efficiently route oxygenated blood to essential organs (like the developing brain and heart) while bypassing the collapsed lungs.

> [!warning] Diagram Alert
> Schematic flowchart showing the pathway of blood flow in fetal circulation, highlighting the placenta, umbilical vessels, and the three major anatomical shunts

### Specialized Fetal Shunts and Vessels

The fetal cardiovascular system utilizes three major vascular shunts and specialized umbilical vessels to direct blood flow efficiently.

| Structure | Function in Fetus | Postnatal Remnant |
| :--- | :--- | :--- |
| **Umbilical vein** | Carries oxygen-rich blood from the placenta to the fetus. | Ligamentum teres hepatis |
| **Ductus venosus** | Shunts blood from the umbilical vein directly into the inferior vena cava, bypassing the hepatic circulation. | Ligamentum venosum |
| **Foramen ovale** | Opening in the interatrial septum that shunts highly oxygenated blood from the right atrium directly to the left atrium. | Fossa ovalis |
| **Ductus arteriosus** | Shunts mostly deoxygenated blood from the pulmonary artery directly into the descending aorta, bypassing the inactive fetal lungs. | Ligamentum arteriosum |
| **Umbilical arteries** | Two vessels that carry deoxygenated blood and waste from the fetal systemic circulation back to the placenta. | Medial umbilical ligaments |

*Mnemonic for the 3 main shunts:* **V**ery **O**bvious **A**daptations (**V**enosus, **O**vale, **A**rteriosus). 

### Course of Fetal Blood Flow

The pathway of blood guarantees that the most highly oxygenated blood preferentially reaches the developing brain and heart muscle.

1. **From Placenta to Heart:** Oxygenated blood travels from the placenta through the single umbilical vein.
2. **Hepatic Bypass:** Most of this blood bypasses the liver via the ductus venosus and empties into the inferior vena cava (IVC).
3. **Right Atrium to Left Atrium:** In the right atrium, the large volume of oxygen-rich blood from the IVC is preferentially directed across the atrial septum through the foramen ovale into the fetal left atrium.
4. **Systemic Distribution:** In the left atrium, this blood joins a small amount of venous return from the lungs and is pumped by the left ventricle into the ascending aorta.
5. **Preferential Brain Supply:** Most of the blood in the ascending aorta goes to the fetal head, upper thorax, and upper extremities, ensuring optimal oxygen delivery to the developing brain.
6. **Right Ventricle and Pulmonary Bypass:** Deoxygenated blood returning from the upper body via the superior vena cava enters the right atrium, flows into the right ventricle, and is pumped into the pulmonary trunk. Because the fetal lungs are collapsed, the pulmonary vascular resistance is very high. Consequently, the major fraction of this blood is shunted through the ductus arteriosus directly into the descending aorta.
7. **Return to Placenta:** Blood in the descending aorta supplies the lower body, and a large portion flows via the two umbilical arteries back to the placenta for reoxygenation and waste removal.

*(Note: In the fetus, the amount of blood pumped by the left ventricle is approximately half that pumped by the right ventricle.)*

### Changes in Circulation at Birth

Immediately upon birth, profound physiological changes permanently alter the cardiovascular hemodynamics:

*   **Lung Expansion:** The first breath expands the [[Anantomical development of lungs|lungs]], which drastically decreases pulmonary vascular resistance and increases pulmonary blood flow.
*   **Closure of Foramen Ovale:** Increased pulmonary venous return raises pressure in the left atrium. Concurrently, the cessation of umbilical flow decreases pressure in the right atrium. This pressure reversal physically pushes the septum primum against the septum secundum, functionally closing the foramen ovale.
*   **Closure of Ductus Arteriosus:** The sudden increase in arterial oxygen tension and a decrease in local circulating prostaglandins cause the smooth muscle of the ductus arteriosus to constrict, leading to its functional closure.
*   **Loss of Placental Circuit:** Clamping the umbilical cord removes the low-resistance [[placental circulation]], leading to a sharp rise in systemic vascular resistance and the subsequent closure of the umbilical vein, ductus venosus, and umbilical arteries.

### Applied Physiology

*   **[[Patent Ductus Arteriosus]] (PDA):** A condition characterized by the failure of the ductus arteriosus to close after birth. Because systemic resistance is now higher than pulmonary resistance, this results in a left-to-right shunt (from the high-pressure aorta to the lower-pressure pulmonary artery), which can lead to [[pulmonary hypertension]] and [[heart failure]] if left untreated.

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
