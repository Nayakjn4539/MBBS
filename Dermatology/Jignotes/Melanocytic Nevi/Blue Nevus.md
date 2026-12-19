---
status: pending
tags: []
subject: Dermatology
topic: Melanocytic Nevi
up: 278
---
# Blue Nevus

Blue nevi present as well-defined, steel-blue to blue-black papules or nodules. They can occur as isolated, spontaneous lesions or as a combined nevus (e.g., combined with a banal nevus or a [[Spitz nevus]]). 

#### General Histopathologic Features
*   **Silhouette:** Demonstrates a bulbous fingerlike or wedge-shaped protrusion extending into the dermis.
*   **Cellular Distribution:** Shows minimal maturation and characteristically lacks the dispersion of melanocytes in the deep portion of the lesion. 
*   **Stroma:** Almost all variants (except epithelioid blue nevi and some cellular blue nevi) are associated with a dense sclerotic stroma.
*   **Benign Diagnostic Criteria:** Benign variants are confirmed by a low mitotic rate, absence of [[Tissue Necrosis|necrosis]], a low Ki-67 positive proliferative fraction, and uniform HMB-45 labeling.

> [!warning] Diagram Alert
> Histological cross-section of a common blue nevus showing wedge-shaped dermal proliferation of dendritic melanocytes and melanophages embedded in a dense sclerotic stroma

---

### Subtypes of Blue Nevi

| Subtype | Clinical Presentation | Common Locations | Histopathologic Features |
| :--- | :--- | :--- | :--- |
| **Common blue nevus** *(Nevus of Jadassohn-Tiche / Nevus ceruleus)* | Steel-blue papule or nodule (usually 2–10 mm). Begins in early life; some are large and congenital. | Dorsal hands, feet, and face. | Composed of dendritic dermal melanocytes and deeply pigmented melanophages. Prominent sclerotic stroma. |
| **Cellular blue nevus** | Large, firm, blue or blue-black nodule. Predominantly affects women (2.5:1 ratio), average age 40. May invade underlying structures (e.g., the skull in scalp lesions). | Buttock and sacrococcygeal region; occasionally on the eyelids. | Deeply pigmented melanophages with islands of cells displaying large, fusiform vesicular nuclei, prominent nucleoli, and abundant pale cytoplasm. Cellular islands contain little to no pigment or stroma. |
| **Epithelioid blue nevus** | Poorly circumscribed, heavily pigmented lesions. Can occur sporadically or as a hallmark of Carney complex. | Extremities, trunk, head, neck, and occasionally genital mucosa. | Large polygonal and epithelioid melanocytes laden with melanin, admixed with dendritic melanocytes and melanophages. Lacks a sclerotic stroma. |
| **Malignant blue nevus** | A [[melanoma]] arising within a pre-existing blue nevus (usually cellular) or developing *de novo* resembling a cellular blue nevus. | Variable. | Shows an abrupt transition between benign nevus and melanoma. Features sheet-like growth, mitoses, necrosis, and nuclear atypia. |

#### *Special Variants and Associations*
*   **Ancient blue nevus:** A variant of cellular blue nevus displaying degenerative changes such as edematous stromal areas and hyaline changes in vessels. Cytologic atypia may be present, but mitotic figures are distinctly absent. 
*   **Carney complex:** An inherited condition linked to epithelioid blue nevi. It is characterized by myxomas, spotty skin pigmentation, and endocrine overactivity. Over 50% of patients harbor mutations in the PRKAR1A gene. Some experts classify the epithelioid blue nevus in this setting as a pigmented epithelioid melanocytoma (considered a borderline malignancy or low-grade melanoma). 

> **Mnemonic for Blue Nevi Associations:**
> *   **C**ellular **B**lue = **S**acrococcygeal (**CBS** - Cellular Blue favors the sacrum/buttock)
> *   **C**arney complex = **E**pithelioid (**CE** - Carney/Epithelioid)

---

### Management and Treatment

*   **Surgical:** Excision is the mainstay of treatment for all typical blue nevi when removal is desired or indicated.
*   **Laser Therapy:** The Q-switched ruby laser has been reported to yield successful cosmetic results.
*   **Malignant Variants:** Treatment for a malignant blue nevus follows the protocols for [[malignant melanoma]]. Intratumoral therapy using interferon beta has also been utilized in these cases. 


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
