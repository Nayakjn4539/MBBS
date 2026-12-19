---
status: pending
tags: []
subject: Pathology
topic: Central Nervous System
up: 1059
---

# Friedreich Ataxia

### Genetics and Inheritance
**Friedreich Ataxia** is an inherited neurodegenerative disease that follows an **[[autosomal recessive]]** pattern of inheritance. The fundamental genetic defect is the expansion of an unstable **trinucleotide repeat** containing the sequence **GAA**. This repeat expansion specifically occurs within the **frataxin gene**. 

### Pathogenesis and Molecular Pathology
The pathophysiology of the disease revolves around the loss of function of the encoded protein, **frataxin**. 
*   **Frataxin** is a critical protein that is essential for normal **mitochondrial iron regulation**. 
*   The absence or significant reduction of this protein leads to a pathological **iron buildup** within the mitochondria.
*   The abnormal accumulation of iron generates severe **free radical damage**, which is highly toxic to metabolically active cells like neurons and cardiomyocytes.

> [!warning] Diagram Alert
> flowchart showing gaa trinucleotide expansion in the frataxin gene leading to mitochondrial iron accumulation, free radical generation, and subsequent neuronal and cardiac cell death

### Neuropathology and Morphologic Changes
The disease is primarily classified as a **degenerative disorder** targeting both the **[[cerebellum]]** and the **spinal cord**. The hallmark morphological change is the progressive degeneration of multiple **spinal cord tracts** alongside cerebellar atrophy.

### Clinical Features
Patients generally present with initial symptoms during early childhood. The disease follows a progressive and debilitating course, with patients typically becoming wheelchair bound within a few years of onset.

The clinical presentation can be divided by the affected organ systems:

**1. Neurological Manifestations**
*   **Ataxia**: Gait instability directly resulting from the degeneration of the **cerebellum**.
*   **Sensory Loss**: Progressive loss of **vibratory sense** and **proprioception** due to the degeneration of the posterior columns in the spinal cord.
*   **Motor Deficits**: Pronounced muscle weakness in the lower extremities.
*   **Reflexes**: Characteristic loss of **deep tendon reflexes** due to combined spinal and peripheral nerve pathway disruption.

**2. Cardiac Manifestations**
*   Patients have a strong and highly specific association with **[[hypertrophic cardiomyopathy]]**. Cardiac involvement is a major cause of morbidity and mortality in these patients.

### Summary of Anatomic Lesions and Clinical Signs
| Anatomic Site Affected | Clinical Manifestation |
| :--- | :--- |
| **Cerebellum** | **Ataxia** |
| **Spinal cord tracts** (posterior columns) | Loss of **vibratory sense** and **proprioception** |
| **Spinal cord tracts** (motor pathways) | Lower extremity muscle weakness |
| **Deep tendon reflex arcs** | Absent **deep tendon reflexes** |
| **Myocardium** | **Hypertrophic cardiomyopathy** |

### Mnemonic to Remember Friedreich Ataxia
> **"My FRAT brother Friedreich is always GAA-ging on IRON and his HEART is too big!"**
*   **FRAT**: **Frataxin gene** mutation.
*   **Friedreich**: **Friedreich Ataxia**.
*   **GAA-ging**: **GAA** trinucleotide repeat expansion.
*   **IRON**: **Mitochondrial iron regulation** defect leading to free radical damage.
*   **HEART**: Associated with **hypertrophic cardiomyopathy**.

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
