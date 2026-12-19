---
status: pending
tags: []
subject: Dermatology
topic: Malignant Melanocytic Tumors
up: 288
---

# Desmoplastic Melanoma

### Epidemiology and Clinical Presentation

Desmoplastic melanoma is a unique and often deceptive variant of [[malignant melanoma]] that typically arises on the head or neck of older men. 

*   **Precursor Lesions:** It frequently develops within a subtle lentigo maligna or, less commonly on the digits, in association with a subtle acral-lentiginous melanoma.
*   **Morphology:** The lesion may present as a papule, a firm plaque, or an inconspicuous area of induration.
*   **Color:** Approximately one-third of cases present purely as an amelanotic, palpable dermal irregularity, making clinical detection challenging. 

> [!warning] Diagram Alert
> Clinical photograph showing an amelanotic, firm, indurated plaque on the sun-damaged scalp or neck of an elderly male, alongside a comparative image of its subtle lentigo maligna precursor

### Histopathology

The microscopic features of desmoplastic melanoma define its aggressive local behavior and provide essential clues for the dermatopathologist:
*   **Cellular Architecture:** The biopsy characteristically demonstrates a spindle cell proliferation embedded within a dense fibrous stroma.
*   **Cytology:** Cytologic atypia is highly variable.
*   **Neurotropism:** These lesions are classically neurotropic, demonstrating extensive tracking and growth along the perineurium well beyond the bulk of the main tumor.
*   **Inflammatory Infiltrate:** The presence of nodular lymphoid aggregates is frequently observed and serves as an important diagnostic clue. 

> [!warning] Diagram Alert
> High-power photomicrograph illustrating a spindle cell proliferation in a dense fibrous stroma, with prominent perineural invasion and characteristic nodular lymphoid aggregates

### Immunohistochemistry (IHC)

Because desmoplastic melanoma often lacks pigment and classic melanocytic features, immunohistochemical staining is paramount for definitive diagnosis.

> **Mnemonic:** 
> To remember the staining profile for **D**esmoplastic **M**elanoma, think of "**S.S. D.M.**"
> **S**-100 and **S**OX-10 are positive, while **D**ark **M**arkers (melanosomal markers like HMB-45 and Mart-1) are negative!

| Marker | Result in Desmoplastic Melanoma | Significance / Note |
| :--- | :--- | :--- |
| **[[Tumour Markers\|S-100 protein]]** | Positive | One of the most reliable stains for this tumor. |
| **SOX-10** | Positive | Highly reliable neural crest/melanocytic marker. |
| **HMB-45** | Negative | Usually negative, distinguishing it from conventional melanomas. |
| **Mart-1** | Negative | Usually negative. |
| **p16** | Negative | Helps differentiate from desmoplastic Spitz nevi, which are moderately to strongly positive for p16. |

### Differential Diagnosis

Because of its firm, fibrotic nature and frequent lack of pigmentation, desmoplastic melanoma is often misdiagnosed. It must be carefully distinguished from both benign and malignant sclerosing skin lesions:
*   Morpheic basal cell carcinoma
*   [[Microcystic adnexal carcinoma]]
*   Desmoplastic trichoepithelioma
*   Benign [[Secondary Skin Lesions#Scar|scar]] tissue
*   Desmoplastic Spitz nevus

### Prognosis and Staging

The biological behavior of desmoplastic melanoma is heavily influenced by its depth and its histological purity.
*   **Depth:** At the time of diagnosis, these tumors are often deeply invasive, with a mean Breslow depth of 4.0 mm and a median depth of 2.8 mm. 
*   **Nodal Involvement:** Published data indicate that up to 12% of patients will have at least one positive sentinel lymph node.
*   **Pure vs. Hybrid:** It is critical to classify the tumor appropriately. "Pure" desmoplastic melanomas have a low risk of metastasis. In contrast, "hybrid" tumors (which possess both desmoplastic and conventional melanoma components) carry a much greater risk of metastasis and are more likely to be the ones exhibiting positive sentinel lymph nodes.

### Management

*   **Surgical Excision:** Complete surgical extirpation is the gold standard of treatment.
*   **Tissue-Sparing Techniques:** [[Mohs micrographic surgery]] may be considered as a valuable tissue-sparing technique and is particularly helpful in the management of this tumor, especially when significant neurotropism is present.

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
