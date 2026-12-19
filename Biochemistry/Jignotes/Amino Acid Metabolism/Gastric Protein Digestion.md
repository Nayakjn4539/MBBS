---
status: pending
tags: []
subject: Biochemistry
topic: Amino Acid Metabolism
up: 472
---

# Gastric Protein Digestion

The digestion of dietary [[Protein|proteins]] begins in the stomach. Unlike carbohydrates and lipids, protein digestion requires a highly acidic environment and specific proteolytic enzymes to break down complex polypeptide structures. The gastric mucosa secretes gastric juice, a unique solution containing [[Nitric Acid and Hydrochloric Acid\|hydrochloric acid]] and inactive zymogens (proenzymes) responsible for the initial phases of protein catabolism.

> [!warning] Diagram Alert
> flowchart showing the secretion of hydrochloric acid and pepsinogen, their interaction to form active pepsin, and the subsequent breakdown of dietary proteins into polypeptides

#### Role of Hydrochloric Acid (HCl)
Hydrochloric acid is secreted by the [[parietal cells]] (oxyntic cells) of the gastric glands. It serves several critical functions in gastric digestion:
1. **Creation of an Acidic Environment:** HCl lowers the pH of the gastric lumen to an optimum level of 1.5 to 3.0, which is essential for the activity of gastric enzymes like [[pepsin]].
2. **Protein Denaturation:** The strong acidic environment denatures dietary proteins, causing their three-dimensional structures to unfold. This unfolding makes internal peptide bonds accessible to the action of proteases.
3. **Zymogen Activation:** HCl acts as an activating agent to convert inactive proenzymes into their active forms.

#### Enzymes of Gastric Digestion

**1. Pepsin**
*   **Secretion:** Pepsin is secreted by the [[chief cells]] (zymogen cells) of the stomach as an inactive precursor called pepsinogen.
*   **Activation:** The conversion of pepsinogen to active pepsin is initiated by hydrochloric acid, which removes a 44-amino acid peptide from the N-terminal end of the molecule. Once a small amount of active pepsin is formed, it undergoes autocatalysis (autoactivation) to rapidly cleave and activate the remaining pepsinogen molecules.
*   **Mechanism of Action:** Pepsin is an [[Digestion of Proteins|endopeptidase]] with an optimum pH of around 2.0. It selectively catalyzes the hydrolysis of peptide bonds formed by the carboxyl groups of specific amino acids: [[phenylalanine]], [[tyrosine]], [[tryptophan]], and [[methionine]].
*   **End Products:** The action of pepsin breaks down large, intact proteins into smaller polypeptides and oligopeptides, along with some free [[amino acids]].

**2. Rennin (Chymosin)**
*   **Target Population:** [[Rennin]] is actively secreted in infants but is completely absent in the gastric juice of human adults.
*   **Function:** It is primarily responsible for the curdling of milk in the infant stomach, which delays gastric emptying and allows more time for digestion.
*   **Mechanism of Action:** In the presence of calcium ions, rennin acts on the milk protein casein and converts it into insoluble paracasein (calcium paracaseinate). This denatured protein is then easily and effectively digested by pepsin.

**3. Gastriscin**
*   **Secretion & Activation:** Secreted as an inactive zymogen into the gastric juice and activated in the presence of hydrochloric acid.
*   **Mechanism of Action:** Acts as a proteinase with an optimum pH of 3 to 4, requiring an acidic medium to effectively cleave proteins.

**4. Gelatinase**
*   **Function:** Specifically acts to hydrolyze gelatin into smaller polypeptides.
*   **Mechanism of Action:** Functions efficiently in the highly acidic medium of the stomach.

#### Summary of Gastric Proteolytic Enzymes

| Enzyme | Secreted As | Activating Agent | Target Substrate | Action/End Products |
| :--- | :--- | :--- | :--- | :--- |
| **Pepsin** | Pepsinogen | Hydrochloric acid, Autoactivation | Aromatic and sulfur-containing amino acids | Cleaves into polypeptides and oligopeptides |
| **Rennin** | Prorennin | Hydrochloric acid | Casein (Milk protein) | Forms paracasein (requires Ca2+) |
| **Gastriscin** | Zymogen form | Hydrochloric acid | Dietary proteins | Breaks down proteins at pH 3-4 |
| **Gelatinase** | Active form | Acidic medium | Gelatin | Hydrolyzes into polypeptides |

*Note: After gastric digestion is complete, the acidic chyme containing polypeptides and oligopeptides passes into the small intestine where it undergoes further digestion by pancreatic endopeptidases and exopeptidases.*

#### Mnemonic for Pepsin's Target Amino Acids
To remember the specific amino acids whose carboxyl bonds are cleaved by pepsin, use the mnemonic:
**"Pepsin Thinks Those Meats Promptly Melt!"**
*   **P**henylalanine
*   **T**yrosine
*   **T**ryptophan
*   **M**ethionine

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
