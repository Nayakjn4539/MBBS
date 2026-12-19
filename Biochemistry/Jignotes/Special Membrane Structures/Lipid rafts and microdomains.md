---
status: pending
tags: []
subject: Biochemistry
topic: Special Membrane Structures
up: 34
---

# Lipid rafts and microdomains

### Special Membrane Structures: Lipid Rafts and Microdomains

> [!warning] Diagram Alert
> Schematic representation of a lipid raft within a fluid mosaic cell membrane showing cholesterol, sphingolipids, and associated GPI-anchored proteins

#### Overview of Membrane Microdomains
Biological membranes do not exist as perfectly homogeneous mixtures of lipids. Instead, they exhibit a heterogeneous distribution of [[lipids]] and [[Protein|proteins]], forming localized, dynamic microdomains within the [[plasma membrane]]. The most prominent and clinically significant of these specialized structures are [[Lipid rafts and microdomains#Lipid Rafts|lipid rafts]] and [[caveolae]].

#### Lipid Rafts
Lipid rafts are specialized, highly organized microdomains located primarily in the exoplasmic leaflet (outer layer) of the lipid bilayer. 

**Key Characteristics and Composition:**
*   **Lipid Composition:** Markedly enriched in [[cholesterol]], [[sphingolipids]] (such as [[sphingomyelin]]), and [[glycosphingolipids]] (like [[gangliosides]] and ceramides).
*   **Physical State:** They exist in a **liquid-ordered state**. The longer, highly saturated acyl chains of sphingolipids allow tight packing, making these regions less fluid, more ordered, and slightly thicker than the surrounding liquid-disordered [[phospholipids]].
*   **Protein Composition:**
    *   **Outer Leaflet:** Richly populated by GPI-anchored proteins (Glycosylphosphatidylinositol). 
    *   **Inner Leaflet:** Contains proteins anchored by covalently attached long-chain saturated fatty acids, such as palmitoyl groups and myristoyl groups.
    *   *Note:* Proteins anchored by bulky isoprenyl groups (e.g., farnesyl groups) are typically excluded from these rafts due to steric hindrance preventing tight packing.

**Functions of Lipid Rafts:**
*   **Signal Transduction:** By segregating and concentrating specific receptor proteins and signaling molecules in close proximity, they vastly increase the efficiency and speed of cell signaling (e.g., [[G Proteins|G protein-coupled receptors]], growth factor receptors).
*   **Membrane Sorting and Membrane Trafficking:** Essential for organizing and directing proteins during [[endocytosis]] and [[exocytosis]].
*   **Cell Polarization:** Establish distinct functional zones on the cell surface.

**Clinical Significance and Pathology:**
*   **Pathogen Entry:** These domains are frequently hijacked by various bacteria, parasites, viruses (e.g., [[HIV  AIDS|HIV]], [[Influenza virus]]), and prions to facilitate infectivity and entry into host cells.
*   **[[Paroxysmal Nocturnal Hemoglobinuria]] (PNH):** Defective synthesis of GPI anchors prevents the attachment of protective proteins (which normally reside in lipid rafts) to the surface of [[Red Cells|erythrocytes]], making them highly susceptible to complement-mediated lysis.
*   **Systemic Diseases:** Alterations in lipid raft integrity are heavily implicated in the pathogenesis of [[Alzheimer's Disease|Alzheimer disease]], [[Parkinson's Disease|Parkinson disease]], [[cardiovascular diseases]], and [[Systemic lupus erythematosus]].

---

#### Caveolae ("Little Caves")
Caveolae are a specialized, deeply invaginated subset of lipid rafts that form characteristic flask-shaped indentations on the plasma membrane. 

> [!warning] Diagram Alert
> Cross-sectional view of a cell membrane showing the flask-like inward curvature of a caveola, highlighting caveolin dimers spanning the inner leaflet

**Key Characteristics and Composition:**
*   **Structural Protein:** The structural integrity and formation of these domains are driven by caveolin (caveolin-1, -2, or -3), a specialized integral membrane protein.
*   **Structure:** Caveolin proteins have two globular domains connected by a hairpin-shaped hydrophobic domain that embeds directly into the cytoplasmic leaflet. They are additionally anchored to the membrane by three covalently attached palmitoyl groups. 
*   **Formation:** Caveolin forms dimers that force the lipid bilayer to curve inward, creating the characteristic "flask" shape. Unlike standard planar rafts, caveolae involve both leaflets of the bilayer.
*   **Lipid Content:** Highly enriched in cholesterol and glycosphingolipids, functioning as specialized cholesterol-binding regions.

**Functions of Caveolae:**
*   **Transmembrane Signaling:** House and regulate critical signaling components such as the insulin receptor, folate receptor, certain G-proteins, and endothelial nitric oxide synthase (eNOS).
*   **[[Membrane Transport]]:** Actively mediate macromolecular transport and transcytosis (e.g., the transport of [[IgA]] across [[Simple diffusion|epithelial cells]]).
*   **Endocytosis:** Involved in the specific cellular uptake of cholesterol-containing lipoproteins.
*   **Viral Interaction:** Act as specific sites for the fusion and budding of certain viral particles.

**Mnemonic for Caveolae Features:**
**CAVES**
**C** – Cholesterol-rich
**A** – Anchored proteins clustered here (GPI/Palmitoyl)
**V** – Vesicular transport & Viral entry
**E** – Endothelial nitric oxide synthase (eNOS) location
**S** – Signal transduction epicenter

---

#### Summary Comparison

| Feature | Lipid Rafts | Caveolae |
| :--- | :--- | :--- |
| **Shape** | Planar, slightly thickened microdomains | Flask-shaped invaginations |
| **Key Lipids** | Cholesterol, Sphingolipids | Cholesterol, Glycosphingolipids |
| **Key Proteins** | GPI-anchored proteins, Acylated proteins | Caveolin dimers |
| **Primary Role** | Receptor clustering, Signal transduction | Transcytosis, Endocytosis, Signal transduction |
| **Clinical Tie-in**| PNH, HIV entry, Alzheimer disease | Viral budding, Altered insulin signaling |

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
