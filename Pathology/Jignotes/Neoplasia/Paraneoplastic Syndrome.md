---
status: pending
tags: []
subject: Pathology
topic: Neoplasia
up: 245
---
# Paraneoplastic Syndrome

### Paraneoplastic Syndromes

**Definition**
A paraneoplastic syndrome is a symptom complex occurring in patients with [[Molecualr Basis of Cancer|cancer]] that cannot be explained either by the local or distant spread of the tumour, or by the elaboration of [[Functional Organization Of The Human Body And Control Of Internal Environment\|hormones]] indigenous to the tissue from which the tumour arose.

**Clinical Significance**
Recognizing a paraneoplastic syndrome is of critical clinical importance for several reasons:
*   **Early Detection:** It may be the earliest manifestation of an occult (hidden) neoplasm.
*   **Symptomatology:** It can produce significant clinical problems and severe morbidity, which may even be fatal, due to the excessive production of hormones or [[Cytokines|cytokines]].
*   **Diagnostic Confusion:** It may mimic metastatic disease, potentially leading to inappropriate treatment strategies.
*   **Tumour Monitoring:** The specific products causing the syndrome can serve as [[tumour markers]] to monitor for recurrence in patients who have undergone surgical resection, [[Chemotherapy of Multi-bacillary Leprosy|chemotherapy]], or [[radiation therapy]].

> [!warning] Diagram Alert
> Flowchart depicting the mechanism of paraneoplastic endocrinopathies, such as ectopic hormone production by tumour cells versus normal endocrine feedback loops

---

### Classification of Paraneoplastic Syndromes

A simple way to remember the broad categories of paraneoplastic syndromes is the mnemonic **"END B-V"**:
*   **E**ndocrinopathies
*   **N**euromuscular syndromes
*   **D**ermatological disorders
*   **B**one and soft-tissue changes
*   **V**ascular and haematological changes

#### 1. Endocrinopathies
These are the most common paraneoplastic syndromes, typically arising when cancer cells ectopically produce and secrete hormones or hormone-like peptides.

| Clinical Syndrome | Underlying Cancer | Pathogenic Mechanism |
| :--- | :--- | :--- |
| **[[Cushing Syndrome\|Cushing's syndrome]]** | Small cell carcinoma of lung, [[pancreatic carcinoma]], neural tumours | Ectopic production of [[Adrenocorticotropic Hormone\|ACTH]] or ACTH-like substance |
| **Hypercalcaemia** | [[Squamous cell carcinoma]] of lung, [[renal cell carcinoma]], [[breast carcinoma]], Adult T-cell leukaemia/lymphoma | Elaboration of Parathormone-like protein (PTHrP), [[vitamin D]], or [[Biological DMARDs TNF-alpha inhibitors\|TNF-alpha]] |
| **Syndrome of Inappropriate Antidiuresis (SIADH)** | Small cell carcinoma of lung, prostate carcinoma, intracranial tumour | Secretion of [[Antidiuretic Hormone\|ADH]] or atrial natriuretic factor |
| **Hypoglycaemia** | Islet cell tumour of pancreas, mesothelioma, fibrosarcoma | Production of [[insulin]] or insulin-like substance |
| **[[Stomach - Carcinoid Syndrome\|Carcinoid syndrome]]** | Bronchial carcinoid tumour, pancreatic carcinoma, gastric carcinoma | Secretion of [[serotonin]] and [[bradykinin]] |
| **Polycythaemia** | Renal cell carcinoma, [[hepatocellular carcinoma]], cerebellar haemangioma | Ectopic secretion of [[erythropoietin]] |

#### 2. Neuromuscular Syndromes
These often result from an immunologic response where [[antibodies]] directed against [[tumour antigens]] cross-react with normal neural or muscular tissues.

| Clinical Syndrome | Underlying Cancer | Pathogenic Mechanism |
| :--- | :--- | :--- |
| **[[Myasthenia gravis]]** | [[Thymoma]] | Immunologic (Antibodies against acetylcholine receptor) |
| **[[Lambert-Eaton myasthenic syndrome]]** | Small cell carcinoma of lung | Immunologic |
| **Neuromuscular disorders** (e.g., peripheral neuropathies, polymyopathy) | [[Lung carcinoma]], breast carcinoma | Immunologic cross-reactivity |

#### 3. Dermatological Disorders
Skin manifestations can occasionally herald the presence of an underlying internal malignancy. 

| Clinical Syndrome | Underlying Cancer | Pathogenic Mechanism |
| :--- | :--- | :--- |
| **[[Acanthosis nigricans]]** (Velvety thickening of skin folds) | Gastric carcinoma, colon carcinoma, lung carcinoma, uterine carcinoma | Secretion of Epidermal growth factor |
| **Sign of Leser-TrÃ©lat** (Sudden onset of multiple seborrheic keratoses) | Internal malignancies (e.g., gastrointestinal tract tumours) | Production of growth factors |
| **[[Dermatomyositis]]** | Bronchogenic carcinoma, breast carcinoma | Immunologic |

#### 4. Osseous, Joint, and Soft Tissue Changes
These are primarily associated with intrathoracic malignancies.

| Clinical Syndrome | Underlying Cancer | Pathogenic Mechanism |
| :--- | :--- | :--- |
| **Hypertrophic osteoarthropathy** | Lung carcinoma (Bronchogenic carcinoma) | Not fully known |
| **Clubbing of fingers** | Lung carcinoma | Not fully known |

#### 5. Vascular and Haematological Syndromes
Cancer patients frequently exhibit an increased tendency for coagulation due to the release of procoagulant factors by tumour cells.

| Clinical Syndrome | Underlying Cancer | Pathogenic Mechanism |
| :--- | :--- | :--- |
| **Migratory thrombophlebitis** (Trousseau's phenomenon) | Pancreatic carcinoma, lung carcinoma, gastrointestinal tract cancers | Hypercoagulability |
| **[[Nonbacterial thrombotic endocarditis]]** (Marantic endocarditis) | Advanced cancers | Hypercoagulability |
| **[[Definition and Classification of Anemia\|Anaemia]]** | Thymoma | Unknown / Immunologic |

---

**ðŸ’¡ Mnemonic for Small Cell Lung Cancer (SCLC) Paraneoplastic Associations:**
Remember **"SCLC"** causes a lot of paraneoplastic issues:
*   **S** - **SIADH** (Syndrome of Inappropriate ADH)
*   **C** - **Cushing's syndrome** (Ectopic ACTH)
*   **L** - **Lambert-Eaton myasthenic syndrome**
*   **C** - **[[Clubbing]]** (and other paraneoplastic neuropathies)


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
