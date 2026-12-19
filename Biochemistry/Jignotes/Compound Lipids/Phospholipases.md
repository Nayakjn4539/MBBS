---
status: pending
tags: []
subject: Biochemistry
topic: Compound Lipids
up: 462
---

# Phospholipases

Phospholipases are a specialized group of hydrolytic enzymes that catalyze the degradation of [[phospholipids]] (such as [[glycerophospholipids]] and sphingophospholipids) by cleaving specific ester or phosphodiester bonds. They play a critical role in lipid digestion, membrane remodeling, and the generation of intracellular second messengers.

> [!warning] Diagram Alert
> Chemical structure of a glycerophospholipid (like lecithin) illustrating the specific cleavage sites for Phospholipase A1, A2, C, and D

#### Classification and Specificity of Phospholipases
Different phospholipases target specific bonds within the phospholipid molecule. The primary substrate used to define their action is usually [[phosphatidylcholine]] (also known as lecithin).

| Enzyme | Cleavage Site | Products Formed |
| :--- | :--- | :--- |
| **Phospholipase A1** | Ester bond at the sn-1 position (C1 of glycerol) | Free fatty acid + 2-acyl lysophospholipid |
| **[[Phospholipases\|Phospholipase A2]]** | Ester bond at the sn-2 position (C2 of glycerol) | Free fatty acid (often unsaturated) + lysolecithin |
| **Phospholipase B** <br>*(Lysophospholipase)* | Ester bond of a lysophospholipid (at sn-1 or sn-2) | Free fatty acid + glycerylphosphorylcholine |
| **Phospholipase C** | Phosphodiester bond between glycerol and phosphate | Diacylglycerol (DAG) + phosphorylcholine |
| **Phospholipase D** | Phosphodiester bond between phosphate and nitrogenous base | Phosphatidic acid + Nitrogenous base (e.g., choline) |

**Mnemonic to remember Phospholipase Cleavage Sites:**
*Just remember **A-A-C-D = 1-2-P-B***
*   **A1** cuts at position **1**
*   **A2** cuts at position **2**
*   **C** cuts before the **P**hosphate (releasing DAG)
*   **D** cuts before the **B**ase (leaving Phosphatidic acid)

#### Key Types of Phospholipases in Human Physiology

**1. Phospholipase A2 (PLA2)**
*   **Digestion:** Pancreatic phospholipase A2 digests dietary glycerophospholipids. It is secreted as an inactive zymogen, activated by [[trypsin]], and requires calcium ions and [[bile salts]] for optimal activity. 
*   **Eicosanoid Synthesis:** Membrane-bound PLA2 cleaves the sn-2 position to release [[arachidonic acid]], which is the rate-limiting precursor for [[prostaglandins]], [[thromboxanes]], and [[leukotrienes]].
*   **Inhibition:** PLA2 activity is potently inhibited by [[glucocorticoids]] (e.g., [[cortisol]]), which is the basis for their strong anti-inflammatory action.
*   **Toxins:** Several pathogenic bacteria and snake venoms are incredibly rich in PLA2. The rapid production of lysolecithin (a potent biological detergent) dissolves cell membranes and causes massive hemolysis and tissue necrosis.

**2. Phospholipase C (PLC)**
*   **Signal Transduction:** A highly regulated membrane-bound PLC acts on phosphatidylinositol 4,5-bisphosphate (PIP2) to release two vital intracellular second messengers:
    1.  **Inositol 1,4,5-trisphosphate (IP3):** Mobilizes intracellular [[calcium]] from the [[endoplasmic reticulum]].
    2.  **Diacylglycerol (DAG):** Activates protein kinase C.
*   **Bacterial Toxins:** Found in the alpha-toxin of *[[Clostridium perfringens]]* and other bacilli, contributing to their lethal effects by destroying cell membranes.

**3. Sphingomyelinase (A specialized Phospholipase C)**
*   **Function:** A lysosomal phospholipase that specifically degrades [[sphingomyelin]] (a sphingophospholipid) by cleaving it into [[ceramide]] and phosphorylcholine.
*   **Pathology:** A genetic deficiency of acid sphingomyelinase causes **[[Niemann-Pick disease]]** (Types A and B).
    *   *Features:* Accumulation of sphingomyelin in the monocyte-macrophage system, leading to severe [[Chronic Liver Disease|hepatosplenomegaly]], neurodegeneration (in Type A), and a characteristic cherry-red spot on the macula.
    *   *Histology:* Foam cells (lipid-laden macrophages) frequently showing characteristic zebra body inclusions.

#### Biological Functions of Phospholipases
*   **Dietary Lipid Digestion:** Breakdown of complex phospholipids into absorbable free fatty acids and lysophospholipids within the small intestine.
*   **Membrane Remodeling:** Continuous removal and replacement of oxidized or damaged fatty acids within the lipid bilayer to maintain membrane fluidity.
*   **Signal Transduction:** Liberation of secondary messengers (DAG, IP3) and active lipid mediators (arachidonic acid, platelet-activating factor).
*   **Defense & Pathogenicity:** Secreted by macrophages to destroy microbial membranes; conversely used by microbes/venoms to destroy host tissues.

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
