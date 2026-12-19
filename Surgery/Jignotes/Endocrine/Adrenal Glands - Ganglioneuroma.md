---
status: pending
tags: []
subject: Surgery
topic: Endocrine
up: 160
---
# Adrenal Glands - Ganglioneuroma

# Ganglioneuroma of the Adrenal Gland

### Introduction and Definition
A ganglioneuroma is a rare, benign, slow-growing tumor arising from the neural crest tissue of the sympathetic nervous system. It represents the fully differentiated, benign end of the spectrum of neuroblastic tumors (which includes [[neuroblastoma]] and ganglioneuroblastoma).

*   **Nature:** Benign and encapsulated.
*   **Origin:** Arises from the sympathetic chain.
*   **Location:** While they can occur anywhere along the sympathetic chain, common sites include:
    *   **[[Adrenal medulla]]** (approx. 20-30%).
    *   Retroperitoneum (paravertebral ganglia).
    *   Posterior mediastinum.
    *   Neck (cervical region).

### Pathology
These tumors are composed of mature cellular elements, distinguishing them from the immature cells found in malignant counterparts.

*   **Gross Appearance:**
    *   Usually large, encapsulated, firm, and well-circumscribed masses.
    *   Cut surface appears white, grey, or tan and is homogeneous.
*   **Microscopic Features:**
    *   Contains mature ganglion cells.
    *   Contains nerve fibers (Schwann cells and neurites).
    *   Lacks immature neuroblasts (presence of neuroblasts suggests ganglioneuroblastoma or neuroblastoma).

> [!warning] Diagram Alert
> Histological slide comparison showing the differentiation between Neuroblastoma (small round blue cells), Ganglioneuroblastoma (mixed), and Ganglioneuroma (mature ganglion cells and Schwannian stroma)

### Clinical Features
Ganglioneuromas are often clinically silent and discovered incidentally (as an **[[Adrenal Glands - Incidentaloma#Adrenal Incidentaloma|adrenal incidentaloma]]**).

*   **Asymptomatic:** Most common presentation; found during imaging for other reasons.
*   **Mass Effect:** Because they can attain a large size, they may cause symptoms due to compression of adjacent structures:
    *   Abdominal pain or discomfort.
    *   A palpable abdominal mass.
*   **Secretory Activity (Rare):** Although usually non-functional, rare cases may secrete hormones leading to:
    *   **Diarrhea:** Due to secretion of [[vasoactive intestinal peptide]] (VIP).
    *   **Hypertension:** Rarely due to catecholamine secretion (sweating, palpitations).

### Investigations
The evaluation follows the protocol for an adrenal mass to rule out malignancy and functional activity.

1.  **Biochemical Screening:**
    *   Crucial to rule out [[General Medicine/Jignotes/Endocrine/Pheochromocytoma]] or functional neuroblastoma before surgery.
    *   **Tests:**
        *   Plasma free metanephrines.
        *   24-hour urinary catecholamines and VMA (Vanillylmandelic acid).
        *   Urinary free cortisol (to rule out [[Cushing Syndrome|Cushing's syndrome]]).

2.  **Imaging:**
    *   **[[Computed Tomographyscan|CT Scan]]:** Well-circumscribed, homogeneous mass. May show discrete, punctate calcifications (less common than in neuroblastoma).
    *   **[[Magnetic Resonance Imaging#Magnetic Resonance Imaging|Magnetic Resonance Imaging]]:** T2-weighted images typically show hyperintensity. This is the preferred modality for characterizing adrenal lesions.
    *   **MIBG Scan:** Meta-iodobenzylguanidine scan may show uptake in catecholamine-secreting tumors, helpful in distinguishing from other adrenal masses.

### Differential Diagnosis
It is essential to differentiate ganglioneuroma from other tumors of the adrenal gland and sympathetic chain.

| Feature | Ganglioneuroma | Neuroblastoma | Pheochromocytoma |
| :--- | :--- | :--- | :--- |
| **Behavior** | Benign | Malignant | Potentially Malignant (10%) |
| **Age Group** | Older children/Adults | Infants/Young children (<5 yrs) | Adults (peaks 4th-5th decade) |
| **Cell Type** | Mature ganglion cells | Immature neuroblasts | Chromaffin cells |
| **Hormones** | Usually Silent | Catecholamines (VMA elevated) | Catecholamines (Metanephrines) |
| **Imaging** | Well-defined | Crosses midline, calcifications | Vascular, necrosis |

### Treatment
The management is primarily surgical, given the benign nature of the lesion.

*   **Complete Excision:** This is the treatment of choice.
*   **Surgical Approach:**
    *   **Laparoscopic Adrenalectomy:** Preferred for smaller, well-defined lesions.
    *   **Open Adrenalectomy:** Required for very large tumors or those adherent to major vessels (e.g., IVC, Aorta).
*   **Biopsy:** Generally contraindicated if pheochromocytoma is suspected due to the risk of hypertensive crisis, but may be considered if biochemical workup is negative and diagnosis is unclear.

### Prognosis
*   **Outcome:** Excellent following complete surgical excision.
*   **Recurrence:** Rare.
*   **Malignant Transformation:** Extremely rare.

---
### Mnemonic: GANG
*   **G**anglion cells (Mature)
*   **A**symptomatic (Usually incidentaloma)
*   **N**eural crest origin (Sympathetic chain)
*   **G**ood prognosis (Benign)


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
