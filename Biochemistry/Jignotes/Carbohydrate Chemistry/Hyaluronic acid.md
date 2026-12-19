---
status: pending
tags: []
subject: Biochemistry
topic: Carbohydrate Chemistry
up: 176
---

# Hyaluronic acid

### Overview of Hyaluronic Acid
Hyaluronic acid (also known as hyaluronan) is a highly viscous, negatively charged, unbranched heteropolysaccharide. It belongs to the family of [[Glycosaminoglycans]] (GAGs) and is a major structural component of the Extracellular matrix (ECM). Unlike most other GAGs, it is unsulfated and exists entirely free of any covalent attachment to a core protein.

> [!warning] Diagram Alert
> Bottle brush structure of a proteoglycan aggregate showing the central hyaluronic acid backbone binding non-covalently to multiple proteoglycan monomers via link proteins

### Chemical Structure and Composition
The structural integrity of hyaluronic acid is defined by a massive, unbranched chain of repeating disaccharide units:
*   **Disaccharide Unit:** Consists of alternating residues of **D-glucuronic acid** (GlcUA) and **N-acetylglucosamine** (GlcNAc).
*   **Glycosidic Linkages:** The monomers are linked by alternating **β(1→3)** and **β(1→4)** glycosidic bonds.
*   **Molecular Weight:** It forms enormous polymers, often containing up to 50,000 repeating disaccharide units, reaching a molecular weight of several million Daltons.

> [!warning] Diagram Alert
> Chemical structure of the repeating disaccharide unit of hyaluronic acid showing D-glucuronic acid and N-acetylglucosamine connected by a beta 1-3 glycosidic linkage

### Unique Characteristics of Hyaluronic Acid
Among the six major classes of Glycosaminoglycans, hyaluronic acid stands out due to several biochemical exceptions:
1.  **No Sulfate Groups:** It is the only GAG that completely lacks sulfate esters.
2.  **No Covalent Protein Attachment:** It is the only GAG not covalently attached to a core protein to form a proteoglycan monomer. Instead, it acts as a central non-covalent "backbone" to which hundreds of proteoglycan core proteins (like aggrecan) attach via link proteins to form massive proteoglycan aggregates.
3.  **Bacterial Origin:** While GAGs are strictly animal polysaccharides, hyaluronic acid is uniquely found in both animal tissues and certain bacteria.

### Tissue Distribution
Hyaluronic acid is ubiquitous in the animal body but is found in exceptionally high concentrations in highly hydrated tissues:
*   **Synovial fluid** of joints (acts as a primary lubricant).
*   **Vitreous humor** of the eye (maintains the jelly-like consistency).
*   **Loose connective tissue**, cartilage, and bone.
*   **[[The Umbilical Cord|Umbilical cord]]** and skin.
*   Forms a protective gel layer around the human **ovum**.

### Physiological Functions
*   **Lubrication and Shock Absorption:** Because of its massive size and dense negative charge (from carboxylate groups), it attracts an enormous shell of water. This creates a highly viscous, clear, gel-like solution that provides excellent shock-absorbing and lubricating properties in joints.
*   **Cell Migration:** Triggers the loosening of the extracellular matrix, permitting and facilitating cell migration during [[Hyaluronic acid|embryogenesis]], morphogenesis, and wound repair.
*   **Compressibility:** Works in tandem with [[chondroitin sulfate]] in cartilage to provide resilience and compressibility against weight-bearing forces. 

### Clinical and Pathological Significance

#### 1. The Role of Hyaluronidase
**Hyaluronidase** is an endoglycosidase enzyme that specifically cleaves the β(1→4) linkages of hyaluronic acid, reducing its viscosity and breaking down the extracellular matrix.
*   **Bacterial Invasion:** Pathogenic bacteria (e.g., *Streptococci*, *Pneumococci*) secrete hyaluronidase as a "spreading factor" to dissolve host tissue barriers and facilitate invasion.
*   **Fertilization:** Spermatozoa contain high concentrations of hyaluronidase in their acrosome to break down the hyaluronic acid gel surrounding the ovum, enabling sperm penetration and [[fertilization]].
*   **Toxins:** It is a key component of certain snake venoms and insect venoms, allowing the rapid spread of toxins into the victim's tissues.
*   **Therapeutic Use:** Injected clinically to temporarily increase tissue permeability, promoting the rapid spread and absorption of subcutaneously administered drugs or fluids.

#### 2. Tumor Metastasis
Many tumor cells induce surrounding [[Scleroderma\|fibroblasts]] to synthesize large amounts of hyaluronic acid. The resulting loose, highly hydrated matrix facilitates the migration, spread, and [[metastasis]] of [[Molecualr Basis of Cancer|cancer cells]] through the extracellular matrix.

#### 3. Osteoarthritis and Aging
In joint diseases such as [[osteoarthritis]], the composition of cartilage changes. As humans age, the amount of chondroitin sulfate in cartilage diminishes, while the amounts of [[keratan sulfate]] and hyaluronic acid actually increase, altering the mechanical properties of the joints. Additionally, [[Mucopolysaccharides#Proteoglycans|proteoglycans]] in the joints can act as autoantigens in certain types of arthritis.

#### 4. Diagnostic Testing
*   **Mucin Clot Test (Rope Test):** A clinical test used to detect the presence and quality of hyaluronate in the synovial fluid. Normal synovial fluid forms a tight, ropy clot upon the addition of acetic acid due to the hyaluronic acid content.

### Summary Profile of Hyaluronic Acid

| Feature | Description |
| :--- | :--- |
| **Component Sugars** | D-glucuronic acid + N-acetylglucosamine |
| **Bonds** | Alternating β(1→3) and β(1→4) |
| **Sulfation** | None (Unsulfated) |
| **Protein Linkage** | Non-covalent (interacts via link proteins) |
| **Primary Locations** | Synovial fluid, vitreous humor, skin, umbilical cord |
| **Degrading Enzyme** | Hyaluronidase |

### Mnemonic
To remember the core unique facts about Hyaluronic Acid, use the **"HA-HA"** mnemonic:
*   **H**as **A**bsolutely no sulfate!
*   **H**as **A**ll the water (greatest hydration/shock absorber)!
*   **H**elps **A**rticulations (synovial fluid lubricant)!
*   **H**yalyronidase **A**llows sperm to meet the egg!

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
