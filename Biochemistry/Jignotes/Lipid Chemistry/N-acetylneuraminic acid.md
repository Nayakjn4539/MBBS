---
status: pending
tags: []
subject: Biochemistry
topic: Lipid Chemistry
up: 224
---
# N-acetylneuraminic acid

### N-Acetylneuraminic Acid (Sialic Acid)

**N-acetylneuraminic acid (NANA)**, commonly referred to as **sialic acid**, is an essential 9-carbon acidic sugar. It is the most predominant form of sialic acid found in mammalian tissues. It is formed as an acetylated derivative of **neuraminic acid** (where the amino or hydroxy group is acetylated) and plays a critical role in the structural and functional diversity of **[[lipids]]** and **[[Protein|proteins]]** within the biological system.

> [!warning] Diagram Alert
> Chemical structure of N-acetylneuraminic acid (NANA) highlighting the 9-carbon backbone and the acetylated amine group

#### Biosynthesis of NANA
*   **Precursors:** It is synthesized in the body utilizing a 6-carbon sugar and a 3-carbon molecule. Specifically, **N-acetylmannosamine** (derived from mannose) and **[[pyruvate]]** combine to form the 9-carbon compound **N-acetylneuraminic acid**.
*   **Activation:** Before participating in synthetic reactions, NANA is activated by reacting with cytidine triphosphate (CTP) to form **CMP-NANA**. 

#### Biochemical Significance and Functions

**1. Role in Glycolipids (Gangliosides)**
Sialic acid is a defining structural component of **[[gangliosides]]**, which are complex **[[glycosphingolipids]]** found abundantly in the ganglion cells of the **[[central nervous system]]**.
*   **Structure:** [[Ceramide]] (Sphingosine + Fatty Acid) + Oligosaccharide + one or more molecules of **N-acetylneuraminic acid**.
*   **Membrane Functions:** Gangliosides are located primarily in the outer leaflet of the **[[plasma membrane]]**. They contribute to the net negative surface charge of the cell, stabilizing membrane structures and participating in cell-cell recognition.
*   **Receptor Functions:** They act as highly specific membrane binding sites for circulating hormones, growth factors, and bacterial toxins.

**2. Role in Glycoproteins**
*   **Terminal Capping:** NANA is typically located at the non-reducing termini of the oligosaccharide chains (both N-linked and O-linked) of **[[glycoproteins]]**.
*   **Protection from Degradation:** The terminal **sialic acid** residues protect circulating plasma glycoproteins from premature clearance. If the sialic acid is removed by the enzyme **neuraminidase** (sialidase), the underlying [[galactose]] residues are exposed. These are recognized by **asialoglycoprotein receptors** in the **liver**, leading to rapid uptake and lysosomal degradation of the protein.
*   **Lubrication:** It is a major constituent of **mucins** (glycoproteins of the gastrointestinal and urogenital tracts), providing viscous, lubricating, and protective properties.

---

#### Nomenclature of Gangliosides
Gangliosides are named using a specific alphanumeric system based on their **sialic acid** content.

*   **G** = Ganglioside
*   **M, D, T, Q** = Indicates the number of **sialic acid** residues:
    *   **M** = Mono (1)
    *   **D** = Di (2)
    *   **T** = Tri (3)
    *   **Q** = Quatra/Tetra (4)
*   **Numeric Subscript (1, 2, 3)** = Denotes the carbohydrate sequence attached to the **ceramide** (assigned based on chromatographic migration). 

*Mnemonic for Sialic Acid Content in Gangliosides:* **M**any **D**octors **T**reat **Q**uickly (**M**ono, **D**i, **T**ri, **Q**uatra).

| Ganglioside | Composition / Characteristics |
| :--- | :--- |
| **GM3 ganglioside** | The simplest ganglioside. Consists of Ceramide + [[Glucose]] + Galactose + NANA. |
| **GM2 ganglioside** | Accumulates abnormally in specific **[[lysosomal storage diseases]]**. |
| **GM1 ganglioside** | More complex; well known as the specific membrane receptor for **cholera toxin** in the human intestine. |

---

#### Clinical Correlates & Storage Disorders

Defects in the lysosomal degradation of sialic acid-containing **glycosphingolipids** lead to severe metabolic disorders known as **sphingolipidoses**.

**1. Tay-Sachs Disease (GM2 Gangliosidosis)**
*   **Enzyme Defect:** Deficiency of **Hexosaminidase A**.
*   **Accumulating Lipid:** **GM2 ganglioside** accumulates primarily in the **brain** and neural tissues.
*   **Clinical Features:** Progressive neurodegeneration, severe intellectual disability, developmental delay, blindness, and a characteristic **cherry-red spot on the macula**. Notably, there is *no hepatosplenomegaly*.

**2. Sandhoff Disease**
*   **Enzyme Defect:** Deficiency of both **Hexosaminidase A** and **Hexosaminidase B**.
*   **Accumulating Lipid:** **GM2 ganglioside** and **[[globosides]]**.
*   **Clinical Features:** Similar to Tay-Sachs, but typically involves more rapid progression and includes visceral involvement.

**3. GM1 Gangliosidosis**
*   **Enzyme Defect:** Deficiency of **beta-galactosidase**.
*   **Accumulating Lipid:** **GM1 ganglioside** and keratan sulfate accumulate in lysosomes.
*   **Clinical Features:** Developmental delay, severe neurologic deterioration, **cherry-red spot on the macula**, and visceral involvement (hepatosplenomegaly, skeletal deformities).

> [!warning] Diagram Alert
> Flowchart illustrating the lysosomal degradation pathway of gangliosides showing the blockade at GM1 (beta-galactosidase deficiency) and GM2 (Hexosaminidase A deficiency)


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
