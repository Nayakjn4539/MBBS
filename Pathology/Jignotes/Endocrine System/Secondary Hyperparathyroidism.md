---
status: pending
tags: []
subject: Pathology
topic: Endocrine System
up: 878
---
# Secondary Hyperparathyroidism
Secondary hyperparathyroidism is a condition characterized by the excess production of [[parathyroid hormone]] (PTH) due to a disease process that is extrinsic to the [[parathyroid gland]]. It arises as a direct compensatory response to a prolonged state of [[hypocalcemia]]. 

## Etiology
The underlying causes trigger a chronic decrease in serum calcium levels, which in turn drives the parathyroid glands to overwork. Major causes include:
1. **[[Chronic renal failure]]**: By far the most common cause.
2. **[[Vitamin D#Vitamin D Deficiency|Vitamin D deficiency]]**.
3. **[[Bile Salts|Steatorrhea]]**: Leads to the malabsorption of fat and fat-soluble vitamins, including [[vitamin D]].
4. **Inadequate dietary intake of [[calcium]]**.

**Mnemonic** to remember the causes of Secondary Hyperparathyroidism:
**"Chronic Renal Vampires Steal Calcium"**
*   **C**hronic renal failure
*   **R**educed calcium intake
*   **V**itamin D deficiency
*   **S**teatorrhea

## Pathogenesis
The sequence of events is most comprehensively described in the context of chronic renal failure, which initiates a vicious cycle of mineral imbalance:
*   **Phosphate Retention:** Renal insufficiency leads to decreased [[phosphate]] excretion by the kidneys, resulting in [[hyperphosphatemia]].
*   **Calcium Binding:** The elevated serum phosphate avidly binds to free calcium, directly lowering the serum ionized calcium levels.
*   **Decreased Vitamin D Activation:** The progressive loss of renal parenchymal substance results in decreased availability of the enzyme alpha-1-hydroxylase. This leads to a decreased active form of vitamin D, which subsequently impairs the intestinal absorption of calcium.
*   **Parathyroid Stimulation:** The resulting chronic hypocalcemia continuously stimulates all four [[parathyroid glands]]. This causes them to undergo diffuse enlargement and secrete excess parathyroid hormone.
*   **Bone Resorption:** The elevated levels of PTH overstimulate [[osteoclasts]], leading to massive [[bone resorption]] in an attempt to release calcium into the blood. This significant bone turnover contributes heavily to [[renal osteodystrophy]].

> [!warning] Diagram Alert
> flowchart showing the pathogenesis of secondary hyperparathyroidism in chronic renal failure starting from phosphate retention and decreased vitamin d activation down to increased pth release and bone resorption

## Clinical Features & Morphology
*   **Parathyroid Glands**: In secondary disease, the chronic stimulation typically results in the diffuse hyperplasia of all four parathyroid glands. 
*   **Skeletal Manifestations:** Patients frequently develop severe bone pain, susceptibility to fractures, and skeletal deformities due to the exaggerated osteoclastic resorption of bone.
*   **Osteitis fibrosa cystica**: Severe, unchecked bone resorption can lead to this advanced condition, which is characterized by the replacement of bone architecture by fibrous tissue and cystic spaces.
*   **Renal osteodystrophy**: A clinical constellation of bone lesions seen specifically in chronic renal failure, heavily driven by the secondary hyperparathyroidism process.

## Laboratory Findings
Laboratory diagnosis heavily relies on a specific panel of serum electrolyte and hormone levels that distinguish it from primary hyperparathyroidism.

| Parameter | Finding in Secondary Hyperparathyroidism |
| :--- | :--- |
| **Parathyroid hormone (PTH)** | Increased (due to compensatory hypersecretion) |
| **Serum Calcium** | Decreased or low-normal (the primary trigger) |
| **Serum Phosphate** | Increased (specifically when caused by chronic renal failure) |
| **[[Alkaline phosphatase]]** | Increased (reflects increased bone turnover and osteoblastic compensation) |

*(Note: While calcium is classically low in secondary hyperparathyroidism, if the parathyroid glands become autonomously overactive after longstanding secondary disease and begin secreting PTH independently of calcium levels, the serum calcium may eventually rise—a progressive state known as tertiary hyperparathyroidism).*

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
