---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 237
---

# Intraembryonic Coelom

### Formation of the Intraembryonic Coelom

The Intraembryonic Coelom (IEC) is the primordial body cavity that appears during the 3rd to 4th week of intrauterine life. It serves as the precursor to the major serous cavities of the human body.

*   **Origin:** Small isolated clefts or cavities appear within the [[Lateral Plate Mesoderm]] on either side of the developing [[Notochord]] and neural tube.
*   **Coalescence:** These small cavities rapidly merge to form a single, large, horseshoe-shaped (or inverted U-shaped) cavity.
*   **Splitting of the Mesoderm:** The formation of this cavity completely splits the Lateral Plate Mesoderm into two distinct layers:
    1.  **Somatopleuric Mesoderm (Parietal layer):** The layer in direct contact with the overlying surface ectoderm. It forms the body wall and the parietal layers of the serous membranes.
    2.  **Splanchnopleuric Mesoderm (Visceral layer):** The layer in direct contact with the underlying endoderm. It covers the developing gut tube and forms the visceral layers of the serous membranes.
*   **Early Communication:** Initially, the IEC is a closed cavity. However, it quickly opens and communicates with the Extraembryonic Coelom at the lateral edges of the embryonic disc. This temporary communication allows the diffusion of nutrients from the chorionic sac to the developing embryo.

> [!warning] Diagram Alert
> Horseshoe-shaped intraembryonic coelom within the lateral plate mesoderm showing early subdivision into pericardial, pericardioperitoneal, and peritoneal regions

### Subdivisions of the Intraembryonic Coelom 

Before the folding of the embryonic disc, the horseshoe-shaped Intraembryonic Coelom is divided into three continuous regions based on their anatomical position:

1.  **[[Pericardial Cavity]]:**
    *   Formed by the central, midline curve of the horseshoe.
    *   Located cranial to the Prochordal Plate and caudal to the Septum Transversum.
    *   The Heart Tubes develop in the splanchnopleuric floor of this cavity.
2.  **Pericardioperitoneal Canals:**
    *   Formed by the cranial parts of the two lateral limbs of the horseshoe.
    *   They connect the primitive pericardial cavity to the primitive peritoneal cavities.
    *   They lie dorsal to the Septum Transversum and on either side of the developing foregut.
3.  **Peritoneal Cavity:**
    *   Formed by the caudal parts of the two lateral limbs.
    *   These limbs are initially widely separated but communicate laterally with the Extraembryonic Coelom.

### Effects of Embryonic Folding

The rapid growth of the neural tube and somites forces the flat embryonic disc to fold craniocaudally (head and tail folds) and laterally, profoundly altering the position of the coelomic cavities:

*   **Head Fold:** Shifts the primitive Pericardial Cavity and the developing heart ventrally and caudally. The heart tube, originally in the floor of the cavity, rotates 180 degrees to occupy the roof. The Septum Transversum is repositioned caudal to the pericardial cavity.
*   **Lateral Folds:** Bring the two caudal limbs of the Intraembryonic Coelom together ventrally. They fuse in the midline to form a single, continuous Peritoneal Cavity, except in the cranial abdomen where it remains temporarily divided by the primitive gut tube and its mesenteries.

### Partitioning of the Intraembryonic Coelom

As the embryo grows, the continuous coelomic tract must be partitioned into separate, definitive body cavities (pericardial, pleural, and peritoneal). This is achieved by the formation of specific membranous partitions within the Pericardioperitoneal Canals.

As the Lung Bud invaginates from the foregut into the medial wall of each pericardioperitoneal canal, the canal expands rapidly to form the Pleural Cavity. Two pairs of membranous ridges emerge from the lateral walls to seal off the cavities:

#### 1. Pericardiopleural Membrane (Cranial Fold)
*   **Location:** Develops above the expanding Lung Bud.
*   **Function:** Grows medially to separate the Pleural Cavity from the Pericardial Cavity.
*   **Contents:** Contains the Common Cardinal Vein and the [[Phrenic Nerve]].
*   **Fate:** Fuses with the mesoderm of the foregut to complete the fibrous pericardium, definitively separating the heart from the lungs.

#### 2. Pleuroperitoneal Membrane (Caudal Fold)
*   **Location:** Develops below the expanding Lung Bud.
*   **Function:** Grows medially and ventrally to close the pleuroperitoneal openings, separating the Pleural Cavity from the Peritoneal Cavity.
*   **Fate:** Fuses with the Septum Transversum and the dorsal [[Mesentery]] of the esophagus. It makes a vital contribution to the development of the definitive [[Diaphragm]].

> **Mnemonic:** 
> **P**rotect the **P**arts: 
> The **P**leuro**P**ericardial membrane protects the **Heart** (closes the Pericardium).
> The **P**leuro**P**eritoneal membrane protects the **Belly** (closes the Peritoneum/forms Diaphragm).

### Formation of Mesenteries and Mesothelium

*   **Mesothelium:** The mesodermal cells lining the intraembryonic coelom differentiate into a single layer of flattened epithelial cells called mesothelium. This provides the smooth, friction-free surface of the serous membranes (peritoneum, pleura, and pericardium).
*   **Mesentery:** Formed where the splanchnopleuric mesoderm layers of the two sides meet. A mesentery is a double-layered fold of visceral peritoneum that suspends the primitive gut tube from the body wall, providing a conduit for blood vessels, nerves, and lymphatics.
*   **Loss of Extraembryonic Communication:** The Peritoneal Cavity remains continuous with the Extraembryonic Coelom at the umbilicus to accommodate the physiological herniation of the midgut. By the 10th week, as the midgut returns to the abdomen, this communication is permanently obliterated.

### Summary of Serous Cavity Derivatives

| Embryonic Structure | Definitive Adult Derivative |
| :--- | :--- |
| **Midline IEC (Cranial)** | Pericardial Cavity |
| **Pericardioperitoneal Canals** | Pleural Cavity (bilateral) |
| **Caudal lateral limbs of IEC** | Peritoneal Cavity |
| **Somatopleuric Mesoderm** | Parietal Pericardium, Parietal Pleura, Parietal Peritoneum |
| **Splanchnopleuric Mesoderm** | Visceral Pericardium (Epicardium), Visceral Pleura, Visceral Peritoneum |

> [!warning] Diagram Alert
> Transverse and sagittal views showing the expansion of the pleural cavities and the closure of the pleuropericardial and pleuroperitoneal openings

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
