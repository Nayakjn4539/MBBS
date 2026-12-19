---
status: pending
tags: []
subject: Biochemistry
topic: Function Tests
up: 606
---
# Parathyroid Function Tests

The assessment of [[parathyroid gland]] function relies heavily on evaluating the levels of [[Parathyroid Hormone]] (PTH) alongside the minerals it regulates: calcium and phosphate. A complete parathyroid functional workup involves both static serum/urine estimations and dynamic loading tests. 

#### 1. Blood Investigations (Serum Assays)
*   **Serum Calcium**: PTH acts to increase blood calcium levels by enhancing [[bone resorption]], increasing renal reabsorption, and stimulating intestinal absorption via [[Vitamins (Fat Soluble - A, D, E, K)|calcitriol]].
*   **Serum Phosphate**: PTH strongly decreases serum phosphate by promoting its excretion through the kidneys. An inverse relationship exists between serum calcium and serum phosphate.
*   **[[Alkaline Phosphatase]] (ALP)**: Serum ALP is often elevated in parathyroid disorders (e.g., [[hyperparathyroidism]]) because it serves as a marker for increased osteoblastic activity and bone turnover.
*   **Serum PTH Level**: Direct measurement of the intact hormone in the blood is the most definitive test, typically performed utilizing [[radioimmunoassay]] (RIA). 

#### 2. Urine Investigations
*   **Urinary Calcium**: While PTH increases calcium reabsorption in the kidneys, the massive release of calcium from bone in hyperparathyroidism often exceeds the [[renal threshold]] (10 mg/dL), leading to hypercalciuria. 
*   **Urinary Phosphate**: Analyzed to confirm the phosphate-dumping effect of PTH.

#### 3. Dynamic and Specialized Tests
To test the intactness of the feedback loops and the renal response to PTH, specific dynamic tests are utilized:

*   **Calcium Load Test**:
    *   *Procedure:* An intravenous infusion of calcium is administered to the patient.
    *   *Normal Response:* The sudden spike in blood calcium exerts negative feedback on the parathyroid glands, suppressing PTH secretion.
    *   *Result:* Because PTH is suppressed, renal phosphate excretion halts. Consequently, calcium is excreted in the urine, but no phosphates are seen.
*   **[[Phosphate handling by renal tubules#Tubular Reabsorption of Phosphate|Tubular Reabsorption of Phosphate]] (TRP) Test**:
    *   *Concept:* Under normal physiological conditions, approximately 90% of the phosphates filtered into the glomerular filtrate are reabsorbed by the renal tubules back into the bloodstream.
    *   *Mechanism:* PTH actively inhibits this tubular reabsorption process to promote phosphate excretion.
    *   *Interpretation:* In hyperparathyroidism, TRP is drastically reduced below normal levels due to the excess PTH action. 

> [!warning] Diagram Alert
> flowchart showing calcium homeostasis detailing the feedback loop between serum calcium levels parathyroid hormone release bone resorption renal reabsorption and intestinal absorption

#### Clinical Correlation & Interpretation Patterns

Understanding the combined laboratory patterns is crucial for differentiating between types of parathyroid disorders:

| Condition | Serum Calcium | Serum Phosphate | Serum PTH | Clinical Notes |
| :--- | :--- | :--- | :--- | :--- |
| **[[Hyperparathyroidism#Primary Hyperparathyroidism\|Primary Hyperparathyroidism]]** | High | Low | High | Usually caused by a solitary parathyroid adenoma. Characterized by elevated calcium, low phosphate, and high PTH. |
| **[[Hypoparathyroidism]]** | Low | High | Low | Occurs after accidental surgical removal or due to autoimmune destruction. Causes tetany and carpopedal spasm. |
| **[[Pseudohypoparathyroidism]]** | Low | High | Normal or High | An X-linked dominant condition characterized by a lack of end-organ response (target tissue resistance) to normal or high levels of PTH. |

**Memory Aid for Hyperparathyroidism (Symptoms of Hypercalcemia)**
To remember the systemic effects of elevated PTH and calcium, use the classic rhyming mnemonic:
*   **"Stones"**: Renal calculi (kidney stones) and nephrolithiasis
*   **"Bones"**: Bone pain and severe [[osteoporosis]]
*   **"Abdominal Groans"**: [[Peptic ulcer disease]], nausea, vomiting, anorexia
*   **"Psychiatric Moans/Overtones"**: Lethargy, depression, stupor, confusion, psychosis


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
