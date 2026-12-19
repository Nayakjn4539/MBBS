---
status: pending
tags: []
subject: Pediatrics
topic: Endocrine And Metabolic Disorders
up: 395
Date: 2026-10-13
Time: 15:26
video link:
---

# Pheochromocytoma

#### Definition and Etiology
*   A **pheochromocytoma** is a rare catecholamine-secreting tumor that typically arises from the chromaffin cells of the [[adrenal medulla]]. 
*   **Extra-adrenal sites:** It can also arise from the abdominal sympathetic chain, the peri-adrenal area, or within the thoracic cavity.
*   The tumor primarily secretes [[catecholamines]] such as adrenaline and [[Norepinephrine|noradrenaline]].

#### Epidemiology and Genetic Associations
*   While rare in the pediatric population, pheochromocytoma in children exhibits distinct characteristics compared to the adult form:
    *   It is more likely to be **bilateral**.
    *   It is frequently associated with underlying **genetic syndromes**, including:
        *   **[[Neurofibromatosis]]**
        *   **von Hippel-Lindau disease**
        *   **[[Multiple endocrine neoplasia type 2]] (MEN type 2)**

#### Clinical Features
The clinical manifestations are a direct consequence of excessive catecholamine secretion and sympathetic overstimulation.
*   **[[Cardiovascular Diseases|Hypertension]]:** This is a hallmark feature and can be sustained, labile, or paroxysmal.
*   **Paroxysmal episodes:** Patients may experience sudden attacks characterized by:
    *   Headache
    *   Palpitations
    *   Excessive [[Sweating Mechanism|sweating]]
    *   Pallor
*   **Other systemic symptoms:**
    *   Nausea and vomiting
    *   Visual disturbances
    *   Unexplained weight loss (due to the hypermetabolic state induced by catecholamine excess)
    *   Occasionally, patients may present with convulsions.

#### Diagnosis and Evaluation
*   **Differential Diagnosis:** It is crucial to rule out other common causes of childhood hypertension before confirming the diagnosis, such as:
    *   Renal parenchymal disorders
    *   [[Renal Artery Stenosis]]
    *   [[Coarctation of aorta]]
*   **Biochemical Diagnosis:** The diagnosis is established by demonstrating elevated levels of catecholamines and their metabolites in the urine.
    *   Specific metabolites measured in the urine include **vanillylmandelic acid (VMA)** and **homovanillic acid (HVA)**. These serve as highly useful [[Mucinous tumours of ovary#Tumor Markers|tumor markers]] for both diagnosis and disease monitoring.

#### Tumor Localization and Imaging
Once biochemical confirmation is achieved, imaging studies are required to locate the primary tumor and identify any multiple or extra-adrenal lesions (which are more common in children).
*   **[[Ultrasonography]]**
*   **[[Computed Tomographyscan|Computed tomography]] (CT scan)**
*   **[[Magnetic Resonance Imaging#Magnetic Resonance Imaging|Magnetic resonance imaging]] (MRI scan)**
*   **123I metaiodobenzyl-guanidine scintigraphy (MIBG scan):** This highly specific nuclear medicine scan targets catecholamine-secreting tissues and is particularly useful for identifying the anatomical location of the tumor, detecting multiple tumors, or finding metastatic disease.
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
