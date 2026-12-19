---
status: pending
tags: []
subject: Pathology
topic: Skin
up: 911
---

# Seborrheic Keratosis

Seborrheic keratosis is a very common benign epidermal tumour that occurs most frequently in middle-aged and older adults. 

#### Clinical Features
*   **Location:** Lesions are most commonly found on the trunk, extremities, head, and neck. They frequently occur on the face.
*   **Number:** Patients may present with only a single solitary lesion, but more often, they present with multiple lesions.
*   **Gross Appearance:** The lesions appear as sharply demarcated, brownish, smooth-surfaced elevated papules or plaques measuring a few millimeters in diameter.

#### Pathogenesis and Clinical Associations
The development of a seborrheic keratosis is driven by specific genetic and systemic factors:

*   **Genetic Mutations:** The primary driver in the pathogenesis is the presence of activating mutations in the fibroblast growth factor receptor 3 (FGFR3) gene.
*   **Sign of Leser-Trélat:** The sudden explosive onset of multiple seborrheic keratosis lesions may be part of a [[paraneoplastic syndrome]] known as the sign of Leser-Trélat. 
    *   This sign is strongly associated with underlying internal malignancies, most notably gastric carcinoma. 
    *   The underlying mechanism involves the internal malignancy producing excess growth factors that systemically stimulate epidermal proliferation.

#### Histopathology
The microscopic diagnosis of seborrheic keratosis relies on classical architectural and cytological features:

*   **Tumour Architecture:** The pathognomonic feature is a sharply demarcated exophytic tumour that appears to "sit" on the skin.
*   **Flat Base:** The lower border of the elevated lesion forms a straight horizontal line drawn from the normal [[epidermis]] at one end of the tumour to the normal epidermis at the other end. The basement membrane remains intact.
*   **Epidermal Changes:** Similar to a squamous cell papilloma, the lesion exhibits the following classic triad:
    1.  **Hyperkeratosis:** Thickening of the stratum corneum.
    2.  **Acanthosis:** Thickening and hyperplasia of the stratum malpighii (stratum spinosum).
    3.  **Papillomatosis:** Exaggerated upward undulating folds of the dermal papillae.

> [!warning] Diagram Alert
> microscopic features of seborrheic keratosis showing an exophytic tumour with a flat base, hyperkeratosis, acanthosis, and papillomatosis

#### Summary Table: Seborrheic Keratosis

| Feature | Description |
| :--- | :--- |
| **Nature of Lesion** | Benign epidermal tumour |
| **Target Demographic** | Middle-aged and older adults |
| **Common Sites** | Trunk, face, neck, extremities |
| **Genetic Marker** | Activating mutations in FGFR3 |
| **Paraneoplastic Link** | Sign of Leser-Trélat (often linked to gastric carcinoma) |
| **Microscopic Hallmark** | Exophytic tumour with a flat horizontal base, hyperkeratosis, acanthosis, and papillomatosis |

> **Mnemonic for Seborrheic Keratosis:**
> Remember the acronym **"SEB'S FGFR3"**
> *   **S**harply demarcated / **S**mooth-surfaced
> *   **E**xophytic tumour with flat base / **E**lderly patients
> *   **B**rownish lesions
> *   **S**ign of Leser-Trélat (sudden multiple lesions)
> *   **F**ace and trunk locations
> *   **G**astric carcinoma association (Leser-Trélat)
> *   **F**ibroblast **R**eceptor **3** mutation (**FGFR3**)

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
