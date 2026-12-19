---
status: pending
tags: []
subject: Biochemistry
topic: Enzymology-Enzyme Kinetics
up: 128
---
# Serine Proteases

### Overview of Serine Proteases
Serine proteases are a major family of proteolytic enzymes characterized by the presence of a highly reactive serine residue at their active site. They are responsible for catalyzing the hydrolysis of peptide bonds in proteins and play critical roles in various physiological processes including digestion, blood coagulation, and immune responses. 

### The Catalytic Triad and Mechanism of Action
The catalytic efficiency of these enzymes relies on a highly conserved geometric arrangement of three specific amino acids in the active site, known as the Ser-His-Asp catalytic triad. 

*   **[[Serine]] (Ser):** Acts as a strong nucleophile that attacks the carbonyl carbon of the [[Peptide bond formation|peptide bond]] to be cleaved.
*   **[[Histidine]] (His):** Acts as a general acid-base catalyst. It accepts a proton from serine, making the serine oxygen highly nucleophilic. 
*   **Aspartate (Asp):** Stabilizes the positively charged histidine via electrostatic interactions, aligning the histidine in the correct orientation.

**Enzyme Kinetics and Covalent Catalysis:**
*   **Covalent Catalysis:** The mechanism involves the formation of a transient covalent bond between the active site serine and the substrate, forming an intermediate acyl-enzyme complex.
*   **Ping-Pong Mechanism:** In enzyme kinetics, serine proteases follow a Ping-pong reaction mechanism (a type of Bi-Bi reaction). In this process, one or more products are released before all substrates have bound to the enzyme.

> [!warning] Diagram Alert
> A schematic of the Ser-His-Asp catalytic triad showing the charge relay system and the formation of the acyl-enzyme intermediate during peptide bond cleavage

### Zymogen Activation
To prevent autodigestion of the tissues that synthesize them, most serine proteases are secreted as inactive precursors called zymogens or proenzymes (e.g., trypsinogen, chymotrypsinogen, proelastase). 
*   They undergo **irreversible covalent modification** via targeted proteolytic cleavage to reveal their functional active sites.
*   *Example:* Trypsinogen is cleaved by [[Digestion of Proteins|enterokinase]] in the intestine to form active [[trypsin]], which then autocatalytically activates more trypsinogen and other pancreatic zymogens.

### Substrate Specificity
While the catalytic mechanism across serine proteases is identical, their substrate specificity varies greatly depending on the structure of their binding pocket. 

| Enzyme | Specificity (Cleaves at carboxyl side of...) | Examples of Target Amino Acids |
| :--- | :--- | :--- |
| **Trypsin** | Basic amino acids | [[Arginine]], [[Lysine]] |
| **Chymotrypsin** | Bulky hydrophobic amino acids / Aromatic | [[Phenylalanine]], [[Tyrosine]], [[Tryptophan]] |
| **Elastase** | Small neutral amino acids | [[Alanine]], [[Glycine]] |

> *Mnemonic for Specificity:* 
> **Try** to be **Basic** (**Try**psin = **Basic** amino acids).
> **Chymo** loves **Aroma** (**Chymo**trypsin = **Aromatic** bulky amino acids).
> **Elastic** bands are **Small** (**Elastase** = **Small** neutral amino acids).

### Important Examples and Physiological Roles
Serine proteases are ubiquitous and mediate several vital cascade reactions. 

1. **Digestion:** Trypsin, Chymotrypsin, and Elastase break down dietary proteins in the gastrointestinal tract.
2. **Blood Coagulation:** Factors such as [[Direct Thrombin Inhibitors\|Thrombin]] (Factor IIa), [[Coagulation Cascade)|Factor VIIa]], Factor IXa, Factor Xa, and Factor XIa are serine proteases operating in the coagulation cascade.
3. **Fibrinolysis:** Plasmin (dissolves blood clots), Tissue plasminogen activator (t-PA), and [[Direct Thrombin Inhibitors|Urokinase]].
4. **Complement Activation:** C1r and C1s initiate the classic complement pathway.
5. **Tumor Markers:** [[Prostate Specific Antigen]] (PSA), also known as Kallikrein-related peptidase 3 (KLK3), is a serine protease secreted by the prostate gland. 

### Serine Protease Inhibitors (Serpins)
To strictly regulate their activity, the body produces specific [[protease inhibitors]] called serpins (serine protease inhibitors). 

*   **Alpha-1-antitrypsin (AAT):** The major inhibitor of neutrophil elastase in the lungs.
*   **Antithrombin III:** Inhibits thrombin and Factor Xa. Its inhibitory action is heavily accelerated by the anticoagulant [[heparin]].
*   **Alpha-2-macroglobulin:** A broad-spectrum protease inhibitor in the plasma that traps proteases.

### Clinical Correlations
*   **Alpha-1-Antitrypsin Deficiency:** A genetic defect in AAT leads to uninhibited neutrophil elastase activity. This causes the destruction of alveolar elastin, leading to early-onset panacinar emphysema. It also causes liver cirrhosis due to the accumulation of misfolded AAT proteins in [[Bilirubin Metabolism|hepatocytes]].
*   **[[Acute Pancreatitis]]:** Premature, intra-pancreatic activation of trypsinogen to trypsin leads to autodigestion of the pancreas. 
*   **Tumor Metastasis:** Increased synthesis and secretion of urokinase plasminogen activator by cancer cells promotes the breakdown of the [[Pathogenesis of Atherosclerosis|extracellular matrix]], facilitating tissue invasion and [[metastasis]].
*   **Myocardial Infarction Therapy:** Synthetic or recombinant Tissue plasminogen activator (rt-PA) and Urokinase are administered therapeutically as "clot busters" to convert plasminogen into active plasmin and dissolve obstructive thrombi.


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
