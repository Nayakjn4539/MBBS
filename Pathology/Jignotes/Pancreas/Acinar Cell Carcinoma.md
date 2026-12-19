---
status: pending
tags: []
subject: Pathology
topic: Pancreas
up: 671
---
# Acinar Cell Carcinoma 
**Acinic cell carcinoma** (also referred to as acinar cell carcinoma) is a rare, malignant neoplasm characterized by serous acinar cell differentiation. It primarily arises in the salivary glands, though rare variants can manifest in other organs, such as the pancreas.

### Epidemiology and Incidence
*   **Rarity:** Acinar cell carcinoma is an extremely rare malignant neoplasm of the [[exocrine pancreas]].
* - **Age of Onset:** Typically presents in the fifth decade of life (40–50 years).
- **Gender:** Exhibits a slight female predilection, with a female-to-male ratio of 1.5:1.
- **Location:**
    - **Parotid Gland:** Most common site, representing roughly 90% of cases.
    - **Minor Salivary Glands:** Can occasionally occur here.
    - **Bilaterality:** Bilateral parotid disease is seen in approximately 3% of cases.
*   **Prevalence:** It accounts for strictly **less than 1% to 2%** of all pancreatic tumours.
*   **Comparison:** This is in stark contrast to pancreatic ductal adenocarcinoma, which arises from the ductal epithelium (normally comprising <4% of total pancreatic cells) but is responsible for the vast majority of pancreatic cancers.

### Histopathology and Morphology
*   **Structure:** The tumour characteristically reproduces the architectural pattern of normal [[pancreatic acini]]. The cells grow in solid nests, acini, or small glandular units.
*   **Cellular Features:** The neoplastic cells typically have abundant granular cytoplasm. The apical portion of the cytoplasm is often intensely eosinophilic due to the accumulation of zymogen granules (which contain packaged digestive enzymes). The nuclei are usually uniform with prominent single nucleoli.
*   **Stroma:** Unlike typic al pancreatic ductal adenocarcinoma, which is famous for its intense desmoplasia (dense fibrous stroma), acinar cell carcinoma

> [!warning] Diagram Alert
> Microscopic drawing comparing the heavily desmoplastic stroma and irregular mucin-producing glands of ductal adenocarcinoma versus the highly cellular, lobular, zymogen-rich acinar pattern of acinar cell carcinoma

### Clinical Presentation (Lipase Hypersecretion Syndrome)
- **Primary Symptom:** Most commonly presents as a slow-growing, painless, asymptomatic, and enlarging mass.
- **Physical Examination:** The mass is typically small, firm, and freely mobile. Clinically, it strongly mimics a benign mixed tumor (pleomorphic adenoma).
- **Nerve Involvement:** Facial nerve palsy is _rare_, reflecting the generally low-grade nature of the tumor.
*   **Systemic Symptoms:** Because the neoplastic cells differentiate towards functional acinar cells, they can secrete massive amounts of pancreatic enzymes, most notably [[lipase]], directly into the bloodstream.
*   **Schmid Triad:** The systemic release of lipase leads to a characteristic paraneoplastic syndrome presenting with:
    1.  **Subcutaneous fat necrosis** (manifesting as painful, erythematous, nodular skin lesions that mimic [[erythema nodosum]]).
    2.  **Polyarthralgia** or **polyarthritis** (due to fat necrosis occurring within the joint spaces and periarticular tissues).
    3.  **Peripheral eosinophilia**.
*   **Local Symptoms:** Patients may also present with non-specific features common to other pancreatic masses, such as [[Chronic abdominal pain|abdominal pain]], weight loss, and occasionally [[Post-Hepatic Jaundice\|obstructive jaundice]] (if the tumour compresses the biliary tree).

### Immunohistochemistry (IHC)
To confirm the diagnosis of an acinar cell carcinoma and differentiate it from [[pancreatic neuroendocrine tumours]] or solid variants of ductal adenocarcinoma, specific [[Merkel cells#Immunohistochemical Markers|immunohistochemical markers]] are utilized:

| Marker Type | Key IHC Markers | Significance |
| :--- | :--- | :--- |
| **Exocrine/Acinar Markers** | [[Trypsin]], Chymotrypsin, Lipase | Highly specific; highlights the presence of zymogen granules within the neoplastic cells. |
| **Novel Acinar Marker** | BCL10 | Shows strong, diffuse cytoplasmic/nuclear staining in acinar differentiation. |
| **Epithelial Markers** | Cytokeratin (CK) | Confirms the epithelial nature of the carcinoma. |

|Stain/Marker|Reaction|Diagnostic Significance|
|---|---|---|
|**PAS (Periodic acid-Schiff)**|Positive|Resistant to diastase digestion; highlights zymogen granules|
|**Mucicarmine**|Negative to Weakly Reactive|Differentiates from high-grade mucin-producing tumors|
|**DOG1**|Positive|Confirms acinar differentiation|
|**SOX10**|Positive|Supports salivary gland neoplasm origin|
|**Mammaglobin**|Negative|Crucial for differentiating it from secretory carcinoma|

#### Mnemonic
To remember the key features of **ACINAR** Cell Carcinoma:
*   **A**rthritis / Arthralgia (due to systemic fat necrosis)
*   **C**hymotrypsin & Cytokeratin positive
*   **I**ncreased Lipase (causing Schmid triad)
*   **N**ecrosis of subcutaneous fat
*   **A**cinar pattern mirroring normal pancreatic anatomy
*   **R**are (accounts for only 1-2% of pancreatic tumours)

---
## Management & Treatment

Because it is predominantly a low-grade malignancy, the treatment approach leans towards complete but conservative surgical resection:

1. **Surgical Excision:** The treatment of choice.
2. **Procedure Details:** Superficial or total parotidectomy is highly recommended. The facial nerve is meticulously preserved unless directly invaded by the tumor.
3. **Prognostic Caveats:** Recurrences are well-documented and typically occur under the following conditions:
    - Incomplete surgical resection (positive margins)
    - Deep parotid lobe involvement
    - Unusually large tumor size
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
