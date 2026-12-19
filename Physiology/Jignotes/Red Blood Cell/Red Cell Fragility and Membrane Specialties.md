---
status: pending
tags: []
subject: Physiology
topic: Red Blood Cell
up: 419
---

# Red Cell Fragility and Membrane Specialties

### Red Blood Cell Membrane Specialties

The red blood cell membrane is a highly specialized, selectively permeable lipid bilayer that dictates the cell's unique structure, deformability, and survival in the circulation. 

**Structural Features and Deformability**
*   **Biconcave Shape:** The normal red blood cell is an anuclear biconcave disc with a peripheral thickness of 2 µm and a central thickness of 1 µm. This configuration provides a remarkably large surface-to-volume ratio, maximizing the exchange of oxygen and carbon dioxide.
*   **Membrane Plasticity:** The biconcave shape and high membrane plasticity enable [[Red Cells|erythrocytes]] to undergo extreme deformation. This deformability is essential for the cells to squeeze through narrow capillary beds and the sinusoids of the [[spleen]] without sustaining damage.
*   **Negative Surface Charge:** The surface of the red blood cell carries a negative electrical charge, which creates a repulsive force between cells. This prevents massive rouleaux formation (stacking of red cells) under normal conditions. However, in states of infection, inflammation, or malignancy, the presence of abnormal proteins neutralizes this negative charge, enhancing rouleaux formation and consequently increasing the ESR (ESR).

**Cytoskeletal Proteins**
The structural integrity and flexibility of the red blood cell membrane are maintained by a specialized underlying membrane skeleton. The primary proteins involved include:
*   **[[Red Cell Fragility and Membrane Specialties|Spectrin]]:** The major cytoskeletal protein that forms a lattice-like network underneath the lipid bilayer.
*   **Ankyrin:** A crucial linker protein that anchors the spectrin lattice to the overlying lipid membrane.
*   **Band 3:** A major transmembrane protein that interacts with ankyrin to secure the cytoskeletal network to the cell surface.

> [!warning] Diagram Alert
> Structure of the red blood cell membrane illustrating the lipid bilayer and the underlying cytoskeletal network including spectrin, ankyrin, and band 3 proteins

---

### Red Cell Osmotic Fragility

**Definition and Principles**
Osmotic fragility is a measure of the susceptibility of red blood cells to undergo hemolysis (rupture) when exposed to varying concentrations of hypotonic solutions.
*   **Hypertonic Solutions:** Red cells shrink due to the exosmosis of water.
*   **Isotonic Solutions:** A 0.9% sodium chloride (NaCl) solution is isotonic to plasma; cell volume remains unchanged.
*   **Hypotonic Solutions:** Water enters the cell via endosmosis, causing the red cell to swell, lose its biconcave shape, become spherical, and eventually rupture, spilling its [[hemoglobin]] into the plasma (hemolysis). Normal red blood cells are highly resistant to osmotic lysis due to their biconcave shape and membrane elasticity.

**Normal Values for Osmotic Fragility**
| Parameter | Concentration of NaCl Solution |
| :--- | :--- |
| **Isotonic State** | 0.9% NaCl |
| **Onset of Lysis (Initial Hemolysis)** | 0.5% NaCl |
| **50% Lysis** | 0.40% – 0.42% NaCl |
| **Complete Lysis** | 0.35% NaCl |

---

### Applied Physiology: Hereditary Spherocytosis

[[Hereditary spherocytosis]] (also known as congenital hemolytic icterus) is a common genetic disorder highlighting the critical importance of red cell membrane proteins and fragility.

**Pathophysiology:**
*   **Genetic Defect:** It is primarily caused by mutations in the genes coding for membrane skeleton proteins, most notably **spectrin**, **ankyrin**, or **band 3**.
*   **Morphologic Change:** The loss of structural anchoring leads to parts of the lipid bilayer budding off, causing the red blood cell to lose membrane surface area. Consequently, the cell loses its biconcave shape and becomes a spherical cell known as a **spherocyte**.
*   **Increased Fragility:** Spherocytes lack the normal surface-area-to-volume ratio and membrane flexibility. As a result, they demonstrate **increased osmotic fragility** and hemolyze far more readily in hypotonic solutions than normal cells.
*   **Cell Destruction:** Because of their rigid spherical shape, these abnormal cells become trapped in the microcirculation of the spleen and are prematurely phagocytosed and destroyed by tissue macrophages, leading to chronic extravascular hemolysis.

**Clinical Management:**
*   **[[Splenectomy]]:** Surgical removal of the spleen removes the primary site of spherocyte destruction, significantly alleviating the anemia, although it carries risks such as post-splenectomy sepsis.
*   **Medical Therapy:** Milder cases are managed with dietary **[[Folate|folate]]** supplementation (to support increased [[erythropoiesis]]) and **blood transfusions** during acute hemolytic crises.

> **Mnemonic for Hereditary Spherocytosis Proteins:**
> **SAB**otaged Membrane! 
> **S**pectrin
> **A**nkyrin
> **B**and 3

> [!warning] Diagram Alert
> Osmotic fragility curve graph comparing the normal red blood cell sigmoid curve with the left-shifted curve characteristic of hereditary spherocytosis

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
