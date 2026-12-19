---
status: pending
tags: []
subject: Biochemistry
topic: Amino Acid Metabolism
up: 473
---
# Intestinal Protein Digestion

### The Environment and Initial Triggers
The digestion of dietary proteins in the small intestine constitutes the major phase of protein breakdown. As the acidic chyme containing partially digested proteins (from stomach [[pepsin]] activity) enters the duodenum, it triggers the release of two key intestinal hormones:
*   **[[Secretin]]**: Stimulates the pancreas to secrete a bicarbonate-rich fluid ($HCO_3^-$), which neutralizes the acidic chyme and raises the intestinal pH to an optimal level (around pH 7 to 8) for pancreatic protease activity.
*   **[[Cholecystokinin#Cholecystokinin|Cholecystokinin]] (CCK)**: Stimulates the release of a suite of inactive proenzymes (zymogens) from the exocrine pancreas into the intestinal lumen.

### Activation of Pancreatic Zymogens
To protect the pancreas from autodigestion, proteolytic enzymes are synthesized and secreted as inactive zymogens. Their activation in the intestinal lumen is a tightly regulated cascade.

1. **The Master Activator**: The mucosal cells of the small intestine (brush border) secrete an enzyme called **[[Digestion of Proteins|enteropeptidase]]** (formerly **enterokinase**).
2. **Trypsinogen Activation**: Enteropeptidase specifically cleaves a hexapeptide from the N-terminus of trypsinogen to form the active enzyme **[[trypsin]]**.
3. **The Cascade**: Once formed, trypsin acts as the master trigger, auto-activating more trypsinogen and cleaving the other pancreatic zymogens into their active forms:
    *   Chymotrypsinogen $\rightarrow$ **Chymotrypsin**
    *   Proelastase $\rightarrow$ **Elastase**
    *   Procarboxypeptidases A and B $\rightarrow$ **Carboxypeptidase A** and **Carboxypeptidase B**

> [!warning] Diagram Alert
> Flowchart showing the zymogen activation cascade in the small intestine, starting from Enteropeptidase activating Trypsinogen, and Trypsin subsequently activating all other pancreatic zymogens

> **Mnemonic to remember Pancreatic Proteases:**
> **T**all **C**hemists **E**at **C**old **P**eptides
> **T**rypsin, **C**hymotrypsin, **E**lastase, **C**arboxypeptidases, **P**eptidases

### Pancreatic Proteases (The Luminal Phase)
The activated pancreatic enzymes work synergistically to hydrolyze polypeptide chains into oligopeptides and free amino acids. They are divided into two functional classes based on where they cleave the peptide chain.

#### 1. Endopeptidases
These enzymes cleave *internal* peptide bonds within the protein molecule, breaking large polypeptides into smaller oligopeptides.

#### 2. Exopeptidases
These enzymes cleave *terminal* peptide bonds, releasing individual free amino acids from the ends of the polypeptide chain.

| Enzyme | Class | Cleavage Specificity (Acts on bonds adjacent to...) |
| :--- | :--- | :--- |
| **Trypsin** | Endopeptidase | Basic amino acids: **[[Arginine]]**, **[[Lysine]]** |
| **Chymotrypsin** | Endopeptidase | Aromatic and bulky hydrophobic amino acids: **[[Tyrosine]]**, **[[Tryptophan]]**, **[[Phenylalanine]]**, **[[Methionine]]**, **[[Leucine]]** |
| **Elastase** | Endopeptidase | Small neutral/aliphatic amino acids: **[[Alanine]]**, **[[Glycine]]**, **[[Serine]]** |
| **Carboxypeptidase A** | Exopeptidase | C-terminal aromatic or neutral/branched amino acids (Zinc-containing metalloenzyme) |
| **Carboxypeptidase B** | Exopeptidase | C-terminal basic amino acids: **Arginine**, **Lysine** |

### Brush Border Enzymes (The Mucosal Phase)
The luminal digestion by pancreatic enzymes yields a mixture of free amino acids and small oligopeptides (mainly dipeptides and tripeptides). The digestion is further advanced by ectoenzymes located on the luminal surface (brush border) of the intestinal [[Absorption of Carbohydrates|enterocytes]].

*   **Aminopeptidases**: These are exopeptidases that repeatedly cleave amino acids from the N-terminal end of short peptides. An important example is **Leucine aminopeptidase**, which requires metal ion cofactors like $Zn^{2+}$, $Mn^{2+}$, or $Mg^{2+}$.
*   **Dipeptidases**: Located on the brush border, these cleave specific dipeptides into two free amino acids.

### Intracellular Digestion
While single free amino acids are absorbed directly, many dipeptides and tripeptides are actively transported intact into the enterocytes via specific proton-linked peptide transporters (e.g., PEPT1).
*   Once inside the cytosol of the enterocyte, intracellular **dipeptidases** and **tripeptidases** hydrolyze these remaining small peptides.
*   As a result, almost exclusively free amino acids are released from the basolateral side of the enterocyte into the portal circulation.

### Absorption of Intact Proteins
*   **Neonates**: The small intestine of newborns can absorb intact proteins through transcytosis. This is physiologically vital for the absorption of maternal **[[IgA#Immunoglobulin A|Immunoglobulin A]]** (**[[IgA]]**) from colostrum, providing passive immunity to the infant.
*   **Adults**: Intact proteins are generally not absorbed. If trace amounts of intact proteins or large polypeptides manage to cross the intestinal mucosa, they can trigger an immune antibody response, forming the biochemical basis for many **food allergies**.

### Clinical Correlations of Intestinal Protein Digestion

*   **[[Celiac Disease]] (Gluten Enteropathy/Celiac Sprue)**: An immune-mediated disease of malabsorption triggered by the ingestion of **gluten** (or its breakdown product, **gliadin**), a protein found in wheat, barley, and rye. Incomplete digestion of gluten leads to toxic peptides that cause intestinal mucosal damage, villous atrophy, and severe malabsorption.
*   **Pancreatic Insufficiency**: Diseases such as **[[chronic pancreatitis]]**, **[[cystic fibrosis]]**, or surgical removal of the pancreas lead to a deficiency of pancreatic proteases. This results in incomplete protein and fat digestion, leading to **[[Bile Salts|steatorrhea]]** (fatty stools) and the appearance of undigested protein in the feces.
*   **Hartnup Disease**: A genetic defect in the transport protein (SLC6A19) responsible for the intestinal absorption and renal reabsorption of neutral amino acids, especially **tryptophan**. Because tryptophan is a precursor for **[[Vitamin B3|niacin]]** synthesis, patients often present with pellagra-like symptoms (dermatitis, diarrhea, dementia).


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
