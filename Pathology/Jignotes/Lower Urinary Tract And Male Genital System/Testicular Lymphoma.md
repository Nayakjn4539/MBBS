---
status: pending
tags: []
subject: Pathology
topic: Lower Urinary Tract And Male Genital System
up: 772
---

# Testicular Lymphoma

### Overview and Incidence
*   Malignant lymphoma accounts for approximately 5% of all testicular malignancies.
*   It holds the distinct clinical significance of being the most common testicular tumour and the leading cause of a testicular mass in elderly males, specifically in men older than 60 years of age (after the fifth decade).

### Key Clinical and Pathological Characteristics
*   **Laterality:** Unlike most primary germ cell tumours which are typically unilateral, testicular lymphoma has a high propensity for bilateral involvement. Bilaterality is observed in roughly half of all diagnosed cases. 
*   **Tumour Classification:** The lesions overwhelmingly belong to the category of [[non-Hodgkin lymphoma]]. 
*   **Histological Subtype:** The most frequently encountered morphological subtype is the large cell non-Hodgkin's lymphoma of the B cell type, classically presenting as [[diffuse large B-cell lymphoma]]. 

> [!warning] Diagram Alert
> flowchart differentiating testicular masses based on patient age highlighting testicular lymphoma as the primary diagnosis in men over 60 years old and showing its histological characteristics

### Distinguishing Features of Testicular Lymphoma

| Feature | Characteristic Finding |
| :--- | :--- |
| **Typical Age of Onset** | Men > 60 years (after the fifth decade) |
| **Overall Frequency** | 5% of all testicular malignancies |
| **Major Lymphoma Type** | Non-Hodgkin lymphoma |
| **Predominant Histological Subtype** | Diffuse large B-cell lymphoma |
| **Laterality** | Frequently bilateral (~50% of cases) |

### Mnemonic for Quick Recall
To remember the key exam-tested facts about Testicular Lymphoma, remember the acronym **OLD B**oys:
*   **O**lder males (Most common testicular mass in men > 60 years)
*   **L**ymphoma (Non-Hodgkin lymphoma)
*   **D**iffuse large B-cell (The predominant histological subtype)
*   **B**ilateral (Often affects both testes)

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
