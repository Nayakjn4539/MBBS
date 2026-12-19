---
status: pending
tags: []
subject: Physiology
topic: Parathyroid Gland, Calcitonin And Vitamin D
up: 956
---
# Parathyroid Gland

### Functional Anatomy and Histology
The [[parathyroid glands]] (historically known as Gley's glands) are vital endocrine organs typically found as four small, highly vascularized disks embedded in the superior and inferior poles of the posterior surface of the [[thyroid gland]]. Each gland measures approximately 3 × 6 × 2 mm and macroscopically resembles dark brown fat. 

Microscopically, the glands consist of two distinct parenchymal cell types:
*   **[[Chief cells]] (Principal cells):** The most abundant cell type. They contain a prominent [[Golgi apparatus]], [[endoplasmic reticulum]], and secretory granules. These cells are responsible for synthesizing and secreting [[parathyroid hormone]] (PTH).
*   **[[Oxyphil cells]]:** Larger and less numerous than chief cells, they contain unique oxyphil granules and abundant [[mitochondria]]. They are rarely seen before puberty but increase in number with age. Their exact physiological function remains largely unknown, though they may represent modified or depleted chief cells.

> [!warning] Diagram Alert
> Histologic section of the parathyroid gland illustrating the distinction between the abundant chief cells and the larger, mitochondria-rich oxyphil cells

### Synthesis and Processing of Parathyroid Hormone
Parathyroid hormone is a linear polypeptide consisting of 84 [[amino acids]] (molecular weight ~9500 Da) that protects the body against [[hypocalcemia]]. 
1.  **PreproPTH:** Synthesized on the ribosomes as a 115-amino acid precursor.
2.  **ProPTH:** A 90-amino acid intermediate formed after the 25-amino acid leader sequence is cleaved in the endoplasmic reticulum.
3.  **PTH:** Six additional amino acids are removed in the Golgi apparatus to form the mature 84-amino acid hormone, which is packaged into secretory granules in the chief cells. 

*Note:* The first 34 amino acids at the N-terminus are entirely sufficient to exhibit full biological activity.

### Mechanism of Action
PTH exerts its actions via specific PTH receptors that belong to the family of G-protein-coupled receptors:
*   **Type 1 Receptor (PTH1R):** Binds both PTH and [[parathyroid hormone-related peptide]] (PTHrP). It is the primary receptor mediating the regulation of plasma calcium concentration. It activates adenylyl cyclase (increasing intracellular [[Adenylyl Cyclase-cAMP System|cAMP]]) and phospholipase C (increasing intracellular [[calcium]] via IP3 and activating protein kinase C via DAG). 
*   **Type 2 Receptor (PTH2R):** Binds PTH but not PTHrP. Found primarily in the brain, pancreas, and placenta.

### Physiological Actions of PTH
*Mnemonic:* **PTH** = **P**hosphate **T**rashing **H**ormone (promotes phosphate excretion to allow free calcium levels to rise).
*   **Bone:** Promotes [[bone resorption]] by indirectly stimulating [[osteoclasts]], thereby releasing both calcium and [[phosphate]] from the readily exchangeable bone pool into the extracellular fluid.
*   **Kidney:** 
    *   Increases calcium reabsorption specifically in the [[distal convoluted tubule]] and [[collecting duct]].
    *   Decreases phosphate reabsorption in the proximal tubule, causing phosphaturia.
    *   Stimulates the expression of 1-alpha-hydroxylase (CYP27B1), an enzyme that converts 25-hydroxycholecalciferol into the highly active [[1,25-dihydroxycholecalciferol]] ([[Vitamins (Fat Soluble - A, D, E, K)|calcitriol]]).
*   **Intestine:** Indirectly increases the intestinal absorption of dietary calcium and phosphate through its stimulation of calcitriol production in the kidneys.

### Regulation of Secretion
The primary trigger for PTH secretion is a drop in circulating plasma calcium.
*   **Calcium-Sensing Receptor (CaSR):** Located on the plasma membrane of chief cells. When extracellular calcium drops, CaSR activity decreases, disinhibiting the chief cells and triggering rapid PTH exocytosis. The secretory response follows a very steep inverse sigmoidal curve, allowing immediate adjustments to minute calcium fluctuations.
*   **Vitamin D Feedback:** Calcitriol directly represses PTH gene transcription in a negative feedback loop and upregulates the expression of the CaSR to make the gland more sensitive to circulating calcium. 
*   **Degradation:** High calcium levels activate the CaSR, which promotes the intracellular breakdown of stored PTH into inactive carboxy-terminal fragments that are cleared by the kidneys.

> [!warning] Diagram Alert
> Feedback loop illustrating the regulation of PTH secretion via the Calcium-Sensing Receptor (CaSR) and 1,25-dihydroxyvitamin D

### Clinical Applications & Pathophysiology

#### Hypoparathyroidism
Most commonly caused by inadvertent damage or surgical removal of the parathyroid glands during a thyroidectomy. 
*   **Features:** Severe hypocalcemia and [[hyperphosphatemia]]. 
*   **Presentations:** Exerts a net excitatory effect on nerve and muscle cells leading to [[hypocalcemic tetany]]. Signs include Trousseau sign (carpopedal spasm upon BP cuff inflation) and Chvostek sign (facial muscle twitching upon tapping the facial nerve). Severe cases cause laryngospasm and fatal asphyxia.
*   **Treatment:** Injections of calcium salts, synthetic PTH, and active vitamin D supplements.

#### Primary Hyperparathyroidism
Typically caused by a benign parathyroid adenoma that excessively secretes PTH regardless of plasma calcium levels.
*   **Features:** High serum calcium, low serum phosphate.
*   **Presentations:** Accelerated bone resorption (sometimes leading to osteitis fibrosa cystica), hypercalciuria predisposing to kidney stones (nephrolithiasis), neurological symptoms (fatigue, mental confusion, depression, or coma at very high calcium levels).

#### Secondary Hyperparathyroidism
Caused by compensatory parathyroid hypertrophy due to chronic hypocalcemic states, such as [[chronic kidney disease]] (where the failing kidney cannot produce active calcitriol or excrete phosphate) or [[Rickets|rickets]] (Vitamin D deficiency). High PTH is a normal response to chronic low blood calcium in these cases.

#### CaSR Mutations
*   **Inactivating Mutations (Loss-of-function):** Decreased sensitivity to calcium feedback leads to familial benign hypocalciuric hypercalcemia (heterozygous) or neonatal severe primary hyperparathyroidism (homozygous).
*   **Gain-of-function Mutations:** Increased sensitivity to calcium leads to familial hypercalciuric hypocalcemia.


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
