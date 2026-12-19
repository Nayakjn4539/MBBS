---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 72
---

# Blood

### General Properties of Blood

Blood is a specialized, opaque fluid connective tissue that circulates through the cardiovascular system. It possesses distinct physical and hydrodynamic properties:
*   **Viscosity:** Greater than water, with a mean relative viscosity of 4.75 at 18 °C.
*   **Specific Gravity:** 1.06 at 15 °C.
*   **Color variations:** Appears bright red when highly oxygenated (e.g., in systemic arteries) and dark red to purple when deoxygenated (e.g., in systemic veins).
*   **Embryological Origin:** Derived from the Mesoderm.

### Composition of Blood

Blood is fundamentally a mixture of two primary components:
1.  **[[Plasma]]:** The clear, liquid extracellular matrix. 
2.  **Cellular elements:** The formed elements/cells suspended within the plasma. 

> [!warning] Diagram Alert
> Lineage relationships of hemopoietically derived cells showing the origin of erythrocytes, leukocytes, and platelets from bone marrow progenitors

### Origin and Lineage of Cellular Elements

The cellular elements of blood are derived from hematopoietic stem cells in the [[bone marrow]]. They differentiate through specific progenitor lineages:

| Progenitor / Precursor Cell | Mature Formed Element in Blood / Tissue |
| :--- | :--- |
| **Erythroblast** | **Erythrocyte** (Red Blood Cell) |
| **Megakaryocyte** | **Platelet** |
| **Myeloblast** | **Neutrophil**, **Eosinophil**, **Basophil** |
| **Monoblast** | **Monocyte** (differentiates into **Macrophage**, **Osteoclast**, **Dendritic cell**) |
| **Lymphoid Progenitor** | **Lymphocyte** (differentiates into **Plasma cell**) |

*Mnemonic to remember the main leukocytes (WBCs):* **N**ever **L**et **M**onkeys **E**at **B**ananas (**N**eutrophils, **L**ymphocytes, **M**onocytes, **E**osinophils, **B**asophils).

### Histological Features of Formed Elements

Under standard light microscopy and routine staining (e.g., Wright's stain, May-Grünwald-Giemsa, or H&E), the formed elements exhibit specific histological features:

#### 1. Erythrocytes (Red Blood Cells)
*   Appear as anucleated, biconcave discs filled with hemoglobin (which provides the characteristic reddish coloration).

#### 2. Platelets
*   These are not true cells but rather subcellular fragments derived from the cytoplasm of the bone marrow Megakaryocyte. 

#### 3. Lymphocytes
*   Characterized by a deeply staining, dense heterochromatic nucleus surrounded by a very thin rim of cytoplasm. 
*   Routine staining methods cannot differentiate between circulating small B-lymphocytes and T-lymphocytes. 

#### 4. Plasma Cells (Plasmatocytes)
*   Derived from B-lymphocytes upon antigenic stimulation.
*   **Shape:** Ovoid cells with basophilic cytoplasm (due to abundant rough endoplasmic reticulum needed for antibody production).
*   **Nucleus:** Eccentrically placed, round nucleus. The chromatin arrangement gives it a distinct "cart-wheel" or analog clock face appearance.
*   **Russell bodies:** Occasionally, plasma cells contain large, homogenous, PAS-positive immunoglobulin inclusions representing excessively produced antibodies stored in the dilated endoplasmic reticulum (these cells are sometimes called Mott's cells).

#### 5. Monocytes and Macrophages
*   **Monocyte:** The largest circulating leukocyte, serving as the precursor for the Mononuclear phagocytic system.
*   **Macrophage:** Tissue-resident derivative of the monocyte. Has an irregular shape and a kidney-shaped nucleus. Contains numerous lysosomal vesicles for phagocytosis. May fuse to form giant multinucleated cells known as Langhans cells.

#### 6. Mast Cells (Histaminocytes)
*   Though primarily tissue-resident (often near blood vessels), they share lineage characteristics with blood basophils.
*   **Shape & Nucleus:** Large ovoid cells (20–30 µm) with a small, centrally placed nucleus.
*   **Granules:** Cytoplasm is packed with large, basophilic granules containing [[Heparin]] and [[Histamine]]. 
*   **Metachromasia:** Their granules exhibit a color shift (e.g., turning purple/red when stained with blue dyes like toluidine blue).

### Blood vs. Lymph Capillaries

Blood vascular networks and lymphatic networks are closely associated but exhibit key structural and functional differences:

| Feature | Blood Capillaries | [[Lymph Capillaries]] |
| :--- | :--- | :--- |
| **Content Color** | Reddish (due to erythrocytes), easy to observe | Colorless, difficult to observe |
| **Connectivity** | Connected to arterioles at one end and venules at the other | Blind-ended (closed at the tip) |
| **Diameter** | Narrower | Wider |
| **Wall Structure** | Normal endothelium with well-developed [[basement membrane]] | Thin endothelium with poorly developed/absent basement membrane |
| **Pressure** | Relatively high pressure | Relatively low pressure |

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
