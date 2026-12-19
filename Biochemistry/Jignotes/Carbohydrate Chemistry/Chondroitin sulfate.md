---
status: pending
tags: []
subject: Biochemistry
topic: Carbohydrate Chemistry
up: 178
---

# Chondroitin sulfate

### Overview of Chondroitin Sulfate

Chondroitin sulfate is the most abundant glycosaminoglycan (GAG) or mucopolysaccharide in the human body. It is a highly negatively charged, unbranched heteropolysaccharide that is an essential structural component of the [[Pathogenesis of Atherosclerosis|extracellular matrix]] (ECM). 

### Chemical Structure and Composition

The fundamental structure of chondroitin sulfate consists of repeating disaccharide units attached to a core protein to form a proteoglycan monomer. These monomers then non-covalently associate with [[hyaluronic acid]] to form massive proteoglycan aggregates.

*   **Repeating Disaccharide Unit:** Composed of an acidic sugar, D-glucuronic acid (GlcUA), and an amino sugar, N-acetylgalactosamine (GalNAc). 
*   **Glycosidic Linkages:** The alternating units of D-glucuronic acid and N-acetylgalactosamine are joined by specific glycosidic bonds.
*   **Sulfation:** The N-acetylgalactosamine residue is substituted with a sulfate group at either the 4' or 6' position. There is approximately one sulfate present per disaccharide unit.
*   **Protein Linkage Region:** The polysaccharide chain is covalently attached to specific serine residues of the core protein via a specific tetrasaccharide linkage module: **GluUA-Gal-Gal-Xyl-O-Ser**.

> [!warning] Diagram Alert
> Chemical structure of Chondroitin Sulfate showing the repeating disaccharide unit of D-glucuronic acid and N-acetylgalactosamine with sulfate groups attached

### Types of Chondroitin Sulfates

Based on the specific structural modifications and the position of the sulfate group, four major types have been identified:

| Type | Structural Characteristics | Major Tissue Distribution |
| :--- | :--- | :--- |
| **Chondroitin sulfate A** | N-acetylgalactosamine is esterified with sulfate at the C-4 position. | Cartilage, adult bone, [[cornea]] |
| **Chondroitin sulfate B** | Contains L-iduronic acid instead of [[glucuronic acid]]. Also known as [[Dermatan sulfate]]. | Skin, cardiac valves, tendons, lung parenchyma, aorta |
| **Chondroitin sulfate C** | Sulfate group is located at the C-6 position of N-acetylgalactosamine. | Cartilage, tendons |
| **Chondroitin sulfate D** | Resembles type C but has a second sulfate group attached to the uronic acid moiety. | Isolated primarily from shark cartilage |

*Note: Chondroitin sulfate B is widely recognized under its specific name, Dermatan sulfate, and possesses weak anticoagulant properties (sometimes called Î²-Heparin).*

### Tissue Distribution

Chondroitin sulfate is widely distributed in mammalian tissues. The highest concentrations are found in:
*   Cartilage
*   Bone (especially at sites of calcification in endochondral bone)
*   Tendons and ligaments
*   Cornea and skin
*   Heart valves and the wall of the aorta
*   [[Central nervous system]] (ECM)

> **Mnemonic:** To remember the major sites of Chondroitin Sulfate distribution, think of the acronym **C-B-T**:
> **C**artilage & **C**ornea
> **B**one & **B**lood vessels (Aorta)
> **T**endons 

### Biological Functions

1. **Structural Support and Shape:** Provides an endoskeleton structure that helps to maintain the shape of tissues and forms a tight, strong network by binding with [[Alveolar-Capillary Membrane|collagen]] fibers.
2. **Compressibility and Shock Absorption:** Because of its high density of negative charges (from carboxyl and sulfate groups), it repels adjacent chains and attracts water. This highly hydrated gel-like matrix gives cartilage its resilience and compressibility in weight-bearing joints.
3. **Nerve Repair Regulation:** In the central nervous system, it functions as a signaling molecule that is thought to prevent the repair of nerve endings following injury.
4. **Cell Migration:** Participates in mediating cell adhesion and cellular communication within the extracellular matrix.

### Degradation and Clinical Significance

*   **Enzymatic Degradation:** It is catabolized by lysosomal enzymes. The endoglycosidase hyaluronidase can cleave its hexosaminidic linkages, yielding tetrasaccharides that are subsequently degraded by beta-glucuronidase and beta-N-acetylhexosaminidase.
*   **Osteoarthritis:** With advancing age, the amount of chondroitin sulfate in cartilage diminishes (while [[keratan sulfate]] and hyaluronic acid increase). This biochemical shift significantly contributes to the development of [[osteoarthritis]].
*   **Chondrodystrophies:** Defects in the sulfation process of these molecules (such as mutations in the *DTDST* gene affecting the sulfate transporter) lead to severe skeletal dysplasias, known as chondrodystrophies (e.g., diastrophic dysplasia, achondrogenesis).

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
