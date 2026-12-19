---
status: pending
tags: []
subject: Pathology
topic: Endocrine System
up: 880
---

# Pseudohypoparathyroidism

### Definition and Pathophysiology

Pseudohypoparathyroidism is an endocrine disorder caused by end-organ resistance to [[parathyroid hormone]]. Unlike classic [[hypoparathyroidism]] where the gland fails to produce the hormone, the [[parathyroid glands]] in pseudohypoparathyroidism function appropriately and produce elevated amounts of the hormone. However, the target tissues fail to respond to the parathyroid hormone. This end-organ resistance mimics the clinical and biochemical state of hormone deficiency while the body reflexively ramps up hormone production to compensate.

> [!warning] Diagram Alert
> flowchart showing the mechanism of end-organ resistance to parathyroid hormone leading to hypocalcemia and a compensatory over-secretion of parathyroid hormone

### Clinical Features

Because the end organs do not respond to parathyroid hormone, patients present with signs and symptoms related to low serum calcium. These manifestations include:
*   **Neurologic symptoms:** Numbness and tingling, which is particularly notable in the circumoral region.
*   **Muscular symptoms:** Muscle spasms or tetany. 
*   **Trousseau sign:** Spasms that can be elicited by filling and inflating a blood pressure cuff.
*   **Chvostek sign:** Spasms elicited by tapping on the [[facial nerve]].

**Autosomal Dominant Form** 
There is a specific autosomal dominant form of this disease that is associated with distinct skeletal and physical abnormalities. Patients with this inherited form characteristically present with:
*   [[Short stature]].
*   Short 4th and 5th digits (often visibly apparent in the hands and feet).

### Laboratory Findings

The diagnosis is strongly supported by a specific biochemical profile that easily differentiates it from standard hypoparathyroidism.
*   **Serum Calcium:** Decreased ([[hypocalcemia]]).
*   **Serum PTH levels:** Increased (elevated), acting as a physiological response to the low calcium state.

### Comparing Hypoparathyroidism and Pseudohypoparathyroidism

| Feature | Hypoparathyroidism | Pseudohypoparathyroidism |
| :--- | :--- | :--- |
| **Pathology** | Decreased production of parathyroid hormone | Target organ resistance to parathyroid hormone |
| **Serum Calcium** | Low | Low |
| **Serum PTH Levels** | Low | High |
| **Physical Phenotype** | Typically normal | Short stature, short 4th and 5th digits (in the autosomal dominant form) |

### Mnemonic

To easily remember the classic presentation and pathophysiology of the autosomal dominant form of pseudohypoparathyroidism, think of the word **SHORT**:
*   **S**hort stature.
*   **H**ypocalcemia.
*   **O**utput of PTH is High.
*   **R**esistance to parathyroid hormone at the target organs.
*   **T**hick/short 4th and 5th digits.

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
