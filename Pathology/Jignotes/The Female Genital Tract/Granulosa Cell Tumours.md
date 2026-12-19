---
status: pending
tags: []
subject: Pathology
topic: The Female Genital Tract
up: 825
---
# Granulosa Cell Tumours

### Granulosa Cell Tumour

**Classification and Origin**
A [[Granulosa Cell Tumours#Granulosa Cell Tumour|Granulosa cell tumour]] is an ovarian neoplasm that falls under the category of Sex cord-stromal tumours. It originates from the [[granulosa cells]], which are the somatic cells that normally surround the oocyte within the ovarian follicle. 

**Microscopic Pathology (Histology)**
The histological diagnosis of a Granulosa cell tumour relies on characteristic architectural and cytological features:
*   **Growth Patterns:** The neoplastic granulosa cells can arrange themselves in a wide variety of patterns. The most commonly observed patterns include microfollicular, macrofollicular, trabecular, solid bands, and diffuse sheets.
*   **Call-Exner bodies:** This is the classic, pathognomonic diagnostic feature of the microfollicular pattern. They appear as characteristic rosette-like structures where a circular row of uniform granulosa cells surround a central, rounded amorphous pink (eosinophilic) mass.
*   **Nuclear Morphology:** The individual tumour cells are remarkably uniform and feature a distinct longitudinal nuclear groove. This morphological hallmark gives them the appearance of **coffee bean nuclei**.

> [!warning] Diagram Alert
> A microscopic illustration depicting the microfollicular pattern of a Granulosa Cell Tumour. The drawing should highlight rosette-like Call-Exner bodies with central pink amorphous material surrounded by granulosa cells. A zoomed-in insert should clearly show the longitudinal nuclear grooves resembling coffee beans.

**Clinical Features and Gross Morphology** *(Note: The following clinical and macroscopic details are supplemented from standard medical pathology knowledge outside of the provided sources to ensure a comprehensive, exam-ready review).*
*   **Hormonal Activity:** These tumours are typically functional and secrete high levels of oestrogen. 
*   **Clinical Presentation:**
    *   *Prepubertal females:* Present with isosexual precocious puberty.
    *   *Reproductive-age females:* Present with menometrorrhagia (irregular, heavy menses) and breast tenderness.
    *   *Postmenopausal females:* Present with postmenopausal bleeding. The chronic unopposed oestrogen stimulation significantly increases the risk of concurrent [[endometrial hyperplasia]] and endometrial carcinoma.
*   **Gross Appearance:** The tumour is typically a unilateral, solid, and cystic mass. The cut surface often exhibits a yellowish tint (due to lipid-rich steroid-producing cells) interspersed with foci of haemorrhage and cystic degeneration. 
*   **Tumour Marker:** Serum [[Inhibin]] is clinically used as a marker for diagnosis and monitoring of disease recurrence.

---

### Summary of Key Diagnostic Features

| Feature Category | Pathological Findings |
| :--- | :--- |
| **Tumour Category** | Sex cord-stromal tumours |
| **Cell of Origin** | Granulosa cells of the ovarian follicle |
| **Architectural Patterns** | Microfollicular, macrofollicular, trabecular, bands, diffuse sheets |
| **Pathognomonic Structure** | **Call-Exner bodies** (rosette-like arrangement around pink amorphous material) |
| **Characteristic Cytology** | **coffee bean nuclei** (longitudinal nuclear grooves) |

**Mnemonic to remember the hallmark features of Granulosa Cell Tumours:**
Think: **"CALL for a strong COFFEE with OESTROGEN"**
*   **CALL**: **Call-Exner bodies**
*   **COFFEE**: **coffee bean nuclei**
*   **OESTROGEN**: Hyperestrinism (causes precocious puberty or endometrial hyperplasia) 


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
