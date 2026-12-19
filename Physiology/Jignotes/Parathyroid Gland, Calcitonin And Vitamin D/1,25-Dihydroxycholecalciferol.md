---
status: pending
tags: []
subject: Physiology
topic: Parathyroid Gland, Calcitonin And Vitamin D
up: 964
---

# 1,25-Dihydroxycholecalciferol

### 1,25-Dihydroxycholecalciferol (Calcitriol)

1,25-Dihydroxycholecalciferol, also known as [[Vitamins (Fat Soluble - A, D, E, K)|calcitriol]], is the physiologically active form of [[Vitamin D]]. It plays an indispensable role in maintaining the homeostasis of plasma calcium and plasma phosphate, functioning in close coordination with [[parathyroid hormone]] (PTH) and [[calcitonin]].

#### Synthesis and Metabolism
The formation of the active hormone requires a multi-organ sequential pathway:
1. **Skin & Diet:** [[Cholecalciferol]] (Vitamin D3) is synthesized in the skin under the influence of UV light or ingested through the diet.
2. **Liver:** Cholecalciferol is converted into 25-hydroxycholecalciferol (calcifediol) via the constitutively expressed enzyme 25-hydroxylase. 
3. **Kidneys:** 25-hydroxycholecalciferol is transported to the proximal tubules of the kidneys, where the enzyme 1-alpha-hydroxylase converts it into the final, active product, 1,25-dihydroxycholecalciferol. 

> [!warning] Diagram Alert
> Flowchart showing Vitamin D synthesis from UV light/diet to the liver and then to the kidneys for final activation

#### Mechanism of Action
Like steroid hormones, 1,25-dihydroxycholecalciferol exerts its effects primarily by altering gene transcription.
* **Receptor Binding:** It binds to the intracellular Vitamin D receptor (VDR), a nuclear transcription factor.
* **Gene Expression:** The ligand-bound Vitamin D receptor complex stimulates the expression of target genes involved in calcium transport.
* **Key Proteins Induced:** In the intestinal epithelium and kidneys, it induces the synthesis of calbindin-D proteins (such as calbindin-D9K and calbindin-D28K), which are crucial calcium-binding proteins. It also increases the expression of Ca2+-ATPase and TRPV6 channels to facilitate robust intracellular calcium transport.

#### Physiological Actions
The primary goal of 1,25-dihydroxycholecalciferol is to raise both plasma calcium and plasma phosphate levels to ensure an adequate supply for bone mineralization and cellular functions.

| Target Organ | Physiological Effects |
| :--- | :--- |
| **Intestine** | Markedly increases calcium absorption and phosphate absorption from the dietary intake. |
| **Bone** | Facilitates parathyroid hormone-mediated [[bone resorption]] (mobilizing calcium into the blood). Paradoxically, providing adequate calcium and phosphate is also essential for new [[bone formation]] and bone mineralization. |
| **Kidneys** | Enhances calcium reabsorption and phosphate reabsorption in the renal tubules, reducing their loss in urine. |
| **Parathyroid Gland** | Directly inhibits PTH gene expression (negative feedback) and upregulates calcium-sensing receptor (CASR) expression on chief cells to increase their sensitivity to calcium. |

*Mnemonic to remember the core functions of Vitamin D (Calcitriol):* **"The 3 D's of Vitamin D"**
* **D**igestive tract: Increases absorption of Ca2+ and Pi.
* **D**eposit and Demineralize: Aids in both bone mineralization (deposit) and PTH-mediated bone resorption (demineralize).
* **D**ecreases PTH: Directly inhibits parathyroid hormone synthesis.

#### Regulation of Secretion
The synthesis of 1,25-dihydroxycholecalciferol by the kidney is tightly regulated by a precise feedback control system:
* **Stimulators (Increase 1-alpha-hydroxylase activity):**
  * **[[Hypocalcemia]]:** Low plasma calcium stimulates parathyroid hormone (PTH) secretion, which is the primary driver increasing 1-alpha-hydroxylase expression.
  * **[[Hypophosphatemia]]:** Low plasma phosphate directly stimulates renal production of the active hormone.
* **Inhibitors (Decrease 1-alpha-hydroxylase activity):**
  * **Negative Feedback:** Elevated levels of 1,25-dihydroxycholecalciferol inhibit its own production by repressing 1-alpha-hydroxylase and stimulating the formation of the relatively inactive metabolite, 24,25-dihydroxycholecalciferol.
  * **[[Hypercalcemia]] & [[Hyperphosphatemia]]:** High ion levels suppress PTH, eliminating the drive for active Vitamin D synthesis.
  * **FGF-23:** Decreases the expression of 1-alpha-hydroxylase.

#### Applied Physiology & Clinical Significance

* **[[Chronic Kidney Disease]] (CKD):** Diseased kidneys lose the capacity to synthesize 1-alpha-hydroxylase, leading to a profound deficiency of 1,25-dihydroxycholecalciferol. This causes severely impaired intestinal calcium absorption, triggering hypocalcemia and a subsequent rise in PTH ([[secondary hyperparathyroidism]]). This cascade ultimately results in [[renal osteodystrophy]] (severe bone resorption and fibrous tissue replacement). 
* **[[Rickets]] and [[Osteomalacia]]:** A deficiency in Vitamin D leads to insufficient calcium and phosphate absorption, compromising bone matrix calcification. This causes rickets in children (deformed, soft bones) and osteomalacia in adults.
* **Hypervitaminosis D:** Excessive intake of Vitamin D is highly toxic. It leads to severe hypercalcemia, weight loss, acute kidney injury, and metastatic calcification of soft tissues.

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
