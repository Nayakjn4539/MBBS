---
status: pending
tags: []
subject: Pathology
topic: Breast
up: 846
---

# Invasive Carcinoma of Breast

### Classification of Invasive Breast Carcinomas
*   Infiltrating (invasive) duct carcinoma-NOS (Not Otherwise Specified) (Most common, ~70%)
*   Infiltrating (invasive) lobular carcinoma
*   [[Medullary carcinoma]]
*   Colloid (mucinous) carcinoma
*   [[Papillary carcinoma]]
*   Tubular carcinoma
*   [[Adenoid cystic carcinoma]]
*   Secretory (juvenile) carcinoma
*   Inflammatory carcinoma

---

### Infiltrating Duct Carcinoma-NOS
This is the most common histological type of [[breast carcinoma]], accounting for about 70% of all cases. It lacks a specific regular and uniform pattern, hence the name "Not Otherwise Specified" (NOS).

**Clinical Presentation:**
*   Most frequently found in the upper outer quadrant of the left breast.
*   Presents as a hard, painless, palpable mass.
*   May be associated with [[Nipple Disorders#Nipple Retraction|nipple retraction]] and fixation to the underlying chest wall.

**Gross Morphology:**
*   Appears as an irregular, hard, cartilage-like mass that cuts with a grating sound.
*   The sectioned surface is grey-white to yellowish with characteristic **chalky streaks**.
*   The tumor extends irregularly into the surrounding adipose tissue.
> [!warning] Diagram Alert
> Gross appearance of infiltrating duct carcinoma showing irregular, infiltrative margins with chalky streaks on cut section

**Microscopic Features:**
*   Composed of anaplastic tumor cells forming solid nests, cords, and poorly formed glandular structures.
*   Tumor cells exhibit pleomorphism, anisonucleosis, prominent nucleoli, and frequent atypical mitotic figures.
*   **Desmoplasia**: The parenchymal tumor cells stimulate the formation of an abundant collagenous stroma, giving the tumor a stony hard or scirrhous consistency. 

---

### Infiltrating Lobular Carcinoma
Accounts for approximately 5% of invasive breast cancers. It arises from the terminal duct lobular unit and has distinct morphological and molecular features.

**Unique Characteristics:**
*   Frequently multicentric and bilateral.
*   Characterized by a loss of E-cadherin (an adhesion molecule) due to mutation in the CDH1 gene.

**Gross Morphology:**
*   Often poorly circumscribed and may not form a distinct hard mass, making clinical and radiological detection difficult. 

**Microscopic Features:**
*   **Indian file pattern / Single file pattern:** Neoplastic cells infiltrate the stroma in single-file linear cords due to dyscohesion (lack of E-cadherin).
*   **Targetoid pattern:** Infiltrating cells may be arranged concentrically around normal ducts in a target-like or "bull's eye" fashion.
*   Individual tumor cells are round, regular, and uniform, with very little pleomorphism and infrequent mitoses.
*   Signet-ring cells distended with intracellular mucin may be observed.

*Mnemonic for Infiltrating Lobular Carcinoma:* **L-L-L**
*   **L**inear arrangement (Indian file)
*   **L**oss of E-cadherin
*   **L**acks distinct mass (often occult)

---

### Medullary Carcinoma
A special variant of ductal carcinoma comprising about 1% of all breast cancers. It is significantly associated with BRCA1 gene mutations. 

**Prognosis:** Has a significantly better prognosis than typical infiltrating duct carcinoma, likely due to a robust host immune response.

**Gross Morphology:**
*   Presents as a large, well-circumscribed, rounded mass.
*   Typically soft and fleshy or brain-like (hence the alternate name "encephaloid carcinoma").
*   Cut section often shows areas of [[haemorrhage]] and [[Tissue Necrosis|necrosis]].

**Microscopic Features:**
*   **Syncytial growth pattern:** Solid sheets of large, highly pleomorphic tumor cells with abundant cytoplasm, large vesicular nuclei, and prominent nucleoli.
*   **Pushing borders:** The tumor margins are well-circumscribed and non-infiltrative.
*   **Lymphoplasmacytic infiltrate:** The scanty, loose connective tissue stroma is heavily infiltrated with [[lymphocytes]] and plasma cells.
*   Minimal or absent ductal carcinoma in situ (DCIS).

---

### Colloid (Mucinous) Carcinoma
A rare subtype that generally occurs in older, postmenopausal women and is associated with an excellent prognosis.

**Microscopic Features:**
*   Characterized by clusters of small, uniform tumor cells (or signet-ring cells) floating in large lakes of extracellular mucin.
*   The borders are usually well-circumscribed.

---

### Inflammatory Carcinoma
A highly aggressive clinical subtype rather than a specific histological entity.
*   Presents with a swollen, erythematous, and tender breast mimicking an inflammation or infection (like mastitis).
*   The underlying mechanism is the extensive invasion and blockage of dermal lymphatic spaces by tumor emboli, leading to severe [[lymphedema]] (peau d'orange appearance).
*   Carries a very poor prognosis.

---

### Grading and Staging of Breast Cancer
**Histological Grading: Bloom-Richardson Grading System**
Grading is based on three parameters, each scored from 1 to 3:
1.  **Tubule formation** (Percentage of tumor forming glands)
2.  **Nuclear pleomorphism** (Degree of nuclear atypia)
3.  **Mitotic count** (Number of mitoses per high-power field)

*The scores are added to classify the tumor into Low grade (Grade I), Intermediate grade (Grade II), or High grade (Grade III).*

**Staging:**
Utilizes the TNM staging system (Tumor size, Node involvement, Metastasis).
*   Axillary lymph node status is the single most important clinical prognostic factor for invasive breast carcinoma. 
*   Spread initially occurs to regional lymph nodes. Distant hematogenous [[metastasis]] frequently involves the lungs, liver, bones, brain, and adrenals.

---

### Molecular Classification and Predictive Factors
Breast carcinomas are routinely evaluated for the expression of hormone receptors and specific growth factor receptors to guide targeted therapies.

| Molecular Subtype | Receptor Status | Clinical Features & Prognosis | Targeted Therapy |
| :--- | :--- | :--- | :--- |
| **Luminal / Hormone Positive** | Estrogen receptor (ER) +ve, Progesterone receptor (PR) +ve, HER2 -ve | Typically well-differentiated. Occurs in older women. Best prognosis. | Responds to hormonal therapy (e.g., Tamoxifen) |
| **HER2 Enriched** | ER -ve, PR -ve, HER2/neu +ve | Poorly differentiated. Poor prognosis. | Responds to [[Trastuzumab]] (Herceptin) |
| **Triple Negative (Basal-like)** | ER -ve, PR -ve, HER2 -ve | Highly proliferative, highly aggressive. Worst prognosis. More common in young women and BRCA1 mutation carriers. | Chemotherapy |

*Note: HER2/neu (ERBB2) is an epidermal growth factor receptor whose gene amplification indicates aggressive tumor behavior but provides a specific target for monoclonal antibody therapy.*
> [!warning] Diagram Alert
> Flowchart illustrating the molecular classification of breast cancer based on ER, PR, and HER2/neu status leading to treatment pathways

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
