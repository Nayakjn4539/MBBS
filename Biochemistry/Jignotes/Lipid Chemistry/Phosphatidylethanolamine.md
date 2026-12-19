---
status: pending
tags: []
subject: Biochemistry
topic: Lipid Chemistry
up: 206
---

# Phosphatidylethanolamine

### Phosphatidylethanolamine (Cephalin)

Phosphatidylethanolamine (often referred to clinically and historically as cephalin) is a major class of [[glycerophospholipids]] found abundantly in biological membranes. It plays critical structural and functional roles in cellular physiology, particularly within the nervous tissue and the blood coagulation cascade.

#### Structural Chemistry
Phosphatidylethanolamine is an amphipathic molecule, meaning it possesses both a hydrophilic (polar) head and a hydrophobic (non-polar) tail. Its structural components include:
*   **Backbone:** A 3-carbon [[glycerol]] molecule.
*   **Carbon-1 (sn-1):** Esterified to a saturated fatty acid (commonly palmitic acid or [[stearic acid]]).
*   **Carbon-2 (sn-2):** Esterified to a long-chain polyunsaturated fatty acid (PUFA) (commonly [[arachidonic acid]], linoleic acid, or [[docosahexaenoic acid]]).
*   **Carbon-3 (sn-3):** Esterified to phosphoric acid, which is in turn linked to the nitrogenous base ethanolamine via a phosphodiester bond. 

*(Note: The core structure without the ethanolamine base is known as phosphatidic acid).*

> [!warning] Diagram Alert
> Chemical structure of Phosphatidylethanolamine highlighting the glycerol backbone, hydrophobic fatty acid tails at sn-1 and sn-2, and the hydrophilic phosphodiester-linked ethanolamine head group at sn-3

#### Biosynthesis (Anabolism)
The synthesis of cephalin occurs primarily in the [[endoplasmic reticulum]] via two distinct biochemical pathways:

**1. De Novo Synthesis (The Kennedy Pathway)**
This is the primary pathway utilizing dietary or endogenously synthesized ethanolamine.
*   **Phosphorylation:** Ethanolamine is phosphorylated by *ethanolamine kinase* using ATP to form phosphoethanolamine.
*   **Activation:** Phosphoethanolamine reacts with CTP, catalyzed by *CTP:phosphoethanolamine cytidylyltransferase*, generating the high-energy intermediate CDP-ethanolamine.
*   **Condensation:** CDP-ethanolamine condenses with a diacylglycerol (DAG) molecule, catalyzed by *CDP-ethanolamine:diacylglycerol phosphoethanolamine transferase*, releasing CMP and forming phosphatidylethanolamine.

**2. Decarboxylation Pathway**
*   [[Phosphatidylserine]] undergoes decarboxylation catalyzed by the enzyme phosphatidylserine decarboxylase to yield phosphatidylethanolamine.

> [!warning] Diagram Alert
> Flowchart demonstrating the dual biosynthetic pathways of Phosphatidylethanolamine: the CDP-ethanolamine Kennedy pathway and the Phosphatidylserine decarboxylation pathway

#### Degradation (Catabolism)
Like all [[phospholipids]], cephalin is degraded by a family of enzymes known as [[phospholipases]], which cleave specific ester bonds:
*   **Phospholipase A1:** Cleaves the fatty acid at the sn-1 position.
*   **Phospholipase A2:** Cleaves the polyunsaturated fatty acid at the sn-2 position (releasing arachidonic acid).
*   **Phospholipase C:** Cleaves the phosphate group attached to the glycerol backbone, producing diacylglycerol and phosphoethanolamine.
*   **Phospholipase D:** Cleaves after the phosphate, releasing the free ethanolamine base and leaving phosphatidic acid.

#### Biochemical Functions and Physiological Significance

*   **Cell Membrane Structure:** It is the second most abundant phospholipid in animal cell membranes. It is preferentially distributed in the **inner leaflet** (cytosolic side) of the [[plasma membrane]]. Its conical shape helps induce curvature in membranes, facilitating membrane fusion, budding, and vesicle formation.
*   **Blood Coagulation:** Cephalin is an essential lipid component of thromboplastin (Tissue Factor or Coagulation Factor III). It provides the necessary negatively charged phospholipid surface for the assembly and activation of coagulation factor complexes in the blood coagulation cascade.
*   **White Matter & Nervous Tissue:** It is highly enriched in the myelin sheath of nerves and the white matter of the brain.
*   **Precursor for Lecithin:** Phosphatidylethanolamine can be converted into [[phosphatidylcholine]] (lecithin) in the liver. This requires three sequential methylation reactions catalyzed by *phosphatidylethanolamine N-methyltransferase* (PEMT), utilizing [[S-adenosylmethionine]] (SAM) as the methyl donor.
*   **Source of Eicosanoids:** Because the sn-2 position is rich in arachidonic acid, cleavage by phospholipase A2 releases this precursor for the synthesis of inflammatory mediators called [[eicosanoids]] (e.g., [[prostaglandins]], [[leukotrienes]], [[thromboxanes]]).

#### Comparison: Cephalin vs. Lecithin

| Feature | Cephalin | Lecithin |
| :--- | :--- | :--- |
| **Chemical Name** | Phosphatidylethanolamine | Phosphatidylcholine |
| **Nitrogenous Base** | Ethanolamine | Choline |
| **Major Role** | Blood clotting (thromboplastin), membrane curvature | Lung surfactant (dipalmitoylphosphatidylcholine), major membrane lipid |
| **Interconversion** | Precursor to Lecithin (via methylation) | Formed from Cephalin |

> **Mnemonic for Cephalin's major role:**
> **C E P H A L I N**
> **C**lotting (Essential for thromboplastin)
> **E**thanolamine base
> **P**hospholipid
> **H**ydrophobic tails & **H**ydrophilic head
> **A**rachidonic acid reservoir (at sn-2)
> **L**ocated in inner **L**eaflet
> **I**n Nervous tissue (abundant)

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
