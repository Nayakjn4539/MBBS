---
status: pending
tags: []
subject: Dermatology
topic: Genodermatoses
up: 250
---

# CADASIL Syndrome

### Definition
**CADASIL** stands for **Cerebral autosomal dominant arteriopathy with subcortical infarcts and leukoencephalopathy**. It is a rare, inherited **neurovascular disease** that predominantly affects young and middle-aged individuals. It is recognized as the most common heritable cause of **[[Stroke and Rheumatic Heart Disease|stroke]]** and **[[vascular dementia]]** in adults.

### Genetics and Etiology
*   **Inheritance Pattern:** Autosomal dominant.
*   **Gene Defect:** The syndrome is caused by mutations in the **NOTCH3 gene**, which is responsible for encoding a specific **transmembrane protein**. 

### Clinical Presentation
The clinical manifestations of **CADASIL syndrome** evolve progressively over the patient's lifespan, predominantly affecting the **[[central nervous system]]**. 

| Age Group | Characteristic Clinical Manifestations |
| :--- | :--- |
| **Children** | **Cognitive impairment** |
| **Young Adults** | **Depression** and **migraine with aura** |
| **30s to 50s** | **Executive dysfunction**, **apathy**, **mood disturbances**, and **motor disability** |
| **60s and 70s** | Severe **[[Vascular Dementia\|dementia]]** |

*Note:* While considered primarily a neurological disorder, rare atypical presentations with prominent cutaneous involvement have been reported in dermatologic literature.

### Pathology and Histology
The pathological hallmark of the disease involves the microscopic alterations of the vasculature:
*   **Granular osmophilic material** (GOM) is deposited pathologically within the media of **arterial walls**.
*   These deposits are diagnostic and are optimally visualized utilizing **electron microscopy**. 
*   Alternatively, the abnormal GOM can be demonstrated using targeted **immunostains**.

> [!warning] Diagram Alert
> Electron micrograph showing the pathological deposition of granular osmophilic material (GOM) in the media of a small arterial wall

### Diagnosis
*   **First-line testing:** **[[Molecular Diagnostics|Genetic testing]]** is the gold standard and should be utilized to confirm the diagnosis, successfully identifying the vast majority of patients with the condition.
*   **Skin biopsy** / **Ultrastructural examination**: Because **arterial walls** in the skin are affected, a **skin biopsy** can be diagnostically useful but is generally restricted to the following indications:
    *   When the patient has a negative genetic screen but exhibits classic clinical features highly suggestive of **CADASIL**.
    *   When formal **genetic testing** is unavailable.

### Mnemonic
To easily recall the progressive age-related symptoms of CADASIL, remember **C-A-D-S**:
*   **C**hildren: **C**ognitive impairment
*   **A**dults: **A**ura (migraines) & Agony (depression)
*   **D**eclining middle-age: **D**ysfunction (executive) & **D**isability (motor)
*   **S**eniors: **S**enility (Dementia)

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
