---
status: pending
tags: []
subject: Dermatology
topic: Melanocytic Nevi
up: 281
---

# Nevus of Ota

### Definition and Etiology
*   Nevus of Ota is a condition characterized by [[dermal melanocytosis]], which represents a benign proliferation of melanocytes within the dermis.
*   It is caused by the presence of spindle-shaped nevus cells localized in the upper face.
*   The condition is usually present at birth or appears during infancy.

### Clinical Features
*   **Morphology**: The lesion typically presents as a unilateral, flat, grey-brown patch or macular pigmentation.
    *   It consists of two main color components: a more prominent slate grey hyperpigmentation (caused by the deep dermal melanocytes) and a brownish epidermal pigmentation.
*   **Distribution**: The pigmentation characteristically follows the distribution of the maxillary division of the [[trigeminal nerve]].
*   **Ocular Involvement**: Pigmentation of the [[sclera]] (often slate gray) and conjunctiva (often brown) is a frequent and characteristic finding. The face and sclera are involved together in a significant proportion of patients.

> [!warning] Diagram Alert
> A patient's face showing unilateral slate-gray macular hyperpigmentation along the maxillary nerve distribution, accompanied by gray pigmentation on the sclera of the ipsilateral eye

### Histopathology
*   Microscopic examination reveals the presence of melanocytes situated abnormally within the dermis.

### Differential Diagnosis
*   Because of its large, flat, grey-brown appearance, Nevus of Ota can sometimes be clinically confused with simple bruising.
*   It must also be distinguished from other forms of dermal melanocytosis, such as Mongolian spots and the Nevus of Ito (which involves the lower face, neck, and shoulder region).

### Treatment and Management
*   If treatment is desired for cosmetic reasons, the lesions can be effectively managed using laser therapy.
*   Successful clearance or improvement has been reported utilizing various Q-switched laser modalities, including:
    *   Q-switched alexandrite laser (755-nm).
    *   Q-switched Nd:YAG laser (1064-nm and 532-nm).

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
