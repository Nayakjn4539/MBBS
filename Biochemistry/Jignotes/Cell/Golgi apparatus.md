---
status: pending
tags: []
subject: Biochemistry
topic: Cell
up: 28
---

# Golgi apparatus

### Structure and Organization
The Golgi apparatus (also known as the Golgi complex or dictyosomes) is a highly organized network of flattened, smooth, membrane-bound sacs called cisternae and associated vesicles. Situated near the [[nucleus]] and intimately related to the [[endoplasmic reticulum]], it acts as the central receiving, processing, packaging, and dispatching center of the cell.

If the cell were a factory, the rough endoplasmic reticulum would be the assembly line, and the Golgi apparatus would be the packaging and shipping department.

The Golgi apparatus consists of structurally and biochemically distinct compartments:
*   **Cis Golgi network (Proximal):** The convex face directed toward the endoplasmic reticulum (ER). It is the entry point that receives newly synthesized proteins and lipids from the ER.
*   **Medial Golgi (Intermediate):** The central cisternae where major [[Translation#Post-translational Modifications|post-translational modifications]] occur.
*   **Trans Golgi network (Distal):** The concave face directed toward the [[plasma membrane]]. This is the exit point that sorts and packages finished molecules into appropriate transport vesicles or secretory vesicles for their final destinations.

> [!warning] Diagram Alert
> structural organization of the golgi apparatus showing cis medial and trans faces with incoming and outgoing vesicles

### Vesicular Transport (The Trafficking System)
Macromolecules move between the ER and Golgi, and onward to their final destinations, via specific coated vesicles. The fusion of these vesicles with target membranes is mediated by SNARE proteins.

*   **COP II vesicles:** Mediate *anterograde transport* (forward movement) from the rough endoplasmic reticulum to the Golgi apparatus.
*   **COP I vesicles:** Mediate *retrograde transport* (backward movement) from the Golgi apparatus back to the endoplasmic reticulum. This mechanism retrieves and recycles escaped ER-resident proteins.
*   **Clathrin-coated vesicles:** Mediate transport from the trans Golgi network to [[lysosomes]], or function in [[receptor-mediated endocytosis]] at the plasma membrane.

**Mnemonic:** 
**"Two steps forward, One step back."**
*   COP **II** moves proteins **forward** (ER → Golgi).
*   COP **I** moves proteins **backward** (Golgi → ER).

### Major Biochemical Functions
**1. Protein Sorting, Packaging, and Secretion**
Proteins are sorted in the trans Golgi network based on specific sorting signals. The finished products are packaged into vesicles and dispatched to various locations:
*   **Continuous (Constitutive) Secretion:** Proteins are immediately secreted to the surrounding medium (e.g., secretion of [[immunoglobulins]] by plasma cells).
*   **Regulated Secretion:** Proteins are concentrated and stored in secretory vesicles or secretory granules within the cytoplasm. They are released via [[exocytosis]] only upon receiving a specific stimulus (e.g., release of [[insulin]] by pancreatic beta cells, or trypsinogen by pancreatic acinar cells).
*   **Membrane Integration:** Proteins become integral components of the plasma membrane.
*   **Delivery to Organelles:** Enzymes are targeted to specific organelles, most notably lysosomes.

**2. Post-Translational Modifications**
As proteins travel through the Golgi apparatus, they undergo sequential modifications vital for their stability, targeting, and function:
*   **Glycosylation:** The addition and processing of carbohydrate chains to form [[glycoproteins]].
    *   *O-linked glycosylation* (attachment to serine/threonine residues) occurs entirely within the Golgi.
    *   *N-linked glycosylation* begins in the ER but undergoes extensive trimming and complex processing in the Golgi.
*   **Addition of moieties:** Transfer of lipid or sulfate groups to specific proteins.

**3. Organelle Biogenesis**
In association with the endoplasmic reticulum, the Golgi apparatus is involved in synthesizing membrane structures and producing organelles such as lysosomes and [[peroxisomes]].

### Lysosomal Targeting and Associated Pathology
A critical function of the cis Golgi network is the specific tagging of newly synthesized lysosomal enzymes (acid hydrolases) to ensure they reach the lysosomes.
1. A highly specific glycosyltransferase attaches N-acetylglucosamine phosphate (GlcNAc-P) to high-mannose oligosaccharides on the enzyme.
2. A glycosidase subsequently removes the GlcNAc molecule, leaving behind a mannose-6-phosphate tag.
3. Mannose-6-phosphate acts as a specific "address label" that binds to receptors in the trans Golgi network, concentrating these enzymes into vesicles bound for lysosomes.

#### Clinical Correlation: I-Cell Disease (Mucolipidosis II)
*   **Biochemical Defect:** An inherited deficiency of the enzyme GlcNAc phosphotransferase in the cis Golgi network.
*   **Pathogenesis:** Lysosomal enzymes fail to acquire the required mannose-6-phosphate marker. Without this tag, the enzymes are misdirected and secreted into the [[Blood|blood plasma]] via the default exocytic pathway.
*   **Result:** Lysosomes lack degradative enzymes, leading to massive intracellular accumulation of undigested macromolecules ([[glycosaminoglycans]] and [[sphingolipids]]), forming large inclusion bodies (I-cells).
*   **Clinical Presentation:** Severe psychomotor retardation, coarse (dysmorphic) facial features, skeletal abnormalities (dysostosis multiplex), restricted joint movement, and death usually in early childhood due to cardiopulmonary complications.

### Marker Enzymes of the Golgi Apparatus
To identify and isolate specific subcellular fractions during cell fractionation, specific [[Cytosol#Marker Enzymes|marker enzymes]] localized to different segments of the Golgi are utilized:

| Golgi Compartment | Marker Enzyme |
| :--- | :--- |
| **Cis Golgi network** | Cis Glc NAc transferase I |
| **Medial Golgi** | Medial Golgi mannosidase II |
| **Trans Golgi** | Trans Galactosyl transferase |
| **Trans Golgi network** | Sialyl transferase |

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
