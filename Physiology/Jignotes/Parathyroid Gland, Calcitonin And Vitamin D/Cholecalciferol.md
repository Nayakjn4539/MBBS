---
status: pending
tags: []
subject: Physiology
topic: Parathyroid Gland, Calcitonin And Vitamin D
up: 963
---


# Cholecalciferol (Vitamin D3)

### Sources and Synthesis
Cholecalciferol is a prohormone that must undergo specific metabolic steps to become biologically active. It is acquired through two primary routes:
1. **Endogenous Synthesis:** Formed in the skin from the precursor 7-dehydrocholesterol under the influence of [[Radiation Carcinogenesis|ultraviolet light]] (sunlight). 
2. **Exogenous Intake:** Absorbed from the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] via dietary sources or supplements.

> [!warning] Diagram Alert
> flowchart showing the synthesis and metabolic activation of vitamin d from skin to kidney

### Metabolic Activation
To become biologically active, cholecalciferol requires two sequential hydroxylation reactions occurring in different organs:

| Step | Organ | Enzyme | Product Generated | Clinical Significance |
| :--- | :--- | :--- | :--- | :--- |
| **First Hydroxylation** | Liver | 25-hydroxylase | 25-hydroxycholecalciferol (Calcifediol) | Major circulating form; has a long half-life. Used to clinically assess Vitamin D status. |
| **Second Hydroxylation** | [[Kidney]] (proximal tubule) | 1-alpha-hydroxylase (CYP27B1) | [[1,25-dihydroxycholecalciferol]] (Calcitriol) | The highly active, potent hormonal form of Vitamin D. |
| **Alternative Hydroxylation** | Kidney | 24-hydroxylase | 24,25-dihydroxycholecalciferol | A relatively inactive metabolite formed when plasma calcium levels are high to prevent toxicity. |

> **Mnemonic for Vitamin D Activation:**
> **"SKiL"** gives you strong bones!
> **S**kin (produces D3) $\rightarrow$ **L**iver (adds 25-OH) $\rightarrow$ **Ki**dney (adds 1-alpha-OH).

### Regulation of 1-alpha-hydroxylase
The conversion of the precursor to the active form in the kidney is tightly regulated by the body's calcium and phosphate needs. 

*   **Stimulators (Upregulate Activity):**
    *   [[Parathyroid hormone]] (PTH): Major stimulator released in response to low calcium.
    *   [[Hypocalcemia]] (Low plasma calcium).
    *   [[Hypophosphatemia]] (Low plasma phosphate).
*   **Inhibitors (Downregulate Activity):**
    *   [[Hypercalcemia]] (High plasma calcium).
    *   FGF23 (Fibroblast growth factor 23).
    *   1,25-dihydroxycholecalciferol: Exerts strict **negative feedback** on its own production and directly inhibits PTH gene expression.

### Transport and Mechanism of Action
*   **Transport:** Being highly lipid-soluble, metabolites circulate in the blood bound tightly to Vitamin D-binding protein (DBP).
*   **Cellular Action:** The active hormone binds to the intracellular Vitamin D receptor (VDR), which acts as a nuclear transcription factor. 
*   **Target Gene Activation:** The hormone-receptor complex binds to Vitamin D response elements on DNA to stimulate the expression of vital calcium-handling proteins, such as:
    *   Calbindin-D (intracellular calcium-binding proteins like Calbindin-D9K and Calbindin-D28K).
    *   TRPV6 (apical calcium channels).
    *   Ca2+-ATPase (basolateral calcium pumps).

### Physiological Actions
The primary goal of active Vitamin D3 is to increase the concentrations of calcium and phosphate in the [[extracellular fluid]] to ensure a supersaturated environment for bone formation.

*   **Effects on Intestine (Primary Action):** 
    *   Markedly increases calcium absorption and phosphate absorption across the intestinal epithelium.
*   **Effects on Bone:** 
    *   Provides the necessary calcium and phosphate required for proper bone mineralization.
    *   Paradoxically, in high concentrations or acting synergistically with Parathyroid hormone, it stimulates [[osteoclasts]] to promote [[bone resorption]], mobilizing calcium back into the blood to defend plasma levels.
*   **Effects on Kidney:** 
    *   Enhances renal tubular reabsorption of both calcium and phosphate, preventing their loss in urine.

### Clinical Dysfunctions

#### 1. [[Vitamins (Fat Soluble - A, D, E, K)|Vitamin D Deficiency]]
Results in impaired bone mineralization due to inadequate absorption of calcium and phosphate. It triggers secondary [[hyperparathyroidism]].
*   **[[Rickets]]:** Occurs in children before the fusion of epiphyseal plates, leading to bone deformities, bowed legs, and growth retardation.
*   **[[Osteomalacia]]:** Occurs in adults after epiphyseal closure, leading to poorly mineralized, soft, and painful bones prone to fractures.

#### 2. Toxicity (Hypervitaminosis D)
Because it is a fat-soluble vitamin, excessive intake accumulates and leads to toxicity.
*   **Features:** Severe hypercalcemia, weight loss, anorexia, and widespread metastatic calcification (calcium deposition in soft tissues, blood vessels, and viscera).
*   **Renal Complications:** Leads to nephrolithiasis (kidney stones) and [[acute kidney injury]].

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
