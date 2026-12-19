---
status: pending
tags: []
subject: Obstetrics
topic: The Fetus
up: 30
---

# Changes of Fetal Circulation at Birth

*Note: The detailed physiological mechanisms described below elaborate on the topic of [[fetal circulation]] changes listed in the sources, incorporating standard external medical knowledge to provide a comprehensive understanding. Independent verification of this supplementary information is recommended.*

The transition from fetal circulation to adult-type circulation begins immediately at birth and is triggered by two major events: the clamping of the umbilical cord and the expansion of the [[Anantomical development of lungs|lungs]] with the first breath.

#### Triggers for Circulatory Transition
*   **Clamping of the umbilical cord:** Removes the low-resistance placental circuit, causing an immediate and significant rise in systemic vascular resistance (SVR) and aortic pressure.
*   **First breath and lung expansion:** The influx of oxygen and the mechanical expansion of the [[alveoli]] cause a dramatic fall in pulmonary vascular resistance (PVR).
*   **Shift in pressure gradients:** Due to the changes in SVR and PVR, the pressure in the left atrium becomes higher than the pressure in the right atrium, fundamentally reversing the fetal pressure dynamics. 

#### Closure of Fetal Vascular Shunts
The successful adaptation to extrauterine life depends on the closure of three primary fetal shunts and two sets of umbilical vessels.

**1. Closure of the Foramen Ovale**
*   **Mechanism:** In utero, the foramen ovale allows blood to shunt from the right to the left atrium. After birth, the sudden drop in PVR increases pulmonary blood flow, which greatly increases venous return to the left atrium. Simultaneously, cord clamping decreases venous return to the right atrium.
*   **Functional Closure:** Occurs *immediately* at birth as the increased left atrial pressure pushes the septum primum against the septum secundum, snapping the valve shut.
*   **Anatomical Closure:** Occurs gradually over months to years through tissue proliferation, fusing the septa and leaving the fossa ovalis.

**2. Closure of the Ductus Arteriosus**
*   **Mechanism:** The ductus arteriosus connects the pulmonary artery to the aorta during fetal life. At birth, it constricts due to two primary factors:
    *   *Increased oxygen tension:* High PO2 from breathing causes direct contraction of the ductal smooth muscle.
    *   *Decreased [[prostaglandins]]:* The removal of the placenta (a major source of prostaglandin E2) and increased metabolism of prostaglandins by the newly functioning lungs withdraw the vasodilatory signals that kept the ductus open.
*   **Functional Closure:** Occurs within 10 to 15 hours after birth.
*   **Anatomical Closure:** Takes 2 to 3 weeks, eventually fibrosing to become the ligamentum arteriosum.

**3. Closure of the Ductus Venosus**
*   **Mechanism:** The ductus venosus shunts highly oxygenated blood from the umbilical vein directly into the inferior vena cava, bypassing the liver. 
*   **Functional Closure:** Occurs within minutes of umbilical cord clamping, as blood flow from the umbilical vein ceases. The sphincter mechanism of the ductus constricts.
*   **Anatomical Closure:** Takes about 3 to 7 days, leaving a fibrous band known as the ligamentum venosum.

**4. Closure of the Umbilical Vessels**
*   **Umbilical Arteries:** Constrict almost immediately after birth to prevent fetal blood loss, stimulated by thermal, mechanical, and oxygen changes. They anatomically obliterate over a few months to become the medial umbilical ligaments.
*   **Umbilical Vein:** Remains patent for a short period after the arteries close, allowing blood from the compressed placenta to drain into the newborn if delayed clamping is practiced. It eventually collapses and fibroses to become the ligamentum teres hepatis (round ligament of the liver).

> [!warning] Diagram Alert
> flowchart showing the transition of fetal circulation at birth, including the clamping of the umbilical cord, expansion of the lungs, pressure changes in the heart chambers, and the subsequent closure of the foramen ovale, ductus arteriosus, and ductus venosus

#### Mnemonic for Fetal Remnants
To easily remember the adult remnants of fetal structures, recall:
**"All Vessels Must Turn Very Vague And Aimless"**
*   **A**rteries (Umbilical) → **M**edial umbilical ligaments
*   **V**ein (Umbilical) → Ligamentum **T**eres hepatis
*   Ductus **V**enosus → Ligamentum **V**enosum
*   Ductus **A**rteriosus → Ligamentum **A**rteriosum

#### Summary of Fetal Circulation Remnants

| Fetal Structure | Function in Utero | Postnatal Remnant |
| :--- | :--- | :--- |
| **Foramen ovale** | Shunts blood from right to left atrium | **Fossa ovalis** |
| **Ductus arteriosus** | Shunts blood from pulmonary trunk to aorta | **Ligamentum arteriosum** |
| **Ductus venosus** | Shunts blood from umbilical vein to IVC | **Ligamentum venosum** |
| **Umbilical vein** | Carries oxygenated blood from placenta to fetus | **Ligamentum teres hepatis** |
| **Umbilical arteries** | Carry deoxygenated blood from fetus to placenta | **Medial umbilical ligaments** |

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
