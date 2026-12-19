---
status: pending
tags: []
subject: Dermatology
topic: Dermal Tumors
up: 266
---

# Granular Cell Tumor

**Overview and Epidemiology**
* Typically presents in adult patients in their third to fifth decades of life.
* Exhibits a strong demographic predilection: approximately two-thirds of affected patients are women, and two-thirds are black patients.
* In most instances, it represents a slow-growing, benign dermal neoplasm derived from neural tissue.

**Clinical Presentation**
* **Morphology:** Usually presents as a well-circumscribed, solitary, firm nodule ranging from 5 mm to 30 mm in diameter.
* **Color:** Flesh-tinted or brownish-red, which varies based on its proximity to the skin surface.
* **Surface Characteristics:** Frequently rough or verrucous, which clinically correlates with the underlying pseudoepitheliomatous hyperplasia.
* **Associated Conditions:** Multiple granular cell tumors may be seen in association with phakomatosis spilorosa (a condition involving a nevus spilus and a pale-pink vascular spot).

**Anatomic Distribution**
The location of these tumors is broadly divided into thirds:
* One-third occur on the [[tongue]].
* One-third involve the skin (with almost half of all cutaneous cases found on the head or neck).
* One-third occur within internal organs.

**Histopathology**
A skin biopsy provides a highly distinctive microscopic picture:
* **Epidermal Changes:** Pseudoepitheliomatous hyperplasia is a classic and regular feature that overlies the tumor. This reactive change can sometimes lead to a misdiagnosis of [[squamous cell carcinoma]].
* **Cellular Features:** The cells are large, pale, and irregularly polygonal with poorly defined cellular membranes.
* **Cytoplasm:** Contains a coarsely granular cytoplasm characterized by scattered giant lysosomal granules.
* **Nuclear Features:** Some cells may be multinucleated or display small pyknotic or eosinophilic inclusions and vacuoles.
* **Architectural Arrangement:** Tumor cells form in cords, sheets, irregular alveolar masses, or an organoid pattern.
* **Variants:** Hybrid forms that overlap histologically with a perineurioma have also been observed.

> [!warning] Diagram Alert
> Histologic section of a Granular Cell Tumor demonstrating large polygonal cells with granular cytoplasm and prominent overlying pseudoepitheliomatous hyperplasia

**Immunohistochemistry**
Immunostaining confirms the neural derivation of the tumor. 

| Positive Marker | Diagnostic Utility / Cellular Target |
| :--- | :--- |
| [[Tumour Markers\|S-100]] | Classical marker for neural crest and Schwann cell origin |
| Neuron-specific enolase | Supports neural tissue derivation |
| [[Clinical Aspects of Neoplasia\|Vimentin]] | General mesenchymal marker |
| Myelin protein | Supports peripheral nerve sheath differentiation |
| p75 nerve growth factor | Highlights neural crest derivation |
| Calretinin | Positive in neural and mesothelial cells |
| PGP9.5 | Neuroendocrine tissue marker |
| NKI/C3 | Melanoma and neuroendocrine-associated marker |

*Mnemonic for common neural/mesenchymal IHC markers in Granular Cell Tumors:* 
**V-M-E-N-S** (**V**imentin, **M**yelin protein, **E**nolase (neuron-specific), **N**erve growth factor p75, **S**-100)

**Malignancy and Prognosis**
* Most tumors are completely benign and do not recur once fully excised.
* **Malignant variants:** Exceedingly rare but do exist. Malignant granular cell tumors typically exhibit an infiltrative growth pattern and perineural extension.
* **Recurrence:** Local or multicentric recurrence can sometimes make it challenging to determine if the lesion is harboring malignant potential.

**Management**
* **Surgical Excision:** Complete surgical excision is the recommended standard of care. It helps firmly distinguish benign lesions from potentially malignant counterparts.
* **Mohs Micrographic Surgery:** Highly beneficial and often indicated to ensure complete excision and clear margins, particularly due to the infiltrative nature and perineural extension occasionally seen in malignant subtypes.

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
