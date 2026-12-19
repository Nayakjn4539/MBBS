---
status: pending
tags: []
subject: Physiology
topic: Hormone Physiology
up: 807
---
# Prohormones

### General Concept and Mechanism

A prohormone is an inactive precursor protein that is subsequently cleaved into one or more fully active [[peptide hormones]]. The synthesis of protein hormones and polypeptide hormones generally follows a highly conserved intracellular pathway, starting from an even larger precursor molecule known as a preprohormone. 

> [!warning] Diagram Alert
> Schematic of the intracellular pathway of protein hormone synthesis showing transcription, translation, and sequential cleavage from preprohormone to prohormone to active hormone

**Steps of Synthesis and Processing:**
1. **Translation:** The gene is transcribed into mRNA, which is translated by [[ribosomes]] into a preprohormone.
2. **Signal Peptide Cleavage:** The preprohormone contains an N-terminal signal peptide (leader sequence) that directs the molecule into the rough endoplasmic reticulum (RER). Here, the signal peptide is cleaved to form the prohormone.
3. **Packaging:** The prohormone is transported to the [[Golgi apparatus]], where it is packaged into secretory vesicles (or secretory granules).
4. **Proteolytic Cleavage:** Within the maturing secretory vesicles, specific enzymes called [[Prohormones#Prohormone Convertases|prohormone convertases]] (or proprotein convertases) cleave the prohormone into the bioactive Functional Organization Of The Human Body And Control Of Internal Environment and inactive copeptides. 
5. **Exocytosis:** Upon cellular stimulation, the active hormone and its associated copeptides are co-secreted in equimolar amounts into the circulation.

---

### Prohormone Convertases
Prohormone convertases (e.g., PC1 and PC2) are the enzymes responsible for the proteolytic cleavage of prohormones. They are expressed in a tissue-specific and cell-specific manner, which allows different tissues to produce different active hormones from the exact same prohormone precursor.

* **Clinical Application:** Rare human mutations in the PC1 gene cause extreme childhood obesity, defects in glucose homeostasis, severe [[Erectile Dysfunction|hypogonadism]], and low glucocorticoid levels due to the systemic failure to properly process various prohormones.

---

### Examples of Prohormone Processing

| Preprohormone | Prohormone | Active Hormone(s) | Co-secreted Peptides |
| :--- | :--- | :--- | :--- |
| Preproinsulin | [[Proinsulin]] | [[Insulin]] | [[C-peptide]] |
| Prepro-opiomelanocortin | POMC | [[Adrenocorticotropic Hormone\|ACTH]], MSH, beta-Endorphin | Lipotropin (LPH), CLIP |
| Preproglucagon | Proglucagon | [[Glucagon]], GLP-1, GLP-2 | Glicentin, Major proglucagon fragment |
| Prepropressophysin | Provasopressin | [[Antidiuretic Hormone\|ADH]] (Arginine Vasopressin) | Neurophysin II, Copeptin |
| Prepro-oxyphysin | Pro-oxytocin | [[Oxytocin]] | Neurophysin I |
| PreproPTH (115 aa) | ProPTH (90 aa) | [[Parathyroid hormone]] (84 aa) | Cleaved N-terminal fragments |

#### 1. Insulin
* **Pathway:** Preproinsulin $\rightarrow$ Proinsulin $\rightarrow$ Insulin + C-peptide.
* **Enzymes:** Both PC1 and PC2 are expressed in pancreatic [[beta cells]]. 
* **Mechanism:** They sequentially cleave the center portion of the single-chain proinsulin molecule. The excised portion is the C-peptide (connecting peptide). 
* **Clinical Significance:** Because insulin and C-peptide are co-secreted in equimolar amounts, measuring plasma C-peptide levels accurately reflects endogenous beta cell function, even in patients receiving exogenous insulin injections.

#### 2. Pro-opiomelanocortin (POMC)
POMC is a classic example of **divergent processing**â€”where one prohormone yields vastly different products depending on the specific prohormone convertases present in the cell.
* In **Anterior Pituitary [[Corticotropes]]:** Only PC1 is expressed. POMC is cleaved primarily to release bioactive ACTH and inactive beta-lipotropin ($\beta$-LPH). 
* In **Intermediate Lobe / [[Keratinocytes]] / specific neurons:** Both PC1 and PC2 are expressed. ACTH is further cleaved into alpha-MSH and CLIP (corticotropin-like intermediate-lobe peptide). The $\beta$-LPH is cleaved into gamma-LPH and beta-endorphin. 

> **Mnemonic:** To remember the products of **POMC**:
> **P**ro-opiomelanocortin produces **A**CTH, **M**SH, **E**ndorphins, and **L**ipotropin (**PAMELa**)

#### 3. Glucagon (Proglucagon)
Proglucagon is also subject to tissue-specific divergent processing:
* **Pancreatic [[Alpha cells]]:** Process proglucagon primarily into active Glucagon and the inactive Major proglucagon fragment (MPGF).
* **Intestinal L cells:** Process proglucagon into GLP-1 (glucagon-like peptide 1), GLP-2, Oxyntomodulin, and Glicentin.

#### 4. Posterior Pituitary Hormones (Neurohormones)
ADH and Oxytocin are synthesized in the [[magnocellular neurons]] of the Adrenal Gland and transported down the infundibular stalk to the posterior pituitary.
* **ADH Pathway:** Prepropressophysin is synthesized in the ribosomes. Its signal peptide is cleaved in the ER to yield provasopressin. Inside secretory granules, it is transported down the axon. During transit, it is cleaved into active ADH, Neurophysin II, and a glycopeptide (Copeptin).
* **Oxytocin Pathway:** Preprooxyphysin lacks the glycopeptide. It is cleaved during axonal transport into Oxytocin and Neurophysin I.
* All products are stored in bulbous axonal expansions called [[Herring bodies]] before co-secretion into the blood.

#### 5. Polyproteins (Reiterated Sequences)
Some prohormones are classified as **polyproteins**, meaning they contain multiple exact copies of the same bioactive peptide sequence. 
* **Example:** The precursor for [[Thyrotropin-releasing hormone]] (Prepro-TRH) contains six repeated copies of the TRH sequence, amplifying the hormonal output of a single translation event.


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
