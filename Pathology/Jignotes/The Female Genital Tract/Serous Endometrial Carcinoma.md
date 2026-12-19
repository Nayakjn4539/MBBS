---
status: pending
tags: []
subject: Pathology
topic: The Female Genital Tract
up: 805
---


# Serous Endometrial Carcinoma (Type II Endometrial Carcinoma)

### Pathogenesis and Evolution
Unlike the more common Type I (endometrioid) carcinoma which arises from endometrial hyperplasia due to unopposed oestrogen, **Serous Endometrial Carcinoma** arises sporadically in the setting of an **atrophic endometrium**. It typically affects older, postmenopausal women and is not driven by hormonal imbalances. 

The evolution of this tumour follows a distinct and progressive pathway:
1. **Atrophic endometrium**: The baseline resting state of the uterus in postmenopausal women.
2. **Serous endometrial intraepithelial carcinoma (EIC)**: The direct non-invasive precursor lesion. 
3. **Invasive serous carcinoma**: The fully developed, highly aggressive malignancy.

> [!warning] Diagram Alert
> flowchart showing the stepwise evolution of serous endometrial carcinoma from atrophic endometrium to intraepithelial carcinoma to invasive cancer

### Molecular Genetics
The genetic profile of serous endometrial carcinoma is distinctly different from its Type I counterpart. It is primarily driven by mutations that cause profound genomic instability.
*   **TP53 mutation**: This is the hallmark genetic abnormality and is present in the vast majority of cases. It occurs early in the pathogenesis, often already present in the precursor serous endometrial intraepithelial carcinoma stage.
*   **Other associated genetic abnormalities**:
    *   **PIK3CA mutation**
    *   **FBXW7 abnormality**
    *   **PPP2R1A abnormality**
    *   **CCNE1 abnormality**

### Gross and Microscopic Morphology
*   **Gross Features**: The tumour can display either an *exophytic* or *infiltrative* growth pattern. It frequently presents as a shaggy, tan-coloured mass replacing the endometrial cavity. Extensive areas of **[[haemorrhage]]** and **[[Tissue Necrosis|necrosis]]** are very common.
*   **Microscopic Features**: By definition, these tumours are high-grade. They are characterized by a papillary growth pattern, marked cytologic atypia, high mitotic activity, and the presence of psammoma bodies (concentric calcifications). 

### Clinical Features and Prognosis
*   **Presentation**: Patients almost universally present with **postmenopausal bleeding** or irregular, heavy uterine bleeding.
*   **Tumour Behavior**: It is a highly **aggressive tumour**.
*   **Spread**: Unlike Type I tumours that tend to remain localized for longer periods, serous endometrial carcinoma has a strong propensity for early **lymphatic spread** and **intraperitoneal spread** (behaving clinically very similar to ovarian serous carcinoma).
*   **Outcome**: The prognosis is generally poor due to the high likelihood of extrauterine disease at the time of presentation.

---

### Mnemonic to Remember Type II Serous Carcinoma Features
Remember the acronym **SAD TP** to recall the most highly tested features of this aggressive cancer:
*   **S** – **Serous histology** (sporadic occurrence)
*   **A** – **Atrophic endometrium** (the precursor background)
*   **D** – **Disseminates early** (aggressive intraperitoneal and lymphatic spread)
*   **T** – **TP53 mutation** (the hallmark genetic driver)
*   **P** – **Poor prognosis** 

---

### Comparison: Type I vs. Type II Endometrial Carcinoma

| Feature | Type I (Endometrioid Carcinoma) | Type II (Serous Carcinoma) |
| :--- | :--- | :--- |
| **Precursor Lesion** | [[Endometrial hyperplasia]] | Atrophic endometrium, Serous endometrial intraepithelial carcinoma |
| **Molecular Genetics** | Mutations in PTEN, ARID1A, KRAS, beta-catenin, PIK3CA, FGFR2, and microsatellite instability | Mutations in TP53, PIK3CA, FBXW7, PPP2R1A, and CCNE1 |
| **Growth Pattern** | Expansile, glandular | Papillary, infiltrative |
| **Clinical Outcome** | Generally low-grade malignancy; favourable prognosis | Highly aggressive; poor prognosis |
| **Mode of Spread** | Mainly via lymphatic vessels | Intraperitoneal spread and lymphatic spread |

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
