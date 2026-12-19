---
status: pending
tags: []
subject: Biochemistry
topic: Enzymology General Concepts
up: 98
---

# Active site

### Active Site (or Active Center of Enzymes)

**Definition:** 
The active site (or active center) is a specialized region, typically a cleft, crevice, or pocket on the surface of an [[Enzyme|enzyme]], where a specific substrate binds and undergoes a catalyzed chemical reaction. 

**Salient Features of the Active Site:**
*   **Size and Volume:** It occupies a very small portion of the total volume of the large enzyme molecule. The majority of the amino acid residues in the enzyme serve as a scaffold to maintain the precise three-dimensional alignment of the active site.
*   **3D Structure:** It is a three-dimensional entity formed by the folding of the linear polypeptide chain. Amino acid residues that are far apart in the primary amino acid sequence are brought close together in spatial proximity to form the active site.
*   **Nature of Bonds:** The substrate binds to the active site through weak, reversible, **non-covalent bonds**. These include hydrogen bonds,[[Water#Hydrophobic Interactions|hydrophobic interactions]]], van der Waals forces, and electrostatic interactions.
*   **Flexibility:** The active site is generally not a rigid structure. It is flexible enough to undergo conformational changes to properly align with and bind the substrate.
*   **Stereospecificity:** The exact 3D arrangement of functional groups in the active site allows enzymes to strictly differentiate between optical isomers (e.g., D- vs. L-amino acids) and geometric isomers (e.g., cis vs. trans forms).

> [!warning] Diagram Alert
> 3D structure of an enzyme showing a folded polypeptide chain with distant amino acids coming together to form a small cleft representing the active site

**Functional Components of the Active Site:**
The active center is functionally divided into two distinct but structurally overlapping regions:
1. **Substrate binding site:** Recognizes the specific substrate and holds it in the correct orientation using multiple non-covalent bonds.
2. **Catalytic site:** Contains the **catalytic residues** (specific amino acid side chains) that directly participate in making or breaking chemical bonds, lowering the activation energy, and transforming the substrate into the product.

**Theories Explaining Enzyme-Substrate Binding:**
*   **Emil Fischer's Lock and Key Model (Template Theory):** Proposes that the active site is rigid and its shape is exactly complementary to the substrate even before binding occurs. The substrate fits into the enzyme exactly like a key fits into a specific lock. While historically significant, it cannot explain the dynamic changes during enzyme catalysis.
*   **Koshland's Induced Fit Model:** The currently accepted model. It proposes that the active site is initially flexible and not perfectly complementary. The binding of the substrate induces a conformational change in the enzyme, shifting the catalytic groups into the precise orientation required for the reaction (similar to a glove changing shape to accommodate an inserted hand).

> [!warning] Diagram Alert
> Comparison flowchart showing the rigid Lock and Key model versus the flexible Induced Fit model illustrating conformational changes

**Important Amino Acids at the Catalytic Site:**
Certain amino acid side chains are exceptionally prone to participate in catalysis because they contain reactive functional groups (e.g., hydroxyl, sulfhydryl, or imidazole groups). **[[Serine]]** is the most frequently found amino acid at the active site. In some enzymes, inorganic metal ions or organic coenzymes are integrated into the active center to aid catalysis.

| Name of Enzyme | Important Amino Acid(s) at the Catalytic Site |
| :--- | :--- |
| **Chymotrypsin** | [[Histidine]] (57), Aspartate (102), Serine (195) |
| **[[Trypsin]]** | Serine, Histidine |
| **[[Direct Thrombin Inhibitors\|Thrombin]]** | Serine, Histidine |
| **Phosphoglucomutase** | Serine |
| **[[Alkaline phosphatase]]** | Serine |
| **Acetylcholinesterase** | Serine |
| **Carbonic anhydrase** | [[Cysteine]] |
| **[[Hexokinase]]** | Histidine |
| **Carboxypeptidase** | Histidine, [[Arginine]], [[Tyrosine]] |
| **Aldolase** | [[Lysine]] |

> **Mnemonic to remember the Catalytic Triad of [[Serine proteases]] (like Chymotrypsin, Trypsin, and Elastase):**
> **"His Asparagus is Seriously cooked!"**
> *   **His** = Histidine
> *   **Asparagus** = Aspartate
> *   **Seriously** = Serine
> *(These three residues form a hydrogen-bonded network to make Serine highly nucleophilic).*

**Mechanisms of Lowering Activation Energy at the Active Site:**
*   **Catalysis by Proximity and Orientation:** The active site holds reacting substrates close to each other in the precise geometric alignment necessary for the reaction to occur.
*   **Transition state stabilization:** The active site is shaped to bind the transition state of the reaction more tightly than the original substrate, drastically lowering the energy required to reach that state.
*   **Acid-Base Catalysis:** Amino acid residues (especially the imidazole group of Histidine) act as proton donors or acceptors to facilitate the reaction.
*   **Covalent Catalysis:** A transient covalent bond forms between the substrate and a catalytic residue (e.g., the hydroxyl group of Serine), creating a highly reactive intermediate.
*   **Catalysis by Strain:** The enzyme induces physical strain on the target bonds of the substrate, destabilizing it and making it easier to break (lytic reactions).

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
