---
status: pending
tags: []
subject: Pharmacology
topic: Thyroid Hormones And Thyroid Inhibitors
up: 243
---

# Iodine and Iodides

#### **Overview**
Iodide is the oldest remedy for disorders of the [[thyroid gland]]. While physiological amounts of dietary [[iodine]] are essential for the normal synthesis of [[thyroid hormones]] ([[thyroxine]] or T4, and [[triiodothyronine]] or T3), high pharmacological concentrations of iodine and iodides paradoxically act as powerful [[antithyroid drugs]].

#### **Mechanism of Action**
High concentrations of plasma iodide exert a direct and rapid inhibitory effect on the thyroid gland through the following mechanisms:
*   **Inhibition of Hormone Release:** The most important and rapid clinical effect of high iodide concentration is the inhibition of thyroid hormone release into the circulation. This action is efficacious in severe [[thyrotoxicosis]].
*   **Wolff-Chaikoff Effect:** High iodide levels limit their own active transport into the follicular cells and acutely (but transiently) inhibit the organification of iodine (the synthesis of iodotyrosines and iodothyronines).
*   **Decreased Glandular Vascularity:** Iodine and iodides make the hyperplastic thyroid gland shrink, become firm, and noticeably less vascular.

> [!warning] Diagram Alert
> Flowchart depicting the synthesis, storage, and release of thyroid hormones, highlighting the specific steps inhibited by high concentrations of iodide (iodine organification and hormone release)

#### **Pharmacological Preparations**
Commonly used preparations include:
*   **Lugol's iodine (Lugol's solution):** A liquid preparation that contains 5% elemental iodine and 10% potassium iodide (KI).
*   **Potassium iodide (KI) saturated solution (KISS):** A highly concentrated oral solution.

#### **Therapeutic Uses**

| Indication | Rationale / Clinical Context |
| :--- | :--- |
| **Pre-operative Preparation** | Lugol's iodine is extensively used before the surgical removal of the thyroid gland (e.g., subtotal thyroidectomy) in patients with [[Graves Disease\|Graves' disease]]. It decreases the size, friability, and vascularity of the gland, thereby minimizing the risk of severe intraoperative bleeding. |
| **Thyrotoxic Crisis (Thyroid Storm)** | Due to its extremely rapid action in halting thyroid hormone release, iodine is highly efficacious in the emergency management of severe thyrotoxicosis and thyroid storm. |
| **Prophylaxis of Endemic Goiter** | In regions with insufficient dietary iodine, iodized salt (which contains iodate) provides a convenient supplement to prevent simple or nontoxic goiter and congenital iodine deficiency syndrome ([[cretinism]]). |

#### **Adverse Effects & Limitations**
*   **Iodism:** Chronic overdose of iodine leads to a toxicity syndrome known as iodism. Symptoms can include a metallic taste, increased salivation, coryza, sneezing, lacrimation, swelling of eyelids, and skin rashes.
*   **Interference with other Therapies:** Iodide-loaded patients—such as those who have recently received iodide-containing contrast media, cough mixtures, or iodine-rich drugs like amiodarone—become less responsive to standard antithyroid drugs (e.g., thioamides like methimazole or propylthiouracil).

#### **Mnemonic: Actions and Uses of Iodine**
To easily remember the key points about Iodine/Iodides, use the mnemonic **SHRINK**:
*   **S**tops hormone release (most rapid action)
*   **H**yperthyroidism emergency (Thyroid storm)
*   **R**educes size and vascularity of the gland
*   **I**odism (chronic toxicity syndrome)
*   **N**ormalizes thyroid before surgery (Pre-operative preparation)
*   **K**I (Potassium Iodide) is a common preparation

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
