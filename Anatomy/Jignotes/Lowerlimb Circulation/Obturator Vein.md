---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Circulation
up: 838
---

# Obturator Vein

*(Note: Certain specific details regarding the extra-pelvic tributaries and micro-venous formation of the obturator vein are not fully detailed in the provided sources and have been supplemented with general anatomical knowledge to provide a comprehensive medical note. You may want to independently verify the supplemented information).*

**Overview and Formation**
The obturator vein is a significant blood vessel involved in the venous drainage of the medial compartment of thigh and the pelvic region. It acts as the venous counterpart to the obturator artery.
*   **Origin:** It begins in the upper portion of the medial thigh, collecting deoxygenated blood from the adductor muscles and surrounding regional tissues. 
*   **Vessel Type:** It is classified as a deep vein of the lower limb and pelvic circulation.

### Anatomical Course and Relations
The obturator vein follows a distinct path from the lower limb into the pelvic cavity, maintaining close relationships with several key structures:

*   **Passage through the Obturator Canal:** The vein ascends from the medial thigh and enters the pelvic cavity by passing through the obturator canal. Within this canal, it travels alongside the obturator artery and the obturator nerve. 
*   **Pelvic Relations:** Once inside the pelvis, the obturator vein courses along the lateral pelvic wall. It is a critical lateral relation to the pelvic part of the [[ureter]]. 
*   **Sequential Lateral Relations to the Pelvic Ureter:** From superior to inferior, the structures lying lateral to the descending pelvic ureter include:
    1.  Fascia covering the obturator internus muscle
    2.  Superior vesical artery
    3.  Obturator nerve
    4.  Obturator artery
    5.  **Obturator vein**
    6.  Inferior vesical vein
    7.  Middle rectal artery

> [!warning] Diagram Alert
> pathway and relations of the obturator vein from the medial thigh to the internal iliac vein

### Drainage and Termination
*   **Tributaries:** Within the thigh, it receives muscular tributaries from the adductor group of muscles. Inside the pelvis, it may receive small pelvic tributaries before its termination.
*   **Termination:** The obturator vein terminates by draining directly into the internal iliac vein. This allows the venous blood from the medial aspect of the thigh to successfully return to the systemic circulation via the common iliac vein and ultimately the inferior vena cava.

### Clinical Anatomy
*   **Pelvic Surgery and Ligation:** Because of its close proximity to the lateral aspect of the pelvic ureter, extreme care must be taken during pelvic surgeries (such as lymph node dissections or hysterectomies) to avoid accidental ligation or injury to the obturator vein and its accompanying nerve and artery.
*   **Abnormal/Aberrant Obturator Vessels:** While more commonly discussed in relation to the artery, venous anastomoses in this region (such as a communicating vein between the inferior epigastric vein and the obturator vein) can pose significant bleeding risks during procedures like repairing a femoral hernia (e.g., the "Crown of Death" or *corona mortis* variant).

### Summary of the Obturator Vein

| Feature | Description |
| :--- | :--- |
| **Region Drained** | Medial compartment of the thigh and lateral pelvic wall |
| **Accompanying Structures** | Obturator artery and obturator nerve |
| **Key Foramen** | Obturator canal |
| **Termination** | Internal iliac vein |
| **Major Medial Relation** | Pelvic part of the ureter |

**Mnemonic**
To remember the structures lying **lateral** to the pelvic part of the ureter (including the obturator vein), use this simple mnemonic:
**F**ast **S**tudents **O**bserve **O**bturator **O**rgans **I**n **M**edicine
*   **F**ascia of obturator internus
*   **S**uperior vesical artery
*   **O**bturator nerve
*   **O**bturator artery
*   **O**bturator vein
*   **I**nferior vesical vein
*   **M**iddle rectal artery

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
