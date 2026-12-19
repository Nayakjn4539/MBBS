---
status: pending
tags: []
subject: Pathology
topic: Environmental And Nutritional Diseases
up: 333
---

# Vitamin D

#### Physiology and Metabolism
Vitamin D is a fat-soluble vitamin primarily required for the maintenance of adequate plasma levels of [[calcium]] and [[phosphorus]]. This is essential for metabolic functions, bone mineralization, and neuromuscular transmission.

**Forms and Sources**
*   **Dietary Sources:** Ingested in the diet (e.g., deep-sea fish, plants, grains) and absorbed in the small intestine, requiring intact pancreatic function and bile salts for absorption. Transported via [[chylomicrons]] and the lymphatic system.
*   **Endogenous Synthesis:** Produced in the skin from 7-dehydrocholesterol via the action of ultraviolet B (UVB) radiation from sunlight, forming Vitamin D3 ([[cholecalciferol]]).

> [!warning] Diagram Alert
> Flowchart depicting the synthesis, metabolism, and actions of Vitamin D, starting from skin synthesis and dietary absorption to hepatic and renal conversions, ending with effects on bone, intestine, and kidneys

**Metabolic Pathway**
1.  **In the Blood:** Vitamin D binds to Vitamin D-binding protein (DBP), an $\alpha$1-globulin, for transport.
2.  **In the Liver:** It is converted into 25-hydroxyvitamin D (25(OH)D) by the enzyme **25-hydroxylase**.
3.  **In the Kidney:** It undergoes a final hydroxylation step catalyzed by **$\alpha$-1-hydroxylase** to form 1,25-dihydroxyvitamin D (1,25(OH)2D), which is the most biologically active form of the vitamin.

**Regulation of Synthesis**
*   **Stimulation:** [[Parathyroid hormone]] (PTH) and [[hypophosphatemia]] upregulate $\alpha$-1-hydroxylase expression, increasing the production of active 1,25-dihydroxyvitamin D.
*   **Inhibition:** Increased levels of 1,25-dihydroxyvitamin D downregulate its own synthesis through a negative feedback loop that inhibits $\alpha$-1-hydroxylase activity.

#### Functions of Vitamin D
The active form of the vitamin binds to a high-affinity nuclear vitamin D receptor (VDR), which regulates gene transcription in target tissues. 
*   **Intestine:** Stimulates the intestinal absorption of calcium and phosphorus.
*   **Kidney:** Stimulates calcium reabsorption in the distal tubules (via TRPV5 channels).
*   **Bone:** Interacts with parathyroid hormone (PTH) to regulate blood calcium. Both hormones enhance the expression of RANKL on osteoblasts. RANKL binds to RANK on preosteoclasts, inducing their differentiation into mature [[osteoclasts]]. These cells dissolve bone and release calcium and phosphorus into the circulation, maintaining them at supersaturated levels in the plasma.
*   **Non-Skeletal Effects:** Demonstrates immunomodulatory and antiproliferative effects. Macrophages and keratinocytes can produce 1,25-dihydroxyvitamin D locally, which is believed to play a role in innate immune responses.

#### [[Vitamins (Fat Soluble - A, D, E, K)|Vitamin D Deficiency]]

**Aetiology**
*   **Impaired Cutaneous Production:** Limited exposure to sunlight (UVB radiation).
*   **Dietary Absence:** Diets deficient in calcium and Vitamin D.
*   **Malabsorption:** Conditions affecting the absorption of fat-soluble vitamins (e.g., biliary obstruction, pancreatic insufficiency, celiac disease).
*   **Renal Disease:** Chronic renal failure leads to decreased availability of $\alpha$-1-hydroxylase, reducing the active form of the vitamin.

> **Mnemonic:** Causes of Vitamin D Deficiency can be remembered as **SAD**
> **S**unlight lack
> **A**bsorption poor (Malabsorption)
> **D**ietary absence

**Clinicopathological Manifestations**

| Disease | Target Population | Pathological Features | Clinical Findings |
| :--- | :--- | :--- | :--- |
| **[[Rickets]]** | Growing children (before epiphyseal closure) | Impaired mineralization of bone matrix; retardation of growth; expansion of the hypertrophic chondrocyte layer in the growth plate. | **Skeletal deformations:** Craniotabes, frontal bossing, rachitic rosary (overgrowth of cartilage at costochondral junctions), pigeon breast deformity, Harrison's groove, bowed legs, knock-knees. |
| **[[Osteomalacia]]** | Adults (after epiphyseal closure) | Deranged formation of osteoid matrix and defective bone remodeling. | Weakening of pelvic and leg bones, bone pain, lumbar lordosis, and an increased risk of pathological fractures. |
| **[[Hypocalcemic Tetany]]** | Children and Adults | Drop in ionized calcium in the extracellular fluid compartment. | Continuous excitation of muscle (tetany); muscle spasms. |

#### Toxicity (Hypervitaminosis D)
Excessive intake of Vitamin D leads to hypercalcemia, which can result in metastatic calcification—the abnormal deposition of calcium salts in otherwise normal tissues (e.g., kidneys, lungs, gastric mucosa, and blood vessels).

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
