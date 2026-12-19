---
status: pending
tags: []
subject: Physiology
topic: Parathyroid Gland, Calcitonin And Vitamin D
up: 962
---
# Calcitonin

**Calcitonin** is a polypeptide hormone that plays a role in calcium metabolism and phosphate metabolism, generally acting to lower circulating levels of serum calcium and [[phosphate]]. 

#### Source and Structure
*   **Origin:** Secreted by the **[[parafollicular cells]]** (also known as **C cells**) of the [[thyroid gland]]. 
*   **Embryology:** These cells develop from the **ultimobranchial bodies**, which are derived from the 5th branchial pouch.
*   **Biochemical Structure:** It is a 32-amino-acid polypeptide with a molecular weight of approximately 3,500.
*   **Genetic Splicing:** The calcitonin gene transcribes mRNA that forms calcitonin in the thyroid gland. Interestingly, in the [[Examination of the Newborn#Nervous System|nervous system]], alternative splicing of this exact same gene produces **calcitonin gene-related peptide (CGRP)**.

> [!warning] Diagram Alert
> flowchart showing the feedback loop of high serum calcium stimulating C-cells to release calcitonin, leading to decreased osteoclast activity and increased renal calcium excretion

#### Regulation of Secretion
*   **Primary Stimulus:** An increase in serum calcium concentration (**[[hypercalcemia]]**) is the primary trigger for calcitonin secretion.
*   **Sensing Mechanism:** C cells detect elevated calcium via a membrane-bound **calcium-sensing receptor (CaSR)**, which positively regulates the secretion of the hormone.
*   **Inhibition:** Low serum calcium levels suppress its release.

#### Mechanism of Action
Calcitonin acts primarily on bones and kidneys via specific G-protein-coupled receptors (the **calcitonin receptor**). 

| Target Organ | Physiological Action | Mechanism |
| :--- | :--- | :--- |
| **Bone** | Decreases [[bone resorption]] | Binds directly to receptors on **[[osteoclasts]]**, rapidly inhibiting their resorptive activity and ruffled border formation. |
| **Kidneys** | Increases urinary calcium excretion | Decreases tubular reabsorption of [[calcium]] and phosphate, leading to increased loss in the urine. |

*Mnemonic:* **Calci-TON-in** "TONES down" the blood calcium level! (It puts calcium *in* the bones).

#### Physiological Significance in Humans
*   Despite its rapid in vitro and pharmacologic effects, the exact long-term physiologic role of calcitonin in adult humans is considered minor compared to **[[parathyroid hormone]] (PTH)** and **1,25-dihydroxyvitamin D**.
*   **Thyroidectomy Effect:** Patients who have undergone complete removal of the thyroid gland (lacking endogenous calcitonin) do not experience significant long-term abnormalities in [[calcium homeostasis]], provided their [[parathyroid glands]] remain intact.
*   **Calcitonin Escape:** The calcium-lowering effects of calcitonin are often transient. With continuous exposure, target receptors undergo downregulation, a phenomenon referred to as "calcitonin escape," which limits its long-term efficacy in regulating normal serum calcium.

#### Clinical and Applied Aspects

*   **Tumor Marker:** Because it is specifically secreted by C cells, highly elevated serum levels of calcitonin serve as a critical diagnostic and histochemical marker for **medullary thyroid carcinoma**.
*   **Therapeutic Uses:** 
    *   **Salmon calcitonin**, which is significantly more potent and has a longer half-life than human calcitonin, is utilized pharmacologically.
    *   **[[Paget's disease of bone]]:** Used as an antiresorptive agent to slow the excessive osteoclastic bone turnover.
    *   **[[Osteoporosis]]:** Occasionally utilized to maintain bone density and reduce the rate of new vertebral fractures.
    *   **Acute Hypercalcemia:** Administered to rapidly (but transiently) lower dangerously high serum calcium levels.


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
