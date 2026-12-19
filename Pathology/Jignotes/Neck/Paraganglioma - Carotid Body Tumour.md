---
status: pending
tags: []
subject: Pathology
topic: Neck
up: 556
---

# Paraganglioma - Carotid Body Tumour

**Definition and Origin**
A Carotid Body Tumour (also known as Chemodectoma or Carotid body paraganglioma) is a rare neoplasm arising from the carotid bodies. 
*   **Location**: It typically develops at the bifurcation of the common carotid arteries.
*   **Cell of Origin**: It originates from parasympathetic paraganglia, which are part of the dispersed neuroendocrine system derived from the primitive neuroectoderm.
*   **Nomenclature**: The term chemodectoma is often used due to the tumour's responsiveness to [[chemoreceptors]].

**Normal Physiology of the Carotid Body**
*   The carotid bodies are a crucial component of the human chemoreceptor system.
*   The cells in this system are highly sensitive to physiological alterations, specifically changes in [[Acid Base Equillibrium|blood pH]] and arterial oxygen tension.
*   They naturally serve as a storage site for [[catecholamines]].

**Epidemiology and Clinical Features**
*   **Age and Gender**: Most commonly presents between the 3rd and 6th decades of life, with a slight female preponderance.
*   **Incidence**: The vast majority are sporadic, though a subset demonstrates a familial incidence. Approximately 5% of cases present with bilateral tumours.
*   **Presentation**: Usually manifests as a slow-growing, firm mass in the lateral neck. Unlike aorticosympathetic paragangliomas (extra-adrenal pheochromocytomas), carotid body paragangliomas rarely secrete excess catecholamines leading to clinical symptoms like [[Systemic hypertension|hypertension]].

> [!warning] Diagram Alert
> anatomical diagram showing the bifurcation of the common carotid artery with a circumscribed dark tan tumour mass nestled between the internal and external carotid arteries

### Morphologic Features

**Gross Pathology**
*   Appears as small, firm, and encapsulated nodules.
*   The cut surface classically displays a dark tan colouration.

**Microscopic Pathology**
*   **Architecture**: Displays a highly characteristic organoid pattern or alveolar pattern, which is the hallmark of neuroendocrine tumours (often referred to as a *zellballen* pattern in related neuroendocrine lesions).
*   **Cellular Details**: Composed of well-differentiated tumour cells with abundant cytoplasm.
*   **Ultrastructure**: The cytoplasm of these cells contains dark neurosecretory granules that store catecholamines.

> [!warning] Diagram Alert
> microscopic structure of a carotid body tumour highlighting the organoid/alveolar nests of tumour cells surrounded by a rich fibrovascular stroma

### Biological Behaviour and Prognosis
*   **Malignancy Potential**: These tumours are predominantly benign in nature.
*   **Recurrence**: Local recurrences are frequent, often complicating surgical management.
*   **Metastasis**: Approximately 10% of carotid body tumours exhibit malignant behaviour and may metastasise widely. 

| Feature | Description |
| :--- | :--- |
| **Primary Location** | Bifurcation of the common carotid arteries |
| **Origin** | Parasympathetic paraganglia / Chemoreceptor system |
| **Secretion** | Stores catecholamines but rarely secretes excess functionally |
| **Microscopic Pattern** | Organoid pattern / Alveolar pattern |
| **Prognosis** | Mostly benign; 10% metastasis rate; frequent local recurrence |

*Mnemonic to remember key features of Carotid Body Tumours:* **C-B-T**
*   **C** - **C**hemodectoma / **C**arotid bifurcation location
*   **B** - **B**enign mostly (but recurrent)
*   **T** - **T**an colored nodules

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
