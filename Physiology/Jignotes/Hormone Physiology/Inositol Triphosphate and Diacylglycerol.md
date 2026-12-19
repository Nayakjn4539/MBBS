---
status: pending
tags: []
subject: Physiology
topic: Hormone Physiology
up: 825
---

# Inositol Triphosphate and Diacylglycerol

### Membrane Phospholipid-Phospholipase System: Inositol Triphosphate (IP3) and Diacylglycerol (DAG)

The IP3-DAG pathway is a major intracellular second messenger system utilized by various water-soluble hormones (like peptides and catecholamines) to exert their physiological effects on target cells. 

> [!warning] Diagram Alert
> Flowchart illustrating the mechanism of hormone action through the membrane phospholipid-phospholipase system showing a hormone binding to a GPCR, activating Gq, PLC cleaving PIP2 into IP3 and DAG, leading to Calcium release and PKC activation

#### Mechanism of Action
The generation of Inositol triphosphate (IP3) and Diacylglycerol (DAG) occurs through a cascade of sequential steps at the [[cell membrane]] and within the [[cytosol]]:

1. **Hormone Binding:** The first messenger (hormone) binds to a specific [[G Proteins|G-protein coupled receptor]] (GPCR) on the target cell membrane.
2. **G-Protein Activation:** This binding forms a hormone-receptor complex that induces a conformational change, activating a specific stimulatory G-protein known as the Gq protein.
3. **Enzyme Activation:** The activated Gq protein slides along the inner leaflet of the cell membrane and activates the membrane-bound effector enzyme Phospholipase C (PLC).
4. **Phospholipid Cleavage:** Phospholipase C acts on a minor membrane phospholipid called Phosphatidylinositol 4,5-bisphosphate (PIP2), cleaving it into two distinct [[second messengers]]:
   * **Inositol triphosphate (IP3)**
   * **Diacylglycerol (DAG)**

#### Roles of the Second Messengers

**1. Role of Inositol Triphosphate (IP3)**
* **Characteristics:** IP3 is water-soluble and quickly diffuses away from the cell membrane deep into the [[cytoplasm]].
* **Action:** It binds to specific IP3 receptors (which act as ligand-gated [[Methods of Transport Across cell Membrane|calcium channels]]) located on the membrane of the [[endoplasmic reticulum]] (or [[Release of Calcium Ions by Sarcoplasmic Reticulum\|sarcoplasmic reticulum]] in muscle cells).
* **Effect:** Binding opens these channels, causing a massive mobilization and efflux of calcium ions (Ca2+) from intracellular stores into the cytosol.
* **Downstream Signaling:** The liberated [[calcium]] acts as a powerful tertiary messenger. It binds to the calcium-binding protein [[Calmodulin]] to form a calcium-calmodulin complex. This complex goes on to activate various calmodulin-dependent kinases, leading to the phosphorylation of target proteins and eliciting the cell's physiological response (e.g., [[smooth muscle contraction]], cellular secretion).

**2. Role of Diacylglycerol (DAG)**
* **Characteristics:** DAG is highly lipid-soluble and remains tethered within the inner leaflet of the cell membrane.
* **Action:** Working synergistically with the newly released intracellular calcium ions, DAG activates the membrane-associated enzyme Protein kinase C (PKC).
* **Effect:** Once activated, Protein kinase C phosphorylates a variety of intracellular proteins (primarily on serine and threonine residues). This phosphorylation cascade alters the activity of metabolic enzymes, alters gene expression, and regulates cell growth and proliferation.

#### Hormones Utilizing the IP3-DAG Pathway

Many clinically significant hormones rely on the activation of Phospholipase C to induce their effects. 

| Category | Hormones/Neurotransmitters | Target Receptor |
| :--- | :--- | :--- |
| **Hypothalamic Hormones** | [[Thyrotropin-releasing hormone]] (TRH)<br>[[Gonadotropin-releasing hormone]] (GnRH) | TRH receptor<br>GnRH receptor |
| **Pituitary Hormones** | [[Oxytocin]]<br>[[Antidiuretic hormone]] (ADH) | Oxytocin receptor<br>V1 receptor |
| **Gastrointestinal Hormones** | [[Gastrin]]<br>[[Cholecystokinin#Cholecystokinin\|Cholecystokinin]] (CCK) | CCK-B receptor<br>CCK-A receptor |
| **Catecholamines** | [[Epinephrine]] / [[Norepinephrine]] | Alpha-1 adrenergic receptor |
| **Others** | [[Angiotensin\|Angiotensin II]]<br>[[Histamine]] | AT1 receptor<br>H1 receptor |

#### ðŸ§  Mnemonic to Remember the Hormones!
To remember the major hormones that use the IP3-DAG (Gq) pathway, remember the phrase: **"HAVe 1 M&M, GOAT!"**
* **H** = Histamine (H1 receptor)
* **A** = Alpha-1 adrenergic receptor (Epinephrine/Norepinephrine)
* **V** = Vasopressin / ADH (V1 receptor)
* **1** = Reminder that it's the "1" sub-receptors (H1, Alpha-1, V1)
* **M&M** = [[Muscarinic receptors]] (M1, M3)
* **G** = GnRH & Gastrin
* **O** = Oxytocin
* **A** = Angiotensin II
* **T** = TRH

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
