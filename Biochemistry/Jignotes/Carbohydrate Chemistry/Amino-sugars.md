---
status: pending
tags: []
subject: Biochemistry
topic: Carbohydrate Chemistry
up: 163
---

# Amino-sugars

### Definition and Chemistry
Amino sugars (also known as hexosamines) are specialized derived sugars produced when a hydroxyl group of a monosaccharide is replaced by an amino group. 
* Typically, this substitution occurs at the second carbon atom (C-2) of the sugar molecule.

> [!warning] Diagram Alert
> Chemical structure of common amino sugars including Glucosamine, Galactosamine, Mannosamine, and N-acetylated forms

### Synthesis and Precursors
The synthesis of amino sugars in the human body requires specific precursors and enzyme pathways:
1. **Primary Carbon Source:** [[Glucose]] serves as the ultimate precursor for amino sugar synthesis.
2. **Immediate Precursor:** Fructose 6-phosphate is the direct metabolite that enters the amino sugar synthesis pathway.
3. **Amino Group Donor:** The amino group is donated by the amide nitrogen of the amino acid [[Glutamine]].

*Approximately 20% of all cellular glucose is utilized for the synthesis of amino sugars, a process which predominantly occurs in connective tissue*.

### Major Amino Sugars and Their Distribution
The three most biologically significant amino sugars and their modified forms act as key structural components of various cellular macromolecules.

| Amino Sugar | Alternative Name | Major Locations & Biological Roles |
| :--- | :--- | :--- |
| **Glucosamine** | 2-amino-D-glucopyranose | Essential constituent of [[hyaluronic acid]], [[heparin]], and blood group substances. |
| **Galactosamine** | Chondrosamine | Major component of [[chondroitin sulfate]], which is abundant in cartilage, bone, and tendons. |
| **Mannosamine** | 2-amino-D-mannopyranose | Key constituent of various [[glycoproteins]] and serves as the precursor for Sialic acid. |

#### Chemical Modifications (Acetylation)
* The amino group of these sugars is frequently acetylated to produce *N-acetylated sugars*. 
* Important examples include **N-acetylglucosamine (GlcNAc)** and **N-acetylgalactosamine (GalNAc)**.
* These modified sugars are integral components of [[glycosaminoglycans]] (GAGs), glycoproteins, and cell membrane antigens.

### Neuraminic Acid and Sialic Acids
Neuraminic acid is a specialized, nine-carbon amino sugar acid.
* **Derivation:** It is an aldol condensation product derived from mannosamine (an epimer of glucosamine) and [[pyruvate]].
* **Sialic acid:** This is a broad term used to describe N-acylated or O-acylated derivatives of neuraminic acid.
* **N-Acetylneuraminic acid (NANA):** This is the most predominant sialic acid found in the human body, derived specifically from N-acetylmannosamine and phosphoenolpyruvate.
* **Biological Role:** Sialic acid is a critical constituent of cell surface glycoproteins and [[glycolipids]] (specifically [[gangliosides]]), where it mediates cellular communication and protection.

### Biomedical Importance of Amino Sugars
* **Structural Components:** They are the essential building blocks for heteropolysaccharides such as glycosaminoglycans and [[Mucopolysaccharides#Proteoglycans|proteoglycans]] that make up the extracellular matrix.
* **Cellular Recognition:** As components of glycoproteins and glycolipids, they participate heavily in cell-cell recognition, adhesion, immunity, and blood group antigenicity.
* **Antibiotic Activity:** Several antibiotics contain amino sugars, which are structurally crucial for their bactericidal properties. For instance, **[[Erythromycin]]** contains a dimethyl amino sugar, and **Carbomycin** contains 3-amino-D-ribose.

> **Mnemonic to remember the major Amino Sugars:**
> **G**iant **G**orillas **M**ake **S**oup
> **G**lucosamine, **G**alactosamine, **M**annosamine, **S**ialic acid

### Chemical Properties
Unlike standard monosaccharides, simple unmodified amino sugars exhibit distinct chemical properties:
* They **do not** show reducing property.
* They **will not** produce osazones when treated with phenylhydrazine.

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
