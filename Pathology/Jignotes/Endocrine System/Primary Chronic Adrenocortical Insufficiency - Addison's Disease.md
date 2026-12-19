---
status: pending
tags: []
subject: Pathology
topic: Endocrine System
up: 898
---

# Primary Chronic Adrenocortical Insufficiency - Addison's Disease

### Definition and Overview
Addison's disease, originally described by Thomas Addison (1793–1860), is a rare clinical condition characterized by the progressive, chronic destruction of more than 90% of the [[adrenal cortex]] bilaterally. A critical exam point is that clinical manifestations of this adrenocortical insufficiency do not appear until at least 90% of the gland is functionally compromised.

### Etiology and Pathogenesis
Any condition that causes marked chronic destruction of the [[Adrenal Glands - Anatomy and Physiology|adrenal glands]] can lead to Addison's disease. Currently, more than 90% of cases are attributed to three primary culprits: autoimmune adrenalitis (idiopathic), [[tuberculosis]], and metastatic cancer. 

**Other Notable Causes:**
*   Fungal infections (e.g., [[histoplasmosis]])
*   [[Amyloidosis]]
*   [[Sarcoidosis]]
*   Haemochromatosis
*   [[Lymphoma|Lymphomas]]
*   Adrenal haemorrhage

> **Mnemonic to remember the causes of Addison's Disease:** 
> **MATHS FL**
> *   **M**etastatic cancer
> *   **A**utoimmune adrenalitis / **A**myloidosis
> *   **T**uberculosis
> *   **H**aemochromatosis / **H**istoplasmosis
> *   **S**arcoidosis
> *   **F**ungal infections
> *   **L**ymphomas

### Morphology

> [!warning] Diagram Alert
> macroscopic and microscopic features of addisons disease comparing autoimmune adrenalitis versus tuberculous adrenalitis

#### Gross Pathology
*   The adrenal glands are bilaterally small and irregularly shrunken.
*   Due to the massive volume loss, the glands are often very difficult to identify within the surrounding suprarenal adipose tissue.

#### Microscopic Pathology (Histopathology)
The general histological hallmark is a collapsed network of connective tissue containing only scattered, residual cortical cells. Specific microscopic features vary depending on the underlying etiology:

| Underlying Etiology | Key Microscopic Features |
| :--- | :--- |
| **Autoimmune adrenalitis (Idiopathic)** | Variable and non-specific lymphocytic infiltrate replacing the normal cortical architecture. Classified as a localized, organ-specific autoimmune disease. |
| **Tuberculosis** | Specific features characteristic of infection, such as caseating granulomas and tissue destruction. |
| **Histoplasmosis / Fungal** | Granulomatous inflammation and presence of specific fungal microorganisms. |
| **Metastatic cancer** | Replacement of the normal adrenal cortex by infiltrating malignant cells. |

### Clinical Associations
Due to the chronic loss of adrenal hormones, the patient is pushed into a hypometabolic state. A notable hematological manifestation of this endocrine dysfunction is the development of an anaemia of hypometabolic state.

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
