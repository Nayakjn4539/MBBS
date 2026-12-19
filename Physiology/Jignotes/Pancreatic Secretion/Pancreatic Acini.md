---
status: pending
tags: []
subject: Physiology
topic: Pancreatic Secretion
up: 637
---

# Pancreatic Acini

### Functional Anatomy and Structure of Pancreatic Acini

The [[exocrine pancreas]] is a compound alveolar gland that structurally resembles the [[salivary glands]]. It constitutes approximately 80% of the total mass of the [[pancreas]] and is primarily responsible for producing the digestive enzymes necessary for nutrient assimilation.

*   **Structural Unit:** The fundamental secretory unit of the exocrine pancreas is the pancreatic acinus (plural: acini).
*   **Cellular Composition:** Each acinus is a sac-like dilatation lined by a single layer of pyramidal or columnar acinar cells. 
*   **Intracellular Organization:** 
    *   The basolateral region contains a prominent rough endoplasmic reticulum and [[Golgi apparatus]] for high-volume protein synthesis.
    *   The apical region is densely packed with zymogen granules (secretory vesicles) that store inactive precursor enzymes.
*   **Ductal Drainage:** The acinar cells line the blind ends of a branching ductular system. The secretions from the acini empty into intercalated ducts, which coalesce into intralobular ducts, interlobular ducts, and finally the main pancreatic duct.

> [!warning] Diagram Alert
> structure of a pancreatic acinus showing single layer of epithelial cells with apical zymogen granules draining into intercalated ductules

### Composition of Acinar Secretion

Acinar cells produce a primary secretion consisting of organic constituents (primarily enzymes) dissolved in an isotonic fluid that has an ionic composition comparable to plasma. This enzyme-rich fluid is responsible for the digestion of carbohydrates, proteins, and lipids. 

| Enzyme Category | Specific Secretory Products |
| :--- | :--- |
| **Precursors of Proteases (Zymogens)** | Trypsinogen, Chymotrypsinogen, Proelastase, Procarboxypeptidase A, Procarboxypeptidase B |
| **Carbohydrate-Digesting Enzymes** | [[Pancreatic amylase]] |
| **Lipid-Digesting Enzymes/Precursors** | Pancreatic lipase, Nonspecific esterase, Prophospholipase A2 |
| **Nucleases** | Deoxyribonuclease, Ribonuclease |
| **Regulatory Factors** | Procolipase, Trypsin inhibitors, Monitor peptide |

*Note: The highly alkaline, bicarbonate-rich aqueous component of [[pancreatic juice]] is primarily secreted by the epithelial cells lining the pancreatic ducts, not the acinar cells.*

### Mechanism and Regulation of Acinar Secretion

The synthesis and exocytosis of enzymes from zymogen granules into the acinar lumen is heavily regulated by neuroendocrine signals, primarily responding to the presence of chyme in the [[Parts of GI System|duodenum]]. 

#### Primary Stimuli and Receptors
1.  **[[Cholecystokinin#Cholecystokinin|Cholecystokinin]] (CCK):** 
    *   Secreted by I cells of the duodenal mucosa in response to luminal amino acids and fatty acids.
    *   Binds to CCK-1 receptors on the basolateral membrane of acinar cells.
    *   **Intracellular Mechanism:** Activates phospholipase C (PLC), leading to the generation of inositol 1,4,5-trisphosphate (IP3) and diacylglycerol (DAG). IP3 triggers the release of intracellular [[calcium]] from the [[endoplasmic reticulum]], which drives the fusion of zymogen granules with the apical membrane via [[exocytosis]].
2.  **[[Acetylcholine]] (ACh):** 
    *   Released by postganglionic parasympathetic fibers (via the vagus nerve) during the cephalic and gastric phases of digestion.
    *   Binds to M3 muscarinic receptors on acinar cells.
    *   **Intracellular Mechanism:** Operates via the same calcium-dependent phospholipase C pathway as CCK, resulting in a synergistic increase in enzyme secretion.
3.  **Other Modulators:**
    *   Gastrin-releasing peptide (GRP) and Substance P also stimulate acinar secretion via calcium-dependent pathways.
    *   [[Secretin]] and Vasoactive intestinal polypeptide (VIP) primarily target duct cells via [[cyclic AMP]] (cAMP) to stimulate aqueous secretion, but they weakly potentiate the enzyme-secreting actions of CCK and ACh on acinar cells.

> [!warning] Diagram Alert
> intracellular signaling pathways in pancreatic acinar cells showing acetylcholine and cholecystokinin receptors activating phospholipase C and driving calcium mediated exocytosis

> **Mnemonic for Acinar Secretion Triggers:**
> **A C A C** (Acini Concentrate Abundant Calcium)
> **A**cetylcholine & **C**CK cause **A**cinar **C**alcium release (which drives enzyme exocytosis).

### Applied Physiology: Protection Against Autodigestion

The powerful proteolytic enzymes synthesized by the acinar cells pose a significant risk of digesting the pancreatic tissue itself. The pancreas employs several fail-safes:
1.  **Zymogen Packaging:** Enzymes are synthesized and stored as inactive precursors (zymogens). They are only activated in the small intestine after [[Digestion of Proteins|enterokinase]] (enteropeptidase) cleaves trypsinogen into active [[trypsin]].
2.  **Trypsin Inhibitors:** Acinar cells co-secrete trypsin inhibitors into the pancreatic juice to immediately neutralize any traces of trypsin that might activate prematurely inside the pancreas.
3.  **Enzyme Degradation:** Active trypsin has the ability to degrade other trypsin molecules, neutralizing rogue activation.

#### Acute Pancreatitis
If the protective mechanisms are breached (e.g., via a stone obstructing the ampulla of Vater or genetic mutations in trypsin/trypsin inhibitors), premature activation of trypsin occurs within the pancreatic acini. This sparks a vicious cascade where trypsin activates all other stored zymogens internally, leading to rapid autodigestion of the pancreatic tissue, severe epigastric pain, and systemic [[Termination of Acute Inflammatory Response|inflammatory response]].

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
