---
status: pending
tags: []
subject: Pathology
topic: The Female Genital Tract
up: 792
---
# Extramammary Paget Disease

### Extramammary Paget Disease of the Vulva

#### Overview and Pathogenesis
Extramammary Paget Disease is a rare malignant condition of the [[vulva]] that represents a form of carcinoma in situ. 
*   It is characterized by the proliferation of malignant epithelial cells strictly confined within the [[epidermis]] of the vulvar skin.
*   **Key Distinction:** Unlike Paget disease of the nipple (which is almost always associated with an underlying invasive carcinoma), Extramammary Paget Disease of the vulva is usually *not* associated with an underlying carcinoma.

#### Clinical Presentation
The classical clinical presentation involves the following morphological features on the vulvar skin:
*   **Erythematous** (red, inflamed) appearance
*   **Pruritic** (intensely itchy)
*   **Ulcerated** or crusted lesions

> [!warning] Diagram Alert
> clinical photograph and microscopic illustration comparing extramammary paget disease of the vulva with vulvar melanoma

#### Differential Diagnosis and Immunohistochemistry
Clinically and histologically, Extramammary Paget Disease must be aggressively distinguished from [[melanoma]], which can rarely occur on the vulva and presents with a similar spread of atypical cells in the epidermis. 

Definitive diagnosis heavily relies on special stains and [[immunohistochemistry]]:

| Biomarker / Stain | Paget cells | Melanoma |
| :--- | :--- | :--- |
| **PAS (Periodic acid-Schiff)** | **Positive (+)** | Negative (-) |
| **Keratin** | **Positive (+)** | Negative (-) |
| **S100 protein** | Negative (-) | **Positive (+)** |

#### Mnemonic
To remember the immunohistochemical profile for exams:
**"Paget Packs Keratin"**
*   **P**aget cells are **P**AS positive
*   **Packs** = **P**ositive
*   **Keratin** = **Keratin** positive
*(Since it is an epithelial lesion, it is Keratin/PAS positive and S100 negative. Melanoma is neural crest-derived, hence S100 positive).*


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
