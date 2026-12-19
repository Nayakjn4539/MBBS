---
status: pending
tags: []
subject: Pathology
topic: Bones, Joints, Soft Tissue Tumours
up: 988
---

# Rhabdomyosarcoma

Rhabdomyosarcoma is a highly malignant soft tissue sarcoma originating from primitive skeletal muscle cells known as rhabdomyoblasts. It represents the most common malignant soft tissue tumour in children and young adults.

### Classification and Subtypes
Depending upon the growth pattern and histology, rhabdomyosarcoma is broadly classified into four main subtypes: [[Embryonal rhabdomyosarcoma]], Botryoid rhabdomyosarcoma (a variant of embryonal), Alveolar rhabdomyosarcoma, and Pleomorphic rhabdomyosarcoma.

> [!warning] Diagram Alert
> table or flowchart showing classification and common sites of rhabdomyosarcoma subtypes

| Subtype | Target Age Group | Common Anatomic Sites | Key Histologic Features |
| :--- | :--- | :--- | :--- |
| **Embryonal rhabdomyosarcoma** | Children (usually < 10 years) | Head and neck, orbit, genitourinary tract | Sheets of primitive round and spindled cells in a myxoid stroma. |
| **Botryoid rhabdomyosarcoma** | Young children (especially young girls) | Mucosal-lined hollow organs (e.g., vagina, urinary bladder, biliary tract, middle ear) | Grossly resembles a bunch of grapes; microscopically features a dense subepithelial tumour layer called the Cambium layer. |
| **Alveolar rhabdomyosarcoma** | Early to middle adolescence | Deep musculature of extremities | Tumour cells separated by fibrous septa forming spaces that resemble pulmonary alveoli. |
| **Pleomorphic rhabdomyosarcoma** | Older adults (> 40 years) | Deep soft tissues of extremities (especially lower limbs) | Highly anaplastic, bizarre tumour giant cells; rare cross-striations. |

*Table data supported by sources.*

### Pathological Features

#### Gross Morphology
* The tumour generally forms a well-circumscribed, soft, and fleshy mass.
* The cut surface is typically grey-white to whitish, often containing extensive areas of haemorrhage and necrosis. 
* The **botryoid variant** specifically projects into mucosal cavities as a polypoid, gelatinous mass resembling a cluster of grapes.

#### Microscopic Morphology
The hallmark of diagnosis for all variants is the identification of the rhabdomyoblast, which may be present in varying stages of differentiation. 
* **Cellular Shapes:** The rhabdomyoblasts display considerable pleomorphism. They can appear as small round cells, but frequently exhibit highly characteristic shapes such as **racquet shape**, **tadpole appearance**, large **strap cells**, and **ribbon shapes** containing several nuclei in a row.
* **Cytoplasm:** The cells possess abundant, granular, and eosinophilic cytoplasm. 
* **Cross-striations:** In well-differentiated cells, characteristic skeletal muscle cross-striations can be seen. Conventionally, these are best demonstrated using a special stain called phosphotungstic acid-haematoxylin stain (PTAH). 

> [!warning] Diagram Alert
> morphological variants of rhabdomyoblasts showing tadpole, strap, and racquet shapes

### Special Stains and Immunohistochemistry (IHC)
While routine H&E and phosphotungstic acid-haematoxylin stain are helpful, immunohistochemical markers are critical for confirming the skeletal muscle origin of the poorly differentiated tumour cells. 

The tumour cells characteristically express:
*   Desmin
*   Myogenin
*   MyoD1
*   [[Actin]] (muscle-specific)
*   [[Myoglobin]]
*   [[Clinical Aspects of Neoplasia|Vimentin]]

> **Mnemonic for Skeletal Muscle IHC Markers in Rhabdomyosarcoma:** 
> Remember the phrase **"MAD Muscle"**!
> * **M** - Myogenin / MyoD1 / Myoglobin
> * **A** - Actin
> * **D** - Desmin
> * **Muscle** - Highlights the skeletal muscle origin of the tumour.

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
