---
status: pending
tags: []
subject: Dermatology
topic: Melanocytic Nevi
up: 282
---


# Dysplastic Nevi (Atypical Moles)

### Overview and Clinical Significance
Dysplastic nevi (also known as atypical moles or Clark nevi) are benign melanocytic neoplasms that share some clinical and histologic features with [[malignant melanoma]]. 
*   **Dual Role:** They act as both a direct precursor to [[melanoma]] and as a general phenotypic marker for an increased risk of developing *de novo* melanoma on normal-appearing skin. 
*   **Genetics & Syndromes:** They can occur sporadically or as part of Dysplastic Nevus Syndrome (also known as Atypical Mole Syndrome), which has a strong familial component and is associated with a significantly increased frequency of malignant melanoma.

> [!warning] Diagram Alert
> Clinical comparison chart showing a banal nevus, a dysplastic nevus, and a malignant melanoma side-by-side highlighting the ABCDE differences

### Clinical Features and Evaluation
Patients often present with multiple melanocytic nevi. The physical examination and history are critical in distinguishing benign from malignant processes.

*   **Total Body Inspection:** Must include all areas, especially the scalp.
*   **Signature Pattern:** Individual patients typically demonstrate a consistent nevus phenotype (a "signature pattern"). A lesion that differs from this pattern (the "ugly duckling sign") is highly suspicious and should be considered for biopsy.
*   **Dermoscopic Indications for Removal:** Changing clinical features or specific findings on epiluminescence microscopy (dermoscopy) warrant removal. These include:
    *   Increase in diameter or focal enlargement
    *   Radial streaming
    *   Peripheral black dots
    *   Clumping within the pigment network

### Histopathology
The histopathological diagnosis of a dysplastic nevus requires careful evaluation. The National Institutes of Health (NIH) consensus conference outlines characteristic histologic features:

1.  **Basilar melanocytic hyperplasia:** Present with bulbous elongation of the rete ridges.
2.  **Cellular morphology:** Spindle-shaped or epithelioid melanocytes arranged horizontally, aggregating in nests that fuse with adjacent rete ridges.
3.  **Dermal changes:** Lamellar and concentric superficial dermal fibrosis.
4.  **Cytologic atypia:** Usually present, though not strictly essential for the diagnosis.
5.  **"Shoulder Phenomenon":** In compound dysplastic nevi, the junctional component extends at least three rete ridges beyond the dermal component. 

*Note on Atypia:* Grading of atypia is highly variable among observers. Atypia is often focal and localized to the periphery (the shoulder region). High-grade atypia extending throughout the lesion can make it exceedingly difficult to distinguish from melanoma.

#### Histological Variants and Biomarkers
| Variant / Marker | Description / Significance |
| :--- | :--- |
| **SPARK nevus** | A lesion with the architecture of a dysplastic nevus but the cytologic features of a [[Spitz nevus]] (Spitz/Clark). |
| **Survivin** | A protein marker present in 85.2% of dysplastic nevi. |
| **Minichromosome maintenance protein** | Nuclear expression is low in banal nevi (~1%), intermediate in dysplastic nevi (~6%), and highest in cutaneous melanomas (~50%). |

> **Mnemonic for NIH Histologic Criteria of Dysplastic Nevi:**
> **B**ad **S**kin **L**ooks **C**oncerning
> *   **B**asilar melanocytic hyperplasia
> *   **S**pindle/epithelioid melanocytes in bridging nests
> *   **L**amellar and concentric dermal fibrosis
> *   **C**ytologic atypia

> [!warning] Diagram Alert
> Histopathology slide illustration of a dysplastic nevus highlighting the "shoulder phenomenon", elongated rete ridges, and lamellar fibroplasia

### Management and Biopsy Technique
The routine prophylactic excision of all atypical nevi is not recommended. Excision should be strictly limited to individual lesions that are suspicious for melanoma. 

*   **Preferred Biopsy Technique:** A broad saucerization biopsy extending 0.5–2 mm beyond the clinically evident border is the most appropriate technique.
*   **Why avoid narrow excisions?** Narrow excisional biopsies often fail to remove the subclinical junctional component (the "shoulder"). This leaves atypical cells at the margin, leading to recurrent lesions (pseudomelanoma) that clinically and histologically mimic melanoma and confound future diagnoses. 
*   **Positive Margins:** If a biopsy returns with a positive lateral margin and significant atypia, re-excision (often via wider saucerization) is indicated. For lesions with low-grade atypia extending to a lateral margin, clinical observation is a reasonable approach as the risk of recurrence is low.

### Patient Surveillance and Follow-up
Strict follow-up and patient education are the cornerstones of managing patients with dysplastic nevi.

*   **Surveillance Modalities:** Baseline dermatologic photography and digital epiluminescence microscopic surveillance are highly valuable for detecting new or changing lesions.
*   **Follow-up Interval:** For patients with dysplastic nevi and a positive personal or family history of malignant melanoma, physician examination every 3 to 6 months is recommended. For sporadic cases without a strong family history, annual exams are typically prudent.
*   **Patient Education:** Instruct patients on strict sun avoidance, regular sunscreen application, and routine self-examinations.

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
