---
status: pending
tags: []
subject: Physiology
topic: White Blood Cells
up: 482
---

# Basophils

### Structure and Morphology of Basophils

Basophils are the least common type of granulocytes found in the [[Acute Myeloid Leukemia#Peripheral Blood|peripheral blood]], playing a pivotal role in mediating allergic reactions and [[hypersensitivity]].

*   **Size:** 10–14 μm in diameter (similar to [[Leukocyte Classification#Neutrophils|neutrophils]] and [[Neutrophil Structure and Function|eosinophils]]).
*   **Nucleus:** Usually bilobed or S-shaped. However, the [[nucleus]] is frequently obscured and difficult to visualize because the [[cytoplasm]] is densely packed with granules.
*   **Granules:** 
    *   Large, coarse, oval, or round in shape.
    *   Stain deep purple or brick-red/dark blue with Leishman stain or Romanowsky dyes.
    *   The granules are surrounded by membranes and contain dense particles called Charcot-Leyden crystals.
    *   *Note:* The granules are water-soluble and may sometimes wash out during staining procedures.

> [!warning] Diagram Alert
> morphological structure of a basophil showing a bilobed nucleus that is heavily obscured by large coarse dark blue cytoplasmic granules

### Normal Values
*   **Differential Leukocyte Count (DLC):** 0% to 1% (average ~0.4%) of total white blood cells.
*   **Absolute Count:** 0 to 100 cells/mm³ of [[blood]].

### Development and [[Leukopoiesis]]

The development of basophils occurs in the bone marrow through a strictly regulated process driven by [[hemopoietic growth factors]], primarily Interleukin-3 (IL-3). 

**Stages of Development:**
1.  Pluripotent Hemopoietic Stem Cell (PHSC)
2.  Myeloid Stem Cell (Trilineage stem cell)
3.  CFU-Bas (Colony-forming unit - basophil)
4.  Basophil-myeloblast
5.  Promyelocyte
6.  Basophilic myelocyte
7.  Basophilic metamyelocyte
8.  Mature Basophil

*Development Time:* The marrow phase takes about 6 to 10 days, after which they spend roughly 6 to 8 hours in the peripheral blood before entering the tissues.

### Chemical Secretions (Granular Contents)

Upon stimulation (such as the binding of an [[antigen]] to surface [[IgE]] receptors), basophils undergo degranulation, releasing a powerful mixture of bioactive chemicals. 

**Mnemonic for Basophil Secretions:** **HHELP**
*   **H**istamine
*   **H**eparin
*   **E**osinophil Chemotactic Factor of Anaphylaxis (ECF-A)
*   **L**eukotrienes
*   **P**roteases (Tryptase, Carboxypeptidase A, Cathepsin G)

**Specific Chemicals include:**
*   **Primary mediators (stored in granules):** [[Histamine]], [[Heparin]], Chondroitin sulphate, Tryptase, Carboxypeptidase A, Cathepsin G, Eosinophil chemotactic factor of anaphylaxis (ECF-A), Major basic protein (MBP), and Neural protease.
*   **Secondary mediators (lipid-derived / cytokines):** [[Leukotrienes]] and [[Interleukins|Interleukin-4]] (IL-4).

### Physiological Functions

1.  **Mediation of Allergy and Hypersensitivity:**
    *   Basophils express high-affinity Fc receptors for IgE and [[IgG]] on their surface. 
    *   When an offending allergen cross-links with the surface-bound IgE, the cell instantly degranulates. 
    *   The release of histamine and leukotrienes causes vasodilation, increased capillary permeability, and [[smooth muscle contraction]], leading to the clinical manifestations of [[anaphylaxis]] and allergic reactions.
2.  **Prevention of Blood Clotting:**
    *   The release of heparin prevents rapid blood coagulation at sites of [[inflammation]].
3.  **Recruitment of Eosinophils:**
    *   Secretion of ECF-A attracts eosinophils to the site of the allergic reaction to help modulate and eventually limit the inflammatory response.

### Basophils vs. Mast Cells

Though structurally and functionally similar, basophils and mast cells have distinct lineages and characteristics.

| Feature | Basophils | Mast Cells |
| :--- | :--- | :--- |
| **Origin** | Bone marrow | Bone marrow |
| **Presence in Blood** | Present (circulating) | Absent (mature only in tissues) |
| **Normal Residence** | Peripheral blood | Connective tissue and mucosal membranes |
| **Life Span** | Few days | Few months |
| **Primary Growth Factor** | Interleukin-3 (IL-3) | Stem Cell Factor (SCF) |
| **Major Secretions** | Histamine, Interleukin-4 (IL-4), Heparin | Histamine, Heparin |
| **Surface Receptors** | Receptors for IgE and IgG | Receptors for IgE |

### Clinical Significance

*   **Basophilia:** An abnormal increase in the basophil count. 
    *   **Common Causes:** Allergic conditions, [[Polycythemia vera]], [[Chronic myeloid leukemia]] (CML), viral infections, and [[myxedema]].
*   **Basopenia:** A decrease in basophil count (difficult to detect due to the already low normal baseline).
    *   **Common Causes:** Prolonged glucocorticoid therapy, acute stress, and severe infections.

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
