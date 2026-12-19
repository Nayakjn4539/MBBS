---
status: pending
tags: []
subject: Pathology
topic: Endocrine System
up: 893
---

# Primary Hyperaldosteronism

### Definition and Overview
Primary hyperaldosteronism is a clinical syndrome characterized by the autonomous overproduction of [[aldosterone]] from the [[adrenal cortex]]. This excessive hormonal secretion operates independently of the normal physiological regulators, leading to a state of marked sodium retention and potassium excretion. Consequently, patients typically present with the classic tandem of [[Systemic hypertension|hypertension]] and hypokalaemia.

> [!warning] Diagram Alert
> Flowchart illustrating the pathophysiology of Primary Hyperaldosteronism showing autonomous aldosterone production, subsequent sodium retention and potassium loss, resulting in hypertension, hypokalaemia, and the negative feedback suppression of plasma renin

### Aetiology and Classification
The autonomous hypersecretion of aldosterone can arise from several distinct pathological entities within the adrenal gland:

1.  **Adrenocortical Neoplasm (Adenoma and Carcinoma):**
    *   **Conn syndrome (Aldosterone-producing adenoma):** Accounts for approximately 80% of neoplastic cases. 
    *   **Adrenocortical carcinoma:** A rare malignant cause, accounting for the remaining 20% of neoplastic cases.
2.  **Primary idiopathic adrenocortical hyperplasia:** Characterized by bilateral nodular enlargement of the [[Adrenal Glands - Anatomy and Physiology|adrenal glands]].
3.  **Glucocorticoid-remediable hyperaldosteronism:** A rare, familial condition caused by a genetic mutation. It results from a chimeric gene formed by the fusion of the CYP11B1 (11 beta-hydroxylase) and CYP11B2 (aldosterone synthase) genes.

### Pathophysiology
The core pathophysiological mechanism is driven by the unopposed mineralocorticoid activity:
*   Excessive aldosterone binds to receptors in the distal tubules and collecting ducts of the kidneys.
*   This triggers the reabsorption of sodium (and water), leading to volume expansion and hypertension.
*   Simultaneously, there is an obligatory renal excretion of potassium, leading to hypokalaemia.
*   Because the [[blood pressure]] and volume are high, the renin-angiotensin system is physiologically shut down, resulting in classically decreased plasma renin activity. 

### Clinical Features
*   **Hypertension:** Often moderate to severe, secondary to sodium and water retention.
*   **Hypokalaemia:** Leads to neuromuscular symptoms such as muscle weakness, fatigue, and cramps.
*   **Demographics:** Aldosterone-producing adenomas typically affect patients in their third to fourth decades of life, with females being more commonly involved than males.

### Gross and Microscopic Morphology
The morphological features depend on the underlying aetiology:

*   **Aldosterone-producing adenomas (Conn syndrome):**
    *   *Gross:* Typically present as solitary, small masses (less than 2 cm in diameter). They are well-circumscribed with a characteristic yellow cut surface (due to lipid-rich content).
    *   *Microscopic:* Composed of lipid-laden cortical cells that resemble the cells of the [[zona fasciculata]] or [[zona glomerulosa]].
*   **Primary idiopathic adrenocortical hyperplasia:**
    *   *Gross:* Shows bilateral nodular enlargement.

### Laboratory Diagnosis
Accurate laboratory testing is critical for identifying the condition and differentiating it from secondary causes:
*   **Serum Electrolytes:** Characterized by hypokalaemia.
*   **Hormone Levels:** Elevated serum aldosterone accompanied by decreased plasma renin activity (this high Aldosterone-to-Renin Ratio is a hallmark screening finding).
*   **Confirmatory Testing:** The sodium loading test is classically utilized for the definitive diagnosis of primary aldosteronism. Failure to suppress aldosterone levels after a sodium load confirms autonomous secretion.

### Primary vs. Secondary Hyperaldosteronism

| Feature | Primary Hyperaldosteronism | [[Secondary Hyperaldosteronism]] |
| :--- | :--- | :--- |
| **Pathogenesis** | Autonomous overproduction of aldosterone | Aldosterone release secondary to activation of renin-angiotensin system |
| **Plasma renin activity** | Decreased / Suppressed | Increased |
| **Common Causes** | Conn syndrome, adrenocortical hyperplasia |[[Renal Artery Stenosis]]], [[congestive cardiac failure]], cirrhosis, pregnancy |

> **Mnemonic:** 
> To remember the features of **CONN** syndrome:
> **C**hronic **O**verproduction of aldosterone
> **N**a+ (Sodium) retention
> **N**egative (Low) plasma renin & **N**egative (Low) potassium (hypokalaemia)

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
