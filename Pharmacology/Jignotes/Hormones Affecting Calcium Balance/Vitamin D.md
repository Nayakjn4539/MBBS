---
status: pending
tags: []
subject: Pharmacology
topic: Hormones Affecting Calcium Balance
up: 336
---

# Vitamin D

### Overview of Vitamin D
Vitamin D is a fat-soluble vitamin and a prohormone essential for maintaining [[calcium]] and [[phosphate homeostasis]] in the body. The active form of Vitamin D acts on nuclear receptors to regulate gene expression, primarily affecting the intestine, bone, and kidneys.

### Synthesis and Activation Pathway
> [!warning] Diagram Alert
> Flowchart showing the synthesis of active Vitamin D (Calcitriol) from precursors in the skin and diet, including hydroxylation steps in the liver and kidney

The production of active Vitamin D involves a multi-step process occurring in different organs:
1.  **Skin/Diet**: 
    *   **[[Cholecalciferol]] (Vitamin D3)** is synthesized in the skin from *7-dehydrocholesterol* under the influence of **UV light**.
    *   **Ergocalciferol (Vitamin D2)** is obtained from dietary plant sources.
2.  **Liver**: Both Vitamin D2 and D3 are hydroxylated by liver microsomes to form **Calcifediol** (25-OH-D3 or 25-OH-D2).
3.  **Kidney**: Calcifediol undergoes a second hydroxylation by *1-alpha-hydroxylase* in the kidney mitochondria to form the highly active **[[1,25-Dihydroxycholecalciferol|Calcitriol]]** (1,25-(OH)2D3 or 1,25-(OH)2D2). This step is strongly stimulated by **[[Parathyroid hormone]] (PTH)** and low phosphate levels, and is inhibited by hypercalcaemia and calcitriol itself.

### Physiological Actions
The primary goal of active Vitamin D (**Calcitriol**) is to elevate and maintain adequate plasma calcium and phosphate levels. It exerts its effects by binding to the cytoplasmic/nuclear **Vitamin D receptor (VDR)**, which translocates to the nucleus to increase the synthesis of specific mRNAs.

*   **Intestine**: Promotes the active absorption of dietary calcium and phosphate. It acts quickly to increase the synthesis of calcium channels and a specific carrier protein called **Calbindin** (calcium-binding protein) in the duodenal mucosal cells, facilitating calcium flux.
*   **Bone**: 
    *   Enhances the resorption of calcium and phosphate by promoting the recruitment and differentiation of **osteoclast precursors** in the bone remodeling units.
    *   Similar to PTH, it induces **RANKL** expression in osteoblasts, which subsequently activates osteoclasts.
    *   It indirectly aids in bone mineralization by maintaining normal plasma levels of calcium and phosphate and by inducing the synthesis of proteins like osteocalcin.
*   **Kidney**: Enhances the tubular reabsorption of calcium and phosphate, although this action is less pronounced than the reabsorptive effect of PTH.

### Vitamin D Deficiency
Inadequate levels of Vitamin D lead to reduced intestinal absorption of calcium and phosphate. This triggers a compensatory rise in PTH secretion, which mobilizes calcium from bones to maintain plasma calcium levels.
*   **In Children**: Leads to **[[Rickets]]**, characterized by soft, deformed bones due to inadequate mineralization.
*   **In Adults**: Leads to **[[Osteomalacia]]**, presenting with bone pain, undermineralized bone matrix, and an increased susceptibility to fractures.

### Therapeutic Uses
*   **Prophylaxis and Cure of Nutritional Rickets**: Routine supplementation is often required for breastfed infants, premature infants, or those lacking adequate sunlight exposure.
*   **Treatment of Metabolic Rickets and Osteomalacia**: Used especially in the setting of chronic kidney disease.
*   **[[Hypoparathyroidism]]**: Used to maintain plasma calcium levels when endogenous PTH is deficient.
*   **Prevention and Treatment of [[Osteoporosis]]**: Often combined with calcium supplements and antiresorptive agents (like bisphosphonates) to maintain bone mineral density.
*   **Chronic kidney disease-mineral bone disease (CKD-MBD)**: Formerly known as renal osteodystrophy. Treated with Vitamin D analogues that do not require renal activation, correcting the delay in bone mineralization caused by decreased renal synthesis of calcitriol.

### Preparations and Analogues

| Drug | Key Features | Clinical Uses |
| :--- | :--- | :--- |
| **Cholecalciferol** (Vitamin D3) & **Ergocalciferol** (Vitamin D2) | Require intact liver and kidney function for full activation. Overdose may cause hypercalcaemia. | Vitamin D deficiency, nutritional rickets, familial hypophosphatemia, osteoporosis prophylaxis. |
| **Calcitriol** (1,25-(OH)2D3) | The most active form of Vitamin D. Rapid onset of action. Does not require liver or kidney activation. Requires careful monitoring due to the high risk of hypercalcaemia. | Renal bone disease, hypoparathyroidism, Vitamin D dependent/resistant rickets. |
| **Alfacalcidol** (1-alpha-OHD3) | A prodrug rapidly hydroxylated in the liver to calcitriol. Does not require renal activation. Can be used safely in severe liver disease. | Renal bone disease, hypoparathyroidism, osteoporosis. |
| **Dihydrotachysterol** | Synthetic analogue of Vitamin D2. Mobilizes calcium directly from bone after hepatic 25-hydroxylation. Does not require PTH-dependent renal activation. | Hypoparathyroidism, renal bone disease. |
| **Doxercalciferol** | 1-hydroxylated ergocalciferol (1-OH-D2). Requires hepatic activation. | Secondary hyperparathyroidism in patients with chronic kidney disease. |

> **Mnemonic to remember the core actions of Calcitriol (Active Vitamin D):**
> **"D INC"**
> **D** - **D**ecreases renal excretion (Increases tubular reabsorption) of Ca & PO4
> **I** - **I**ncreases **I**ntestinal absorption of Ca & PO4
> **N** - **N**uclear receptor binding (**Vitamin D receptor**)
> **C** - **C**lassic bone resorption (activates osteoclasts via **RANKL**)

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
