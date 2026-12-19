---
status: Done
tags: []
subject: Surgery
topic: Endocrine
up: 145
---

# Adrenal Glands - Tumour staging

### Adrenocortical Carcinoma (ACC) Staging

[[Adrenal Glands - Adrenocortical Carcinoma|Adrenocortical carcinoma]] is a rare, aggressive malignancy arising from the adrenal cortex. Staging is critical for determining prognosis and treatment strategies. Diagnosis of malignancy is often confirmed histologically using the **Weiss Scoring System** (based on nuclear grade, mitotic rate, atypical mitoses, clear cells, diffuse architecture, necrosis, venous invasion, sinusoidal invasion, and capsular invasion). A score >3 suggests carcinoma.

#### McFarlane Staging System
This system is commonly used to stage adrenocortical carcinoma based on tumor size, nodal status, and distant spread.

| Stage | Definition | Prognosis (5-year survival) |
| :--- | :--- | :--- |
| **Stage I** | Tumour <5 cm in size; localised. | 25% (combined with Stage II) |
| **Stage II** | Tumour >5 cm in size; localised. | 25% (combined with Stage I) |
| **Stage III** | Tumour with local invasion (e.g., into renal vein, IVC, lymph nodes). | 5% (combined with Stage IV) |
| **Stage IV** | Distant spread (metastasis). | 5% (combined with Stage III) |

#### Metastatic Spread Patterns
*   **Common Sites:** Lungs and Liver.
*   **Imaging:** High-resolution CT (HRCT) of the lungs is usually performed to detect secondaries.
*   **Vascular Involvement:** Magnetic resonance angiography (MRA) is used to identify tumor thrombus in the inferior vena cava (IVC).

---

### Neuroblastoma Staging

[[Neuroblastoma]] is the most common extra-cranial solid tumor in children, arising from the [[adrenal medulla]] or sympathetic chain. Staging focuses on the extent of the disease and resectability.

> [!warning] Diagram Alert
> anatomical drawing showing the difference between Stage 3 (crossing midline) and Stage 1/2 neuroblastomas

#### St. Jude's Staging System
This system is crucial for therapeutic planning.

1.  **Stage 1 (Local):** Tumor is confined to the organ or structure of origin.
2.  **Stage 2 (Regional):** Tumor extends in continuity beyond the organ of origin but does not cross the midline. Ipsilateral lymph nodes may be involved.
3.  **Stage 3 (Extensive):** Tumor extends in continuity across the midline. Bilateral lymph nodes may be involved.
4.  **Stage 4 (Disseminated):** Distant metastasis (bone, bone marrow, liver, skin, etc.).

#### Clinical Presentations of Metastasis (Eponyms)
*   **Pepper Syndrome:** Right-sided adrenal neuroblastoma with metastasis to the **Liver**. Common in infants.
    *   *Mnemonic:* **Pep**per = **Hep**atic (Liver).
*   **Hutchinson's Syndrome:** Left-sided adrenal neuroblastoma with metastasis to the **Skull**, **Orbit**, and **Bone**. Common in late childhood. Secondary deposits in the skull mimic spicular [[osteogenic sarcoma]].

#### Additional Staging Definitions
Specific staging criteria often used in conjunction with clinical trials:
*   **(A):** Single extra-abdominal tumor site.
*   **(AR):** Completely (>90%) resected intra-abdominal tumor.
*   **(B):** Multiple extra-abdominal tumor sites.
*   **(C):** Intra-abdominal tumor with or without facial tumor.
*   **(D):** [[Central nervous system]] (CNS) and bone marrow involvement.

---

### Pheochromocytoma Malignancy Assessment
[[General Medicine/Jignotes/Endocrine/Pheochromocytoma]]] arises from the chromaffin cells of the adrenal medulla. Unlike other tumors, malignancy is difficult to diagnose purely on histological grounds.

#### Determination of Malignancy
*   **Definitive Sign:** The presence of **metastases** (local invasion or distant spread) is the only absolute criterion for malignancy in [[Adrenal Glands - Phaeochromocytoma|pheochromocytoma]] and [[Adrenal Glands - Paraganglioma|paraganglioma]].
*   **Size:** Tumor size is **not** a reliable predictor of malignancy.
*   **Sites of Metastasis:** [[Lymph nodes]], Bone, and Liver.

#### Pathological Scoring (PASS)
While not a "stage," the **Pheochromocytoma of the Adrenal Gland Scaled Score (PASS)** helps predict aggressive behavior/malignancy potential based on histology. Features include:
*   Necrosis
*   Haemorrhage
*   High Ki-67 index (proliferation marker)
*   Capsular invasion
*   Vascular invasion
*   Increased Neuron specific enolase (NSE) levels
*   Nuclear DNA ploidy.

---

### Imaging for Staging Adrenal Tumours

Accurate staging relies on distinguishing benign adenomas from malignant carcinomas or metastases.

| Modality      | Utility in Staging                                                                                                                                                                                |
| :------------ | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **CT Scan**   | **Gold Standard** for anatomy. Assess size (>4-6 cm suggests [[Adrenal Glands - Adrenocortical Carcinoma\|adrenocortical carcinoma]]) and density (>10 Hounsfield units suggests malignancy). |
| **MRI**       | Preferred for [[Adrenal Glands - Phaeochromocytoma\|pheochromocytoma]] (avoids contrast reaction). Excellent for visualizing vascular invasion (IVC thrombus) and soft tissue definition.         |
| **MIBG Scan** | Specifically for **functioning tumors** (Pheochromocytoma, Neuroblastoma) to detect extra-adrenal sites or multiple tumors.                                                                       |
| **PET-CT**    | **FDG-PET** is used to distinguish benign from malignant lesions (high uptake in malignancy) and to detect occult metastatic disease.                                                            |
| **Bone Scan** | Used to detect skeletal metastases, particularly in Neuroblastoma.                                                                                                                                |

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
