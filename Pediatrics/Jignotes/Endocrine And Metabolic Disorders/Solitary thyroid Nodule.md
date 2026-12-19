---
status: pending
tags: []
subject: Pediatrics
topic: Endocrine And Metabolic Disorders
up: 390
---

### Solitary Thyroid Nodule

The identification of a solitary thyroid nodule in the pediatric population is a significant clinical finding that should immediately alert the clinician to the possibility of an underlying thyroid malignancy. While these nodules can arise from various etiologies, distinguishing between benign and malignant lesions remains the primary focus of clinical and diagnostic evaluation.

#### Etiology and Classification
A solitary thyroid nodule can be broadly classified based on its functional status into two major categories:

1.  **Hypofunctioning nodule (Cold Nodule):** These lesions do not produce excess [[Thyroid Hormones|thyroid hormone]] and generally carry a higher risk of being malignant. Common causes include:
    *   Follicular adenoma.
    *   Thyroid cyst.
    *   Thyroid abscess.
    *   Thyroid cancer.
2.  **Hyperfunctioning nodule (Toxic Nodule):** These lesions autonomously produce excessive amounts of thyroid hormone and can lead to clinical [[Pediatrics/Jignotes/Endocrine And Metabolic Disorders/hyperthyroidism|Hyperthyroidism]] or [[thyrotoxicosis]]. 

#### Clinical Features and Risk Stratification
A thorough physical examination provides critical clues to differentiate benign from malignant nodules. 

*   **Pointers Towards Benign Lesions:**
    *   A nodule that feels well-circumscribed upon palpation.
    *   Features consistent with a cystic nodule.
*   **Pointers Towards Malignancy (Red Flags):**
    *   A firm or hard consistency on palpation.
    *   Limited mobility or fixation to surrounding cervical structures.
    *   Presence of associated cervical lymph node enlargement (lymphadenopathy).

*Mnemonic to remember Malignancy Red Flags in a Thyroid Nodule:* **F-L-L**
*   **F**irm nodule.
*   **L**imited mobility.
*   **L**ymph node enlargement.

#### Diagnostic Evaluation
The fundamental goal of investigating a solitary thyroid nodule in a child is the prompt exclusion of a neoplastic process. 

> [!warning] Diagram Alert
> flowchart detailing the stepwise evaluation of a pediatric solitary thyroid nodule starting from clinical examination to ultrasound imaging and final cytological confirmation

*   **Cytological Examination (Gold Standard):** The cornerstone of diagnosis for this condition is ultrasound-guided fine needle aspiration cytology. Every child presenting with a solitary thyroid nodule should undergo this specific procedure to definitively confirm or exclude an underlying malignancy.

**Table: Functional Classification of Solitary Thyroid Nodules**

| Functional Status | Common Etiologies | Malignancy Risk Profile |
| :--- | :--- | :--- |
| **Hypofunctioning nodule (Cold)** | Follicular adenoma, Thyroid cyst, Thyroid abscess, Thyroid cancer | Higher Risk |
| **Hyperfunctioning nodule (Toxic)** | Toxic thyroid nodule | Low Risk |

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
