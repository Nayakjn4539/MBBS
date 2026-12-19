---
status: pending
tags: []
subject: Biochemistry
topic: Lipid Chemistry
up: 197
---

# Saturated fatty acids

### Definition and Structural Characteristics
Saturated fatty acids are a class of [[lipids]] characterized by an unbranched or branched aliphatic hydrocarbon chain terminating in a carboxyl group (-COOH). 
*   **Saturation:** They contain **no double bonds** between the carbon atoms in their hydrocarbon chain, meaning every carbon atom is fully "saturated" with hydrogen atoms.
*   **General Formula:** They generally follow the chemical formula $CH_3(CH_2)_nCOOH$ or $C_n H_{2n+1}COOH$.
*   **Spatial Configuration:** Due to the absence of cis-double bonds, the hydrocarbon chains are highly flexible but tend to adopt a fully extended, straight zigzag conformation. 

> [!warning] Diagram Alert
> Chemical structure of a typical saturated fatty acid showing the fully extended hydrocarbon chain and the carboxyl group

### Nomenclature and Numbering
*   **Suffix:** In the systematic nomenclature (Genevan system), saturated fatty acids end with the suffix **"-anoic acid"** (e.g., an 8-carbon saturated fatty acid is octanoic acid).
*   **Numbering Systems:** 
    *   **Standard System:** Carbon atoms are numbered starting from the carboxyl carbon as Carbon-1 (C1). Carbon-2 is referred to as the $\alpha$-carbon, Carbon-3 as the $\beta$-carbon, and Carbon-4 as the $\gamma$-carbon.
    *   **Omega ($\omega$) System:** The terminal methyl carbon at the distal end of the chain is always designated as the $\omega$-carbon (or n-carbon), regardless of the total chain length.

### Classification by Chain Length
Based on the total number of carbon atoms, saturated fatty acids are classified into four major categories:

| Category | Carbon Chain Length | Examples (Common Name) | Systematic Name | Dietary Sources |
| :--- | :--- | :--- | :--- | :--- |
| **Short-chain fatty acids (SCFA)** | < 6 carbons | Acetic acid (C2)<br>Propionic acid (C3)<br>Butyric acid (C4) | Ethanoic acid<br>Propanoic acid<br>Butanoic acid | Vinegar, Butter, [[Milk]] |
| **Medium-chain fatty acids (MCFA)** | 8 to 14 carbons | Caprylic acid (C8)<br>Capric acid (C10)<br>Lauric acid (C12)<br>Myristic acid (C14) | Octanoic acid<br>Decanoic acid<br>Dodecanoic acid<br>Tetradecanoic acid | Coconut oil, Breast milk |
| **Long-chain fatty acids (LCFA)** | 16 to 24 carbons | Palmitic acid (C16)<br>Stearic acid (C18)<br>Arachidic acid (C20) | Hexadecanoic acid<br>Octadecanoic acid<br>Eicosanoic acid | Body fat, Vegetable oils, Peanut oil |
| **Very-long-chain fatty acids (VLCFA)** | > 24 carbons | Lignoceric acid (C24) | Tetracosanoic acid | Brain lipids, [[Sphingomyelin]] |

*Note: Palmitic acid and [[Stearic acid]] are the most abundant saturated fatty acids found in human body fat.*

> **Mnemonic for Even-Chain Saturated Fatty Acids (C12 to C20):**
> **L**et **M**y **P**al **S**tay **A**round!
> *   **L**auric (C12)
> *   **M**yristic (C14)
> *   **P**almitic (C16)
> *   **S**tearic (C18)
> *   **A**rachidic (C20)

### Physical and Chemical Properties
*   **Melting Point:** The melting point of saturated fatty acids increases directly with the length of the hydrocarbon chain.
*   **Consistency:** Saturated fatty acids ranging from 12:0 to 24:0 pack together tightly in nearly crystalline arrays because their straight chains allow for extensive van der Waals contact. As a result, they have a waxy, hard solid consistency at room temperature. 
*   **Solubility:** Their hydrophobic hydrocarbon chain renders them poorly soluble in water. Solubility decreases exponentially as the chain length increases.

### Digestion, Absorption, and Transport
The metabolism of saturated fatty acids varies significantly depending on their carbon chain length:

| Feature | SCFAs & MCFAs (< 14 Carbons) | LCFAs (≥ 16 Carbons) |
| :--- | :--- | :--- |
| **Digestion requirements** | Do not require pancreatic lipase or [[bile salts]] for digestion. | Absolutely require pancreatic lipase and bile salts for micelle formation. |
| **Absorption route** | Diffuse directly across the intestinal mucosa into the portal circulation. | Must be re-esterified into triacylglycerol inside the enterocyte. |
| **Transport in blood** | Transported bound to [[Albumin\|serum albumin]] in the portal vein directly to the liver. | Packaged into [[chylomicrons]] and transported via the lymphatic system before entering systemic blood. |
| **Mitochondrial Entry** | Enter the mitochondria directly without the need for a carrier. | Strictly require the carnitine shuttle to cross the inner mitochondrial membrane for [[Beta-oxidation]]. |

> [!warning] Diagram Alert
> Flowchart comparing the absorption and transport pathways of short/medium-chain saturated fatty acids versus long-chain saturated fatty acids

### Clinical and Biomedical Significance

#### 1. Cardiovascular Disease Risk
*   **Atherosclerosis and CHD:** High dietary intake of saturated fats is strongly and positively associated with elevated levels of total plasma [[cholesterol]] and [[Lipid Metabolism And Transport/Cholesterol\|LDL cholesterol]] (LDL-C). This elevation is a major risk factor for [[atherosclerosis]] and coronary heart disease (CHD).
*   **Differential Effects:** Not all saturated fatty acids have the same effect on lipid profiles. Myristic acid (C14) and Palmitic acid (C16) are highly potent at increasing plasma cholesterol levels. In contrast, Stearic acid (C18) has a neutral or minimal effect on blood cholesterol levels.

#### 2. Obesity and Metabolic Syndrome
*   Excessive consumption of saturated fats contributes heavily to caloric excess. The body efficiently stores these as triacylglycerol in adipose tissue, leading to obesity. Truncal obesity driven by fat deposition is heavily linked to [[Metabolic Syndrome|insulin resistance]] and metabolic syndrome.

#### 3. Energy Yield
*   Saturated fatty acids are a highly concentrated energy source. Upon complete oxidation via Beta-oxidation and the Tricarboxylic acid cycle, a fully saturated 16-carbon fatty acid (Palmitic acid) yields a net of 106 ATP molecules (after accounting for the 2 ATP equivalents used during activation).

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
