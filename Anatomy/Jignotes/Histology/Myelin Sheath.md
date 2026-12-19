---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 94
---

# Myelin Sheath

The myelin sheath is a discontinuous, lipid-rich insulating layer that surrounds the axon of many nerve fibers in both the [[central nervous system]] and the [[peripheral nervous system]]. It serves to protect the axon, provide physical support, and greatly increase the velocity of nerve impulse conduction via [[saltatory conduction]].

#### Cells Responsible for Myelination
The formation and maintenance of the myelin sheath depend on specific glial cells, which differ based on the anatomical location of the nerve fibers:
*   **Peripheral Nervous System (PNS):** Myelin is produced by the Schwann cell (also known as the neurolemmocyte). A single Schwann cell forms myelin for only one segment of a single axon. 
*   **Central Nervous System (CNS):** Myelin is produced by the oligodendrocyte. A single oligodendrocyte has multiple processes and can form myelin sheaths for up to 60 different nerve fibers concurrently. 

*Mnemonic to remember the myelinating cells:* 
**COPS** – **C**NS: **O**ligodendrocytes, **P**NS: **S**chwann cells.

#### Process of Myelination and Ultrastructure 
During development, myelination begins when an axon indents the side of a myelinating cell. 
*   In the PNS, the external plasma membrane of the Schwann cell wraps around the axon to form a mesaxon, which suspends the axon within the cell. 
*   The Schwann cell then rotates around the axon, spiraling its plasma membrane in multiple layers. 
*   As the wrappings become tight, the cytoplasm between the membrane layers is squeezed out, resulting in a highly compact, laminated structure. 
*   Three distinct membrane zones are established during this process: the abaxonal plasma membrane (exposed to the external environment), the adaxonal plasma membrane (in direct contact with the axon), and the connecting mesaxon.

Under an electron microscope, the compacted myelin sheath displays alternating dark and light lines:
1.  **Major dense line (Period line):** Measuring about 2.5 nm in thickness, it is formed by the fusion of the inner protein layers of the plasma membrane.
2.  **Minor dense line (Intraperiod line):** Measuring about 10 nm in thickness, it is formed by the approximation of the outer lipid surfaces of adjacent plasma membranes. 

> [!warning] Diagram Alert
> ultrastructure of the myelination process showing a Schwann cell wrapping around an axon, indicating the mesaxon, major dense line, and minor dense line

#### Biochemical Composition
The myelin sheath is exceptionally lipid-rich, comprising roughly 70% to 80% lipids and 20% to 30% proteins and water. The major lipid species include [[cholesterol]], [[phospholipids]], and [[glycosphingolipids]] (such as galactocerebroside and sulfatide). 

#### Structural Domains of the Myelinated Axon
The myelin sheath is not a continuous tube; it exhibits highly specialized regional domains:
*   **Nodes of Ranvier:** These are regular interruptions or gaps in the myelin sheath where two adjacent myelinating cells meet. At these nodes, the axonal plasma membrane (axolemma) is exposed to the extracellular fluid. Because these nodes are rich in voltage-gated sodium channels, they are the active sites for saltatory conduction.
*   **Internode:** The segment of myelin between two adjacent nodes of Ranvier. Each internodal segment measures approximately 0.5 to 1.0 mm in length.
*   **Paranode:** The region of the axon immediately adjacent to the node of Ranvier. Here, loops of glial cytoplasm (paranodal loops) tightly abut the axolemma via spiraling septate junctions. These junctions act as a diffusion barrier. 
*   **Juxtaparanode:** The region located just under the compact myelin next to the paranode, which concentrates voltage-gated potassium channels.
*   **Schmidt-Lanterman incisures (Clefts):** These are oblique, funnel-like clefts within the compact myelin. They represent localized areas where the major dense line fails to form due to the persistence of glial cytoplasm. These incisures provide a continuous cytoplasmic pathway from the outer to the inner layers of the myelin, facilitating the conduction of metabolites to the deep layers and the axon.

#### Histological Preparation and Staining
*   **Routine H&E Staining:** During standard tissue processing for hematoxylin and eosin (H&E) staining, the high lipid content of the myelin is dissolved and washed away by chemical solvents. As a result, the myelin sheath appears as a clear, empty space around the centrally stained axon.
*   **Special Stains:** To properly visualize myelin in light microscopy, special lipid stains are required. **Osmium tetroxide** is classically used, as it preserves and intensely stains the myelin lipids black.

#### Comparison of CNS vs. PNS Myelin Sheath

| Feature | Peripheral Nervous System | Central Nervous System |
| :--- | :--- | :--- |
| **Myelinating Cell** | Schwann cell | Oligodendrocyte |
| **Ratio of Cell to Axons** | 1 Schwann cell myelinates 1 internode of 1 axon | 1 Oligodendrocyte can myelinate up to 60 axons |
| **Nodes of Ranvier** | Present | Present |
| **Schmidt-Lanterman incisures** | Present | Present |
| **Mesaxon Formation** | Present | Absent |
| **Neurilemma** | Present (Outer nucleated cytoplasmic layer of Schwann cell) | Absent (A single oligodendrocyte cell body is located distant from the sheath) |
| **Regeneration Capacity** | Excellent (guided by the neurilemma and endoneurium) | Very poor (due to the lack of a neurilemma and inhibitory factors) |

#### Clinical Correlations
*   **[[Multiple Sclerosis]] (MS):** An autoimmune demyelinating disease of the central nervous system. It is characterized by the targeted destruction of the myelin sheath produced by oligodendrocytes, leading to the formation of gliotic plaques and severely impaired nerve conduction.
*   **Guillain-Barre Syndrome (GBS):** An acute autoimmune polyneuropathy affecting the peripheral nervous system. It features focal, scattered areas of demyelination resulting from the immune-mediated destruction of Schwann cells and peripheral myelin, leading to rapid-onset muscle weakness and flaccid paralysis. Because the cell bodies remain intact, remyelination and recovery often occur within a few weeks.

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
