---
status: pending
tags: []
subject: Physiology
topic: Hormone Physiology
up: 824
---


# Membrane Phospholipid-Phospholipase C System

### Overview
The membrane phospholipid-phospholipase C system (also known as the **IP3-DAG pathway**) is a crucial second messenger system utilized by many peptide and amine hormones. Since these hormones are hydrophilic and cannot cross the [[cell membrane]], they bind to a [[G Proteins|G protein-coupled receptor]] (GPCR) on the cell surface. This system transduces the extracellular signal into an intracellular response by cleaving membrane lipids to generate active [[second messengers]].

### Step-by-Step Mechanism of Action

1. **Hormone Binding:** The Functional Organization Of The Human Body And Control Of Internal Environment (first messenger) binds to a specific G protein-coupled receptor on the extracellular surface of the target cell.
2. **G-Protein Activation:** Receptor binding induces a conformational change that activates the associated Gq protein. The $\alpha$-subunit of the Gq protein exchanges GDP for GTP and dissociates from the $\beta\gamma$ subunits.
3. **Enzyme Activation:** The activated G$\alpha$q subunit moves along the inner leaflet of the cell membrane and activates the effector enzyme, Phospholipase C (PLC).
4. **Phospholipid Cleavage:** Activated Phospholipase C hydrolyzes a specific membrane phospholipid called Phosphatidylinositol 4,5-bisphosphate (PIP2).
5. **Generation of Second Messengers:** The cleavage of PIP2 yields two potent second messengers:
   * **Inositol 1,4,5-trisphosphate (IP3):** A water-soluble molecule that diffuses into the [[cytosol]].
   * **Diacylglycerol (DAG):** A lipid-soluble molecule that remains anchored in the cell membrane.

> [!warning] Diagram Alert
> Flowchart demonstrating the step-by-step activation of Phospholipase C by Gq protein, the cleavage of PIP2 into IP3 and DAG, leading to calcium release and Protein Kinase C activation

### The Divergent Intracellular Pathways

#### 1. The IP3 and Calcium Pathway
* **Target:** IP3 diffuses through the [[cytoplasm]] and binds to highly specific **IP3-gated calcium channels** located on the membrane of the [[endoplasmic reticulum]] (or [[Release of Calcium Ions by Sarcoplasmic Reticulum|sarcoplasmic reticulum]] in muscle cells).
* **Calcium Release:** Binding causes these channels to open, rapidly releasing stored calcium ions ($Ca^{2+}$) into the cytosol.
* **Cellular Effect:** The surge in intracellular [[calcium]] acts as a third messenger. It binds to calcium-binding proteins such as [[Calmodulin]]. The calcium-calmodulin complex then activates various protein kinases (e.g., myosin light-chain kinase), triggering physiological responses like [[smooth muscle contraction]], exocytosis of secretory granules, and altered [[cellular metabolism]].

#### 2. The DAG and Protein Kinase C Pathway
* **Target:** DAG remains in the lipid bilayer and, along with the newly released intracellular calcium, activates Protein kinase C (PKC).
* **Cellular Effect:** Activated Protein kinase C phosphorylates specific serine and threonine residues on various intracellular target proteins and [[Enzyme|enzymes]]. This phosphorylation cascade alters the functional state of these proteins, leading to specific cellular responses such as cell proliferation, gene expression, and modification of ion channels.

### Hormones and Receptors Utilizing the IP3-DAG Pathway

| Hormone / Neurotransmitter | Receptor Type | Major Physiological Action |
| :--- | :--- | :--- |
| **[[Norepinephrine]] / [[Epinephrine]]** | Alpha-1 adrenergic receptor ($\alpha_1$) | Vasoconstriction, smooth muscle contraction, mydriasis |
| **[[Acetylcholine]]** | [[Muscarinic receptors]] ($M_1$, $M_3$, $M_5$) | Bronchoconstriction, increased glandular secretion, GI motility |
| **[[Angiotensin\|Angiotensin II]]** | AT1 receptor | Vasoconstriction, stimulation of aldosterone secretion |
| **[[Antidiuretic hormone]] (ADH)** | V1 receptor | Vascular smooth muscle contraction |
| **[[Oxytocin]]** | Oxytocin receptor | Uterine contraction during parturition, [[milk ejection reflex]] |
| **[[Gastrin]]** | CCK-B receptor | Stimulation of gastric acid secretion via parietal cells |
| **[[Cholecystokinin#Cholecystokinin\|Cholecystokinin]] (CCK)** | CCK-A receptor | Gallbladder contraction, pancreatic enzyme secretion |
| **[[Gonadotropin-releasing hormone]] (GnRH)** | GnRH receptor | Release of FSH and LH from the anterior pituitary |
| **[[Thyrotropin-releasing hormone]] (TRH)** | TRH receptor | Release of TSH and Prolactin from the anterior pituitary |

### Easy-to-Remember Mnemonic

To remember the major receptors that are **Gq-coupled** and utilize the **IP3-DAG / Calcium pathway**, use the mnemonic **"HAV 1 M&M"**:
* **H** = Histamine H1 receptor
* **A** = Alpha-1 adrenergic receptor
* **V** = Vasopressin V1 receptor
* **1** = (Reminds you that the above three end in "1")
* **M** = Muscarinic M1 receptor
* **&**
* **M** = Muscarinic M3 receptor

*(For the major endocrine hormones acting via this pathway, remember **"GOAT Cabbage"**: **G**nRH, **O**xytocin, **A**DH (V1), **T**RH, **C**CK, **A**ngiotensin II).*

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
