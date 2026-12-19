---
status: pending
tags: []
subject: Surgery
topic: Endocrine
up: 203
---

# Breast - Carcinoma in pregnancy

# Breast Carcinoma in Pregnancy (Pregnancy Associated Breast Cancer)

### Definition
Pregnancy Associated Breast Cancer (PABC) is defined as breast cancer diagnosed during pregnancy or within one year of delivery.

### Clinical Features and Characteristics
*   **Receptors:** Tumors are frequently **Estrogen Receptor (ER)** and **Progesterone Receptor (PR)** negative.
*   **Behavior:** These are typically **aggressive tumors**.
*   **Presentation:** often presents as a painless lump. Diagnosis is frequently delayed due to the physiological engorgement and density of the breast during pregnancy and lactation.

### Investigations
*   **Diagnosis:** The gold standard for diagnosis is Core Biopsy.
*   **Imaging:**
    *   **Investigation of Choice (IOC):** [[Ultrasonography]] (USG) is the preferred initial imaging modality.
    *   **Mammography:** Can be performed with abdominal shielding if necessary, but USG is the primary tool.

> [!warning] Diagram Alert
> Algorithm for the management of breast lump in pregnancy, differentiating between cystic and solid lesions based on ultrasound

### Management Protocols

The management depends heavily on the gestational age of the fetus at the time of diagnosis.

#### 1. Surgery
*   **Surgery** is the mainstay of treatment and is considered safe.
*   **Types:**
    *   Mastectomy.
    *   Breast Conserving Surgery (BCS).
*   **Timing:**
    *   If **BCS** is performed in the **2nd or 3rd trimester**, [[Breast - Radiotherapy|Radiotherapy]] is delayed until **after delivery**.
    *   **Mastectomy** can be performed in the **1st trimester**.

#### 2. Chemotherapy
*   **1st Trimester:** **Contraindicated** due to the high risk of teratogenicity and fetal malformation.
*   **2nd and 3rd Trimesters:** Considered **Safe** to administer [[Germ cell tumours of ovary#Chemotherapy|Chemotherapy]].
*   Common regimens include Anthracyclines (e.g., Adriamycin, [[Cyclophosphamide]]).

#### 3. Radiotherapy (RT)
*   **Contraindicated** in **ALL** trimesters (1st, 2nd, and 3rd) due to the risk of fetal radiation scatter.
*   Must be deferred until **postpartum**.

#### 4. Hormonal Therapy (HT)
*   **Contraindicated** during pregnancy.
*   Agents like Tamoxifen are teratogenic and should only be started after delivery.

### Summary of Treatment by Modality

| Modality | 1st Trimester | 2nd Trimester | 3rd Trimester | Post-Partum |
| :--- | :--- | :--- | :--- | :--- |
| **Surgery** | Safe (Mastectomy preferred) | Safe (Mastectomy or BCS) | Safe (Mastectomy or BCS) | Safe |
| **Chemotherapy** | **Contraindicated** | **Safe** | **Safe** | Safe |
| **Radiotherapy** | **Contraindicated** | **Contraindicated** | **Contraindicated** | Safe |
| **Hormonal Therapy** | **Contraindicated** | **Contraindicated** | **Contraindicated** | Safe |

### Prognosis
*   Historically considered poor due to delayed diagnosis.
*   Stage-for-stage, the prognosis is similar to non-pregnant women if treated appropriately.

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
