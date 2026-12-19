---
status: pending
tags: []
subject: Pathology
topic: Lower Urinary Tract And Male Genital System
up: 775
---

# Prostatic Intraepithelial Neoplasia

### Prostatic Intraepithelial Neoplasia (PIN)

**Prostatic Intraepithelial Neoplasia** (PIN) represents a critical precursor lesion in the development of Prostatic Carcinoma.

#### Key Associations and Clinical Significance
*   Foci of **Prostatic Intraepithelial Neoplasia** (PIN) are classically seen in close association with Prostatic Carcinoma.
*   Identification of PIN on a prostatic biopsy often warrants close clinical follow-up and evaluation for concurrent or subsequent invasive adenocarcinoma.

#### Histopathological Features of Progression (PIN to Carcinoma)
As Prostatic Intraepithelial Neoplasia progresses to frank Prostatic Carcinoma, distinct histological changes occur differentiating the benign/premalignant state from true invasion:
*   **Loss of Basal Cell Layer:** While normal or hyperplastic prostatic glands have a distinct basal layer, invasive carcinoma is characterized by an **absent basal layer**.
*   **Cellular Morphology:** The tumour cells often exhibit altered cytoplasmic features; they may be clear, hyperchromatic, or show eosinophilic (granular) changes.
*   **Invasion:** A hallmark and common occurrence indicating true malignancy (beyond PIN) is the early and frequent invasion of **intraprostatic perineural spaces**.

> [!warning] Diagram Alert
> Histological progression from normal prostatic acini to Prostatic Intraepithelial Neoplasia (PIN) showing atypical cells with intact basal layer, and finally to invasive Prostatic Adenocarcinoma showing absent basal layer and perineural invasion

#### Grading the Progression: Gleason Grading System
When PIN progresses to [[Prostatic Adenocarcinoma]], the resulting tumour is evaluated using the Gleason grading system.

| Feature | Pathological Description |
| :--- | :--- |
| **Basis of Grading** | Based entirely on **glandular architectural patterns** and the relationship of the tumour cells with the stroma. |
| **Exclusions** | It is strictly *not* based on nuclear atypia. |
| **Scoring Method** | Multiple regions are assessed because tumour architecture varies widely from area to area. |
| **Calculation** | A primary score (1-5) and secondary score (1-5) are assigned to two distinct areas and then added to produce a final Gleason score (2-10). |
| **Prognosis** | A higher Gleason score directly correlates with a worse prognosis. |

> **Mnemonic for Key Features of Prostatic Carcinoma (Progressed from PIN): PINC**
> *   **P** - **Perineural invasion** (Early and frequent sign of true malignancy).
> *   **I** - **Intraepithelial neoplasia** (PIN) is closely associated.
> *   **N** - **No basal layer** (Basal cells are absent in invasive glands).
> *   **C** - **Clear, hyperchromatic, or eosinophilic tumour cells**.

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
