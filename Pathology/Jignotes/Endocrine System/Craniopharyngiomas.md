---
status: pending
tags: []
subject: Pathology
topic: Endocrine System
up: 857
---

# Craniopharyngiomas


### Origin and Pathogenesis
*   A [[Pituitary Gland#Craniopharyngioma|craniopharyngioma]] is a [[benign tumour]] that arises from the epithelial remnants of Rathke's pouch.
*   It is most commonly observed in children and young adults.

### Clinical Features
The clinical manifestations are primarily due to the mass effect of this growing supratentorial mass. 
*   **Visual Defects:** The tumor frequently compresses the [[optic chiasm]], classically leading to [[Optic Chiasm#Bitemporal Hemianopsia|bitemporal hemianopsia]].
*   **Endocrine Dysfunction:** Compression of the normal pituitary tissue can result in varying degrees of [[Hypopituitarism]].

### Radiological Findings
*   Imaging studies commonly display prominent calcifications within the mass, which are derived from "tooth-like" tissue inherent to the tumor's origin.

### Morphology
**Gross Examination:**
*   The tumor forms an encapsulated, reddish-grey mass.
*   It is typically cystic in nature.
*   Despite being benign, it is often firmly adherent to surrounding structures.

**Microscopic Examination:**
*   Histologically, a craniopharyngioma closely resembles an ameloblastoma of the jaw.
*   Two distinct histologic hallmarks are observed:
    1.  Cysts lined by stratified squamous epithelium, which contain a collection of loose stellate cells in the center.
    2.  Presence of solid ameloblastous areas.

> [!warning] Diagram Alert
> anatomical illustration of the brain showing a supratentorial craniopharyngioma originating from Rathke's pouch above the pituitary gland and compressing the optic chiasm

### Prognosis and Clinical Course
*   Although histologically classified as a benign tumour, it compresses and invades adjacent structures extensively.
*   Because of this local invasiveness and adherence, complete removal is difficult, and the tumor tends to recur after surgical resection.

### High-Yield Exam Summary Table

| Feature | Characteristic Finding |
| :--- | :--- |
| **Cell of Origin** | Epithelial remnants of Rathke's pouch |
| **Target Demographic** | Children and young adults |
| **Key Symptoms** | Bitemporal hemianopsia, Hypopituitarism |
| **Radiology** | Supratentorial mass with calcifications |
| **Microscopy** | Resembles ameloblastoma; stratified squamous epithelium with loose stellate cells |
| **Behavior** | Benign but locally aggressive with high recurrence rate |

### Mnemonic
To easily remember the high-yield features of Craniopharyngioma, remember the word **RATHKE**:
*   **R** - **R**emnants of Rathke's pouch
*   **A** - **A**meloblastoma-like histology
*   **T** - **T**ooth-like calcifications on imaging
*   **H** - **H**emianopsia (Bitemporal hemianopsia)
*   **K** - **K**ids and young adults
*   **E** - **E**ndocrine dysfunction (Hypopituitarism) and **E**xtensive invasion of local structures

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
