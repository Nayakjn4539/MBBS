---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Osteoporosis
up: 348
---

# Vitamin D Therapy

### Physiology and Activation of [[Vitamin D]]
Vitamin D is a fat-soluble vitamin and a prohormone that plays a pivotal role in [[calcium homeostasis]] and bone mineralization. It must undergo sequential hydroxylation steps in the body to become biologically active.

1. **Skin Synthesis:** [[Radiation Carcinogenesis|Ultraviolet light]] converts 7-dehydrocholesterol in the skin into [[cholecalciferol]] (Vitamin D3). Alternatively, [[Vitamins (Fat Soluble - A, D, E, K)\|ergocalciferol]] (Vitamin D2) is obtained through dietary plant sources.
2. **Hepatic Hydroxylation:** In the liver, microsomal enzymes hydroxylate Vitamin D at the 25-position to form calcifediol (25-hydroxyvitamin D), the major circulating storage form. 
3. **Renal Hydroxylation:** In the kidney mitochondria, the enzyme 1-alpha-hydroxylase (stimulated by [[parathyroid hormone]] and hypophosphatemia) converts calcifediol into [[Vitamins (Fat Soluble - A, D, E, K)|calcitriol]] (1,25-dihydroxyvitamin D), the most active physiological form.

> [!warning] Diagram Alert
> Flowchart of Vitamin D synthesis from skin exposure to UV light to hepatic and renal hydroxylation forming active Calcitriol

### Mechanism of Action
Calcitriol acts analogously to steroid hormones. 
* It binds to the intracellular vitamin D receptor (VDR).
* The activated receptor-ligand complex translocates to the nucleus and interacts with specific DNA sequences to regulate gene transcription.
* **Primary Result:** Increased synthesis of specific proteins, most notably the calcium binding protein (Calbindin) in the [[intestinal mucosa]].

### Pharmacological Actions
* **Intestine:** Markedly increases the dietary absorption of [[calcium]] and [[phosphate]] by promoting their transport across the duodenal mucosal cells.
* **Bone:** Paradoxically, calcitriol promotes the recruitment and differentiation of osteoclast precursors, enhancing the resorption of calcium and phosphate from bone. However, its *net clinical effect* is to facilitate bone mineralization indirectly by maintaining elevated plasma levels of calcium and phosphate. 
* **Kidney:** Enhances the [[tubular reabsorption]] of both calcium and phosphate, though this action is less pronounced than that of parathyroid hormone.

### Vitamin D Preparations and Analogues
Various pharmacological preparations are utilized depending on the patient's hepatic and renal function.

| Drug Name | Description & Clinical Utility |
| :--- | :--- |
| **Cholecalciferol** | Natural Vitamin D3. Requires intact liver and kidney function for activation. Widely used for standard osteoporosis prophylaxis. |
| **Ergocalciferol** | Plant-derived Vitamin D2. Similar indications as cholecalciferol, including [[Vitamin D#Nutritional Rickets\|nutritional rickets]] and [[osteomalacia]]. |
| **Calcitriol** | The fully active form (1,25-dihydroxyvitamin D3). Bypasses the need for hepatic and renal activation. Drug of choice for patients with severe [[chronic kidney disease]] or [[hypoparathyroidism]]. |
| **Alfacalcidol** | A prodrug (1-alpha-hydroxyvitamin D3) that requires only hepatic hydroxylation. Highly useful in patients with [[Acute renal failure\|renal failure]] (renal bone disease) because it bypasses the defective renal hydroxylation step. |
| **Doxercalciferol** | A pro-drug (1-alpha-hydroxyvitamin D2) that requires hepatic activation. Used for secondary [[hyperparathyroidism]] in chronic kidney disease. |

### Therapeutic Uses in [[Osteoporosis]]
In the context of osteoporosis, Vitamin D is rarely used as a sole agent. 
* **Adjunctive Therapy:** It is routinely combined with [[calcium supplements]] to provide the necessary substrate for bone mineralization.
* **Combination with Antiresorptives:** Vitamin D optimization is mandatory prior to and during the administration of [[bisphosphonates]] (e.g., alendronate) or [[denosumab]] to prevent severe drug-induced [[hypocalcemia]] and maximize fracture-risk reduction.
* **Prevention:** Standard daily supplementation prevents senile osteoporosis and osteomalacia in high-risk populations (e.g., the elderly, post-menopausal women).

### Adverse Effects and Toxicity (Hypervitaminosis D)
Excessive intake of Vitamin D or calcitriol leads to toxicity, primarily manifesting as clinical [[hypercalcemia]]. 
* **Early symptoms:** Weakness, fatigue, nausea, vomiting, weight loss, and polyuria.
* **Severe complications:** Renal calculi (kidney stones), [[nephrocalcinosis]], and metastatic calcifications in soft tissues and blood vessels.
* **Management of Toxicity:** Immediate cessation of the drug, dietary calcium restriction, and administration of intravenous fluids. 

> **Mnemonic for Vitamin D Activation Locations:**
> **L**iver adds **25**, **K**idney adds **1** 
> *(The **L**iver hydroxylates position 25, forming 25-OH-D3; The **K**idney hydroxylates position 1, forming the ultimate 1,25-(OH)2-D3).*

> **Mnemonic for Hypercalcemia Symptoms (Vitamin D Toxicity):**
> **"Stones, Bones, Abdominal Groans, Thrones, and Psychiatric Overtones"**
> * **Stones:** Renal calculi 
> * **Bones:** Bone pain 
> * **Groans:** Nausea, vomiting, constipation 
> * **Thrones:** Polyuria (frequent bathroom trips)
> * **Overtones:** Lethargy, fatigue, depression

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
