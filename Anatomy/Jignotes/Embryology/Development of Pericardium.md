---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 247
---

# Development of Pericardium

### Embryological Origins of the Pericardium

The [[pericardium]] and the [[pericardial cavity]] develop from the cranial, midline portion of the [[intraembryonic coelom]] and its surrounding [[intraembryonic mesoderm]]. 

| Adult Structure | Embryological Derivative |
| :--- | :--- |
| **Pericardial cavity** | Cranial, midline part of the intraembryonic coelom. |
| **[[Fibrous pericardium]]** | Somatopleuric layer of intraembryonic mesoderm. |
| **Parietal layer of serous pericardium** | Somatopleuric layer of intraembryonic mesoderm. |
| **Visceral layer of serous pericardium** (Epicardium) | Splanchnopleuric layer of intraembryonic mesoderm (specifically the myoepicardial mantle). |

> **Mnemonic:** 
> **S**omatopleuric mesoderm forms the outer **S**ac (fibrous and parietal layers). 
> S**p**lanchnopleuric mesoderm forms the E**p**icardium (visceral layer).

### Formation and Positional Changes of the Pericardial Cavity

The establishment of the pericardial cavity is heavily dependent on the folding of the embryonic disc during the 4th week of intrauterine life.

*   **Before the Head Fold:** The primitive pericardial cavity and the cardiogenic area lie at the extreme cranial end of the embryonic disc, positioned anterior (cranial) to the prochordal plate and the septum transversum. The primitive heart tubes develop in the splanchnopleuric floor of this cavity.
*   **After the Head Fold:** Rapid longitudinal growth of the [[central nervous system]] causes the cranial end of the embryo to fold ventrally. This 180-degree rotation brings the pericardial cavity and the developing heart to the ventral side of the embryo, lying ventral to the foregut, caudal to the stomodeum, and cranial to the septum transversum. The heart tube now occupies the roof of the pericardial cavity.

> [!warning] Diagram Alert
> Sagittal and transverse sections showing the cephalocaudal folding of the embryo, illustrating the ventral shift of the pericardial cavity and heart tube relative to the foregut and septum transversum

### Partitioning from the Pleural Cavity

Initially, the pericardial cavity is continuous with the pericardioperitoneal canals (which will form the pleural cavities) and the peritoneal cavity. 

1.  **Appearance of Folds:** As the lung buds grow into the pericardioperitoneal canals, a pair of membranous ridges called the pericardiopleural folds appear on the cranial lateral walls of the canals. 
2.  **Formation of Membranes:** These folds expand medially to form the pleuropericardial membranes, effectively separating the primitive pericardial cavity from the expanding pleural cavities. 
3.  **Contents of the Membrane:** The pleuropericardial membrane contains two vital structures: the common cardinal vein and the [[phrenic nerve]]. 
4.  **Final Maturation:** As the pleural cavities rapidly expand ventrally into the body wall, the mesoderm of the body wall is split. The inner split portion over the pericardial cavity fuses with the pleuropericardial membrane to form the definitive fibrous pericardium. *This embryological process perfectly explains why the phrenic nerve runs directly over the outer surface of the adult fibrous pericardium*.

### Development of the Pericardial Sinuses

The heart tube initially invaginates the pericardial sac from its dorsal aspect and is temporarily suspended from the dorsal wall of the pericardial cavity by a double fold of splanchnopleuric mesoderm known as the dorsal mesocardium.

*   **Transverse Sinus of Pericardium:** The central portion of the dorsal mesocardium quickly undergoes localized breakdown and disappears. This creates a continuous, transverse communication right through the pericardial cavity between the right and left sides. With the subsequent folding of the heart tube, the arterial and venous ends are brought closer together, and this newly created space between them becomes the transverse sinus of pericardium.
*   **Oblique Sinus of Pericardium:** This sinus is a blind cul-de-sac formed completely by the complex reflection of the visceral pericardium onto the parietal pericardium. It is established as a direct consequence of the spatial rearrangement and expansion of the [[pulmonary veins]] and vena cavae as they enter the developing [[heart]]. 

### Congenital Anomalies of the Pericardium

*   **Congenital Absence of the Pericardium:** This is a rare anomaly that ranges from a small foraminal defect to complete absence of the fibrous pericardium. It is most commonly seen as a complete absence of the left side of the pericardium. Embryologically, this is thought to be caused by the premature atrophy of the left cardinal vein, which compromises the vascular nourishment to the developing left pleuropericardial membrane. This may lead to herniation of the left atrial appendage.
*   **Pericardial Cysts:** These are benign, encapsulated, fluid-filled sacs that form when a portion of the pericardium is pinched off during early development. They do not communicate with the pericardial cavity and are most frequently located at the right cardiophrenic angle.
*   **Pericardial Diverticula:** Similar to cysts, but these feature a herniation through a defect in the parietal layer of serous pericardium and maintain a communication with the true pericardial cavity. 
*   **Pentalogy of Cantrell:** A rare constellation of congenital malformations that includes the absence of the diaphragmatic portion of the pericardium, along with sternal defects, anterior diaphragmatic defects, abdominal wall defects, and congenital heart defects.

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
