---
status: pending
tags: []
subject: Physiology
topic: Pancreatic Secretion
up: 639
---

# Functions of Pancreatic Enzymes

### **Overview of Pancreatic Enzyme Secretion**
The [[exocrine pancreas]] secretes a highly specialized [[pancreatic juice]] consisting of an aqueous bicarbonate component and an enzymatic component. The enzymatic portion is synthesized and released by the pancreatic acinar cells and is primarily responsible for the chemical digestion of macromolecules in the small intestine. 

### **Proteolytic Enzymes (Protein Digestion)**
To prevent autodigestion of the [[pancreas]], proteolytic enzymes are synthesized, stored in zymogen granules, and secreted as inactive precursors called zymogens. They remain inactive until they reach the [[Parts of GI System|duodenum]].

*   **[[Trypsin]]**: Secreted as inactive trypsinogen. It is activated by [[Digestion of Proteins\|enteropeptidase]] (or enterokinase), an enzyme located on the brush border of the duodenal mucosa. Trypsin splits whole and partially digested [[Protein|proteins]] into smaller peptides. Crucially, **trypsin acts as the master activator** for all other pancreatic zymogens.
*   **Chymotrypsin**: Secreted as inactive chymotrypsinogen and activated by trypsin. It works alongside trypsin as an endopeptidase to cleave internal peptide bonds, reducing proteins into smaller peptides.
*   **Carboxypeptidase (A and B)**: Secreted as inactive procarboxypeptidase and activated by trypsin. It functions as an exopeptidase, cleaving terminal peptide bonds at the carboxyl end to release individual [[amino acids]].
*   **Elastase**: Secreted as inactive proelastase and activated by trypsin. It specifically digests elastin fibers present in dietary meats.

### **Amylolytic Enzymes (Carbohydrate Digestion)**
*   **Pancreatic alpha-amylase**: Secreted in its active form. It hydrolyzes starches, [[glycogen]], and most other [[carbohydrates]] (with the notable exception of [[cellulose]]) by splitting the **Î±-1,4-glycosidic linkages**. The primary end-products of this digestion are [[disaccharides]] (such as [[maltose]]), trisaccharides (maltotriose), and alpha-limit dextrins.

### **Lipolytic Enzymes (Fat Digestion)**
Most fat digestion occurs in the duodenum and depends heavily on pancreatic enzymes working in concert with [[bile salts]].

*   **Pancreatic lipase**: The primary enzyme for fat digestion. It hydrolyzes neutral fats ([[triglycerides]]) at the 1- and 3-positions to yield two [[free fatty acids]] (FFA) and one 2-monoglyceride.
*   **Cholesterol esterase**: Hydrolyzes cholesterol esters into free [[cholesterol]] and [[fatty acids]].
*   **[[Phospholipases|Phospholipase A2]]**: Secreted as inactive prophospholipase A2 and activated by trypsin. It splits fatty acids from [[phospholipids]] (e.g., converting lecithin into lysolecithin).
*   **Colipase**: Although not strictly an enzyme, this essential regulatory factor is secreted as inactive procolipase and activated by trypsin. It functions as a bridging co-factor that binds to both [[bile acids]] and pancreatic lipase. This anchors the lipase to lipid droplets and prevents it from being washed away or inhibited by bile salts.

### **Nucleolytic Enzymes (Nucleic Acid Digestion)**
*   **Deoxyribonuclease (DNase)**: Cleaves deoxyribonucleic acids (DNA) into mononucleotides.
*   **Ribonuclease (RNase)**: Cleaves ribonucleic acids (RNA) into mononucleotides.

### **Regulatory and Protective Factors**
*   **Trypsin inhibitors**: Small proteins synthesized by pancreatic acinar cells and packaged within the same zymogen granules as the digestive enzymes. They prevent the premature activation of trypsin inside the pancreas. A failure of this protective mechanism leads to severe autodigestion of the gland, clinically manifesting as [[acute pancreatitis]].
*   **Monitor peptide**: A releasing factor secreted into the pancreatic juice that helps match the release of [[cholecystokinin]] (CCK) from duodenal I cells to the physiological need for digestive enzymes in the small intestine.

> [!warning] Diagram Alert
> Flowchart demonstrating the activation cascade of pancreatic zymogens in the duodenum, starting with Enteropeptidase activating Trypsinogen into Trypsin, which subsequently activates Chymotrypsinogen, Proelastase, Procarboxypeptidase, Prophospholipase A2, and Procolipase.

### **Summary Table of Pancreatic Enzymes**

| Enzyme Category | Active Enzyme | Inactive Precursor (Zymogen) | Activator | Target Substrate | Major Products |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Proteolytic** | Trypsin | Trypsinogen | Enteropeptidase | Proteins / Peptides | Smaller peptides |
| **Proteolytic** | Chymotrypsin | Chymotrypsinogen | Trypsin | Proteins / Peptides | Smaller peptides |
| **Proteolytic** | Carboxypeptidase | Procarboxypeptidase | Trypsin | Peptides | Individual amino acids |
| **Proteolytic** | Elastase | Proelastase | Trypsin | Elastin fibers | Smaller peptides |
| **Amylolytic** | [[Pancreatic amylase]] | None (secreted active) | Clâ» (requires neutral pH) | [[Starch]] / Glycogen | Maltose, Maltotriose, Alpha-limit dextrins |
| **Lipolytic** | Pancreatic lipase | None (secreted active) | Requires Colipase | Triglycerides | Free fatty acids, 2-monoglycerides |
| **Lipolytic** | Cholesterol esterase | None | Bile salts | Cholesterol esters | Free cholesterol, fatty acids |
| **Lipolytic** | Phospholipase A2 | Prophospholipase A2 | Trypsin | Phospholipids | Fatty acids, Lysophospholipids |
| **Nucleolytic** | Ribonuclease & Deoxyribonuclease | None | N/A | RNA and DNA | Mononucleotides |

### **Helpful Mnemonics**
*Mnemonic for the Master Activator:*
**T**rypsin **T**riggers **T**he **T**eam!
*(Reminds you that Trypsin is the single enzyme responsible for activating all the other pancreatic zymogens).*

*Mnemonic for Major Pancreatic Enzymes:*
**P**ancreas **A**lways **L**eaves **T**hings **C**ompletely **E**mpty!
*   **P**roteases (general)
*   **A**mylase
*   **L**ipase
*   **T**rypsin
*   **C**hymotrypsin
*   **E**lastase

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
