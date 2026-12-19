---
status: pending
tags: []
subject: Surgery
topic: Endocrine
up: 200
---


# [[Breast conservation Surgery|Breast Conservation Surgery]] (BCS)

### Definition and Concept
**Breast Conservation Surgery (BCS)** aims to excise the breast malignancy with a margin of normal tissue while preserving the cosmetic appearance of the breast.
*   **Concept:** It is based on the principle that breast cancer is a systemic disease; radical local surgery does not improve survival compared to conservative surgery combined with radiotherapy.
*   **Formula:** **BCS + [[Breast - Radiotherapy|Radiotherapy]] = Breast Conservation Therapy (BCT)**.

### Patient Selection Criteria
Selection is based on the ability to achieve clear margins with an acceptable cosmetic result.

#### Indications
*   **Tumor Size:** Generally for T1 and T2 tumors (<4-5 cm). Large tumors may become eligible after downstaging with Neoadjuvant Chemotherapy (NACT).
*   **Tumor-to-Breast Ratio:** There must be adequate breast volume remaining after excision to ensure cosmesis.
*   **Patient Preference:** The patient must be willing to undergo postoperative radiotherapy and accept the risk of local recurrence.

#### Contraindications
These are critical for decision-making and are categorized into absolute and relative.

| Category | Condition | Reasoning |
| :--- | :--- | :--- |
| **Absolute** | **Multicentric disease** | Tumors in different quadrants cannot be excised through a single incision without deformity. |
| | **Diffuse malignant microcalcifications** | Suggests widespread Ductal Carcinoma In Situ (DCIS) throughout the breast. |
| | **Persistently positive margins** | If margins remain involved after re-excision attempts, Mastectomy is required. |
| | **Pregnancy (First/Second Trimester)** | Radiotherapy is contraindicated during pregnancy. (BCS may be possible in 3rd trimester if RT is delayed postpartum). |
| **Relative** | **High Tumor-to-Breast Ratio** | Removing the tumor would leave significant deformity (unless oncoplastic techniques are used). |
| | **Prior Radiotherapy** | Previous radiation to the breast or chest wall prevents further therapeutic dosing. |
| | **Active Collagen Vascular Disease** | Conditions like [[Systemic Lupus Erythematosus]] (SLE) or [[Scleroderma]] carry a high risk of severe radiation toxicity/necrosis. |
| | **Large/Pendulous Breasts** | Technically difficult to deliver homogenous radiation dose (though modern techniques have improved this). |

*Mnemonic for Contraindications: **M**any **M**oms **P**refer **R**adical **S**urgery*
*   **M**ulticentricity
*   **M**icrocalcifications (diffuse)
*   **P**regnancy
*   **R**ecurrence (or inability to get clear margins)
*   **S**LE/Scleroderma (Relative)

---

### Pre-operative Localization
For non-palpable lesions detected on screening (mammography/USG):
*   **Wire Localization:** A hooked wire is placed under image guidance into the center of the lesion to guide the surgeon.
*   **Radio-opaque Clips/Magnetic Markers:** Placed in the tumor bed, especially important if the patient undergoes NACT, as the tumor may vanish (Pathological Complete Response).

---

### Surgical Techniques

#### 1. Wide Local Excision (WLE) / Lumpectomy
This is the standard technique for removing the primary tumor.

**Steps:**
1.  **Incision:** A curvilinear incision is placed directly over the tumor. **Radial incisions should be avoided** to prevent difficulty if conversion to mastectomy is needed later.
2.  **Skin Flaps:** Unlike mastectomy, skin flaps are **NOT** raised. The incision is deepened directly through the breast parenchyma.
3.  **Excision:** The tumor is excised with a **1 cm margin** of macroscopically normal breast tissue.
4.  **Deep Margin:** Usually involves the pectoral fascia. The fascia is generally not removed unless the tumor is close to it.
5.  **Orientation:** The specimen must be oriented for the pathologist to identify margins. Standard suture marking convention:
    *   **Long Suture:** **L**ateral
    *   **Short Suture:** **S**uperior
    *   (Mnemonic: **L**ong is **L**ateral, **S**hort is **S**uperior)
6.  **Closure:** The cavity is usually not obliterated with sutures to avoid distortion; skin is closed cosmetically. However, in oncoplastic surgery, glandular mobilization is used to fill the defect.
7.  **Surgical Bed Marking:** Titanium clips are placed in the tumor cavity to guide the radiation oncologist for the "boost" dose.

> [!warning] Diagram Alert
> Draw a breast showing a curvilinear incision over a lump in the upper outer quadrant. Show a separate incision in the axilla for lymph node management. Indicate the specimen with a long thread on the lateral side and short thread on the superior side.

#### 2. Oncoplastic Breast Surgery (OBS)
Integrates plastic surgery techniques with oncological excision to allow wider excisions without cosmetic deformity.

*   **Level I Oncoplasty:**
    *   Used for excision of **<20%** of breast volume.
    *   Involves simple glandular reshaping or dual-plane undermining (mobilizing tissue from surrounding breast to fill the defect).
*   **Level II Oncoplasty:**
    *   Used for excision of **>20%** of breast volume.
    *   **Volume Displacement:** Using remaining breast tissue to fill the defect (e.g., Round block technique, therapeutic mammoplasty).
    *   **Volume Replacement:** Bringing in tissue from elsewhere (e.g., Latissimus Dorsi flap, LICAP flap, Thoracodorsal Artery Perforator flap).

#### 3. Management of the Axilla
Axillary surgery is performed through a **separate incision** to avoid lymphedema and restriction of arm movement.
*   **Sentinel Lymph Node Biopsy (SLNB):** Standard of care for clinically node-negative axilla. Uses blue dye and/or radioisotope to identify the first draining node.
*   **Axillary Lymph Node Dissection (ALND):** Performed if SLN is positive or if there are clinically palpable nodes (Level I and II nodes cleared).

---

### Margin Assessment
The success of BCS depends on "clear margins" (R0 resection).
*   **Definition:** No ink on tumor (consensus guideline). Some surgeons aim for >1mm or >2mm clearance.
*   **Intra-operative Assessment:**
    *   **Specimen Mammography:** To ensure the lesion and microcalcifications are removed.
    *   **Frozen Section:** Can be used but has a false-negative rate; not universally practiced for margins.
*   **Positive Margins:** If histology shows tumor cells at the inked margin, re-excision (cavity shave) is required. If margins are persistently positive, **total mastectomy** is indicated.

---

### Complications Specific to BCS
*   **Local Recurrence:** Higher than mastectomy (though survival is equivalent).
*   **Cosmetic Deformity:** Denting, nipple deviation, or asymmetry.
*   **Seroma:** Fluid collection in the cavity (usually absorbs spontaneously).
*   **Positive Margins:** Requiring second surgery.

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
