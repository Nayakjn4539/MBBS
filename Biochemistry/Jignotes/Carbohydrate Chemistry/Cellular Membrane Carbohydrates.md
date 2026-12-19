---
status: pending
tags: []
  [
    CellularMembrane,
    Glycocalyx,
    Glycoproteins,
    Glycolipids,
    Glycophorin,
    Receptors,
    Oligosaccharides,
  ]
subject: Biochemistry
topic: Carbohydrate Chemistry
up: 189
---

# Cellular Membrane Carbohydrates

### Composition and Localization of Membrane Carbohydrates

Approximately 5% of the total weight of [[Cell Membrane|cell membranes]] consists of carbohydrates. These carbohydrates are virtually never found in a free state; instead, they are covalently attached to proteins to form [[glycoproteins]] or to lipids to form [[glycolipids]].

- **Localization:** Membrane carbohydrates are asymmetrically distributed. They are located exclusively on the extracellular surface of the [[plasma membrane]] and on the luminal surface of the [[endoplasmic reticulum]].
- **The Glycocalyx:** The dense, carbohydrate-rich layer covering the outer surface of eukaryotic cells is known as the `glycocalyx (or sugar coat).

### Common Monosaccharide Constituents

The oligosaccharide chains of the cell membrane are diverse, but they are primarily constructed from a specific set of sugar residues.

**Mnemonic to remember common membrane sugars:**
_“**G**ood **G**alaxies **M**ake **F**un **N**ew **A**liens”_

- **G**lucose
- **G**alactose
- **M**annose
- **F**ucose
- **N**-**A**cetylglucosamine (`N-acetylglucosamine)
- **N**-**A**cetylgalactosamine (`N-acetylgalactosamine)
- **N**-**A**cetylneuraminic acid (`sialic acid)

### Types of Glycosidic Linkages

Carbohydrates attach to the polypeptide backbones of membrane proteins via two primary covalent bonds:

1.  **O-glycosidic linkages:** The sugar chain is attached to the hydroxyl (-OH) group of [[serine]] or [[threonine]] residues.
2.  **N-glycosidic linkages:** The sugar chain is attached to the amide nitrogen of [[asparagine]] residues.

> [!warning] Diagram Alert
> detailed molecular structure of the plasma membrane showing the lipid bilayer with extending O-linked and N-linked glycoproteins and glycolipids forming the glycocalyx on the extracellular side

### Biological Functions of Membrane Carbohydrates

| Function Category         | Description                                                                                                                                                                                                  |
| :------------------------ | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Cell-Cell Recognition** | `Oligosaccharides on the cell surface encode specific biological information, allowing cells to recognize and adhere to one another during development, tissue formation, and wound healing.                 |
| **Receptor Action**       | Carbohydrate complexes act as highly specific `receptors for circulating hormones, growth factors, signaling molecules, and even extracellular parasites like `bacteria and `viruses.                        |
| **Cellular Antigenicity** | Membrane carbohydrates determine specific immunological identities, most notably the [[ABO Blood Group System\|ABO blood group antigens]], which are composed of [[glycosphingolipids]] and `glycoproteins`. |
| **Protection**            | The `glycocalyx` provides a protective physical barrier against mechanical and chemical damage.                                                                                                              |

### Classic Example: Glycophorin in Erythrocytes

`Glycophorin serves as the prototypical model for understanding membrane glycoproteins.

- It is a major integral membrane `glycoprotein found in human [[Red Cells|erythrocytes]].
- It is a transmembrane protein composed of 130 [[amino acid]] residues that spans the lipid bilayer.
- The highly branched carbohydrate chains are specifically attached to the amino-terminal portion of the polypeptide, which projects outward from the external cell surface.

### Experimental Detection of Membrane Carbohydrates

The presence and specific composition of the `glycocalyx` on the outer cell surface can be experimentally demonstrated using plant lectins. `Lectins are specialized proteins that bind to specific `glycosyl residues with high affinity.

- _Example:_ `Concanavalin A is a lectin that specifically binds to alpha-glucosyl and alpha-mannosyl residues on the cell surface.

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
