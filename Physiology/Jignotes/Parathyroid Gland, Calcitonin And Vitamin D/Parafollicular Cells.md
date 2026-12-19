---
status: pending
tags: []
subject: Physiology
topic: Parathyroid Gland, Calcitonin And Vitamin D
up: 961
---

# Parafollicular Cells

### Parafollicular Cells (C Cells)

**Anatomy and Location**
* Despite being intimately involved in calcium metabolism alongside the [[parathyroid gland]], **parafollicular cells** are anatomically located within the **[[thyroid gland]]**.
* They are scattered in the interstitial connective tissue spaces near or between the thyroid follicles.
* They are also commonly referred to as **C cells** (clear cells) or **medullary cells** of the thyroid gland.

> [!warning] Diagram Alert
> Microscopic histology of the thyroid gland showing thyroid follicles containing colloid, lined by cuboidal epithelium, with scattered parafollicular (C) cells located in the interstitium between the follicles

**Embryological Origin**
* Parafollicular cells develop from the **ultimobranchial bodies**.
* The ultimobranchial bodies are a pair of glandular structures that originate from the **5th branchial pouch** during embryonic development.

**Secretory Product: [[Calcitonin]]**
* **Primary Function:** C cells synthesize and secrete the hormone **calcitonin**.
* **Structure:** Calcitonin is a polypeptide hormone consisting of 32 [[amino acids]] with a molecular weight of 3,500.
* **Alternative Splicing:** The calcitonin gene transcribes mRNA that produces calcitonin in the thyroid gland. However, in the [[Examination of the Newborn#Nervous System|nervous system]], this same gene is processed differently to form **calcitonin gene-related peptides** (CGRP).

**Regulation of Secretion**
* Secretion of calcitonin is positively regulated by an increase in serum calcium concentration.
* The detection of high extracellular calcium is directly mediated by the **calcium-sensing receptor** (**CaSR**) located on the plasma membrane of the C cells.

**Physiological Actions of Calcitonin**
| Target Organ | Physiological Action |
| :--- | :--- |
| **Bone** | Directly and rapidly inhibits **[[osteoclasts]]**, thereby decreasing [[bone resorption]] and lowering circulating serum [[calcium]] and [[phosphate]] levels. |
| **Kidneys** | Increases the excretion of calcium into the urine. |

*Mnemonic:* **C**alcitonin keeps **C**alcium in the bones (it "tones down" blood calcium).

**Clinical & Applied Physiology**
* **Redundancy in Calcium Homeostasis:** The exact long-term physiological role of calcitonin in adult humans is debated. Complete absence (such as following a thyroidectomy) or excessive secretion does not significantly perturb long-term serum calcium levels, provided the [[parathyroid glands]] and [[parathyroid hormone]] (**PTH**) regulatory mechanisms remain intact.
* **Medullary Thyroid Cancer:** Because C cells are the medullary cells of the thyroid, elevated calcitonin serves as a highly useful histochemical tumor marker for diagnosing and monitoring **medullary thyroid carcinoma**.
* **Therapeutic Uses:** More potent forms of the hormone, such as **salmon calcitonin**, are utilized as antiresorptive agents in the clinical management of **[[osteoporosis]]** and **[[Paget's Disease of Bone|Paget's disease]]** (a condition characterized by excessive osteoclastic bone resorption).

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
