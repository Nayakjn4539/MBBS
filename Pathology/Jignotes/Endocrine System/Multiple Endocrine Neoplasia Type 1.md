---
status: pending
tags: []
subject: Pathology
topic: Endocrine System
up: 902
---


# Multiple Endocrine Neoplasia Type 1 (MEN 1)

Multiple Endocrine Neoplasia Type 1 (also known as Wermer's syndrome) is an inherited genetic disorder characterized by the development of multiple adenomas and hyperplasias in various endocrine organs. 

### Genetics and Pathogenesis

*   **Inheritance Pattern:** Inherited as an autosomal dominant trait. An affected person has a 50% chance of transmitting the predisposing gene to their child.
*   **Gene Mutation:** Caused by mutations in the MEN1 gene, which codes for the protein menin. 
*   **Mechanism:** Pathogenesis strictly follows the **Knudson’s two-hit model** for tumour suppressor gene carcinogenesis:
    *   *First Hit:* A heterozygous germline mutation of the MEN1 gene is inherited from one parent (in familial cases) or develops during the early embryonic stage (in sporadic cases) and is present in all cells at birth.
    *   *Second Hit:* A somatic mutation (usually a large deletion) occurs later in predisposed endocrine cells, leading to overt tumor development.

> [!warning] Diagram Alert
> Flowchart illustrating Knudson's two-hit hypothesis for the MEN1 gene mutation leading to tumor formation

### Classic Triad: The "3 Ps"

The hallmark of MEN 1 syndrome involves tumors in three specific [[Blood|endocrine glands]].

> **Mnemonic:** Remember the **3 Ps** for MEN 1: **P**arathyroid, **P**ancreas, and **P**ituitary.

#### 1. [[Parathyroid Gland]]
*   **Frequency:** Involved in approximately 90% of cases, making it the most common clinical manifestation of the disease.
*   **Lesions:** Typically presents as parathyroid hyperplasia or parathyroid adenomas.
*   **Clinical Effect:** Usually results in symptomatic or asymptomatic [[hyperparathyroidism]].

#### 2. Pancreatic Islet Cells
*   **Frequency:** Involved in roughly 80% of cases.
*   **Lesions:** Presents as islet cell hyperplasia or islet cell adenomas. Note that while these constitute < 5% of all pancreatic neoplasms in the general population, they are highly characteristic of this syndrome.
*   **Clinical Effect:** Frequently associated with functional endocrine tumours, most notably causing [[Zollinger-Ellison syndrome]] (due to an underlying gastrinoma).

#### 3. [[Pituitary Gland]]
*   **Frequency:** Involved in about 65% of cases.
*   **Lesions:** Presents as pituitary hyperplasia or [[Pituitary Gland#Pituitary Adenomas|pituitary adenomas]].
*   **Clinical Effect:** Can manifest functionally with hormone overproduction (e.g., causing [[Acromegaly]]) or can cause [[Hypopituitarism]] (likely due to mass effect from an enlarging tumor compressing the normal gland).

### Other Associated Neoplasms

While the "3 Ps" are the defining features, patients with MEN 1 are also at an increased risk for several other neoplasms:
*   **[[Adrenal Cortex]]:** Uncommonly involved; can develop into an adrenal adenoma or [[Pathology/Jignotes/Endocrine System/Pheochromocytoma]].
*   **[[Thyroid Gland]]:** Less commonly involved; can present as a thyroid adenoma or thyroid hyperplasia.
*   **Other Tumours:** The syndrome may also feature visceral lipomas, cutaneous lipomas, [[meningiomas]], facial angiofibromas, and various carcinoids (specifically thymic carcinoids, gastric carcinoids, and bronchial carcinoids).

### Summary of the "3 Ps" in MEN 1

| Endocrine Gland | Common Lesions | Key Clinical Manifestations |
| :--- | :--- | :--- |
| **Parathyroid** | Parathyroid hyperplasia, Parathyroid adenoma | Hyperparathyroidism |
| **[[Pancreas]]** | Islet cell adenoma, Islet cell hyperplasia | Zollinger-Ellison syndrome |
| **Pituitary** | [[Pituitary adenoma]], Pituitary hyperplasia | Acromegaly, Hypopituitarism |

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
