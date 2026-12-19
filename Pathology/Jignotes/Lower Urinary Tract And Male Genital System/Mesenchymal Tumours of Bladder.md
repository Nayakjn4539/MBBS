---
status: pending
tags: []
subject: Pathology
topic: Lower Urinary Tract And Male Genital System
up: 747
---
# Mesenchymal Tumours of Bladder

*Please note: The provided sources primarily discuss Epithelial Tumours of the [[Urinary Bladder]] (such as Transitional Cell Carcinoma, [[Squamous Cell Carcinoma]], and [[Adenocarcinoma]]), which account for the vast majority of lower urinary tract malignancies. Specific details regarding the precise presentation of **Mesenchymal Tumours of the Bladder** are not fully detailed in the given sources. The following comprehensive notes are derived from the general pathology principles of mesenchymal tumours found in the sources (such as leiomyoma and rhabdomyosarcoma) and external medical knowledge. You may want to independently verify the information that is not directly sourced.*

### Overview of Bladder Tumours
*   **Incidence:** Approximately 90% of malignant tumours of the Lower Urinary Tract occur in the Urinary Bladder.
*   **Epithelial vs. Mesenchymal:** The vast majority of urinary bladder tumours are epithelial in origin (urothelial, squamous, or glandular). Mesenchymal Tumours (arising from connective tissue, smooth muscle, and blood vessels) are exceedingly rare in this location. 

> [!warning] Diagram Alert
> Flowchart classifying Bladder Tumours into Epithelial (95%) and Mesenchymal (Rare), further dividing Mesenchymal into Benign and Malignant variants

---

### Benign Mesenchymal Tumours
Benign mesenchymal neoplasms of the bladder are rare. They are typically unencapsulated and usually present as incidental findings or with mild obstructive symptoms and hematuria.

#### 1. [[Leiomyoma]]
*   **Origin:** Arises from the Smooth Muscle Cells of the Detrusor Muscle.
*   **Gross Morphology:** Well-circumscribed, solid, firm nodular masses. The cut surface classically shows a characteristic whorled appearance.
*   **Microscopy:** 
    * Composed of intersecting fascicles of uniform, spindle-shaped Smooth Muscle Cells.
    * Nuclei are typically blunt-ended (cigar-shaped).
    * Benign features: Little to no mitotic activity, absent tumour necrosis, and no nuclear atypia. 
    * Secondary degenerative changes like Hyaline Change may be present.

#### 2. Other Rare Benign Tumours
*   **Haemangioma:** Benign tumour of blood vessels. The cavernous type features large, dilated vascular spaces filled with blood, lined by flattened Endothelial Cells, and separated by scant connective tissue stroma.
*   **Neurofibroma:** Benign nerve sheath tumour, which may occur in the bladder as part of systemic [[Neurofibromatosis Type 1]].

---

### Malignant Mesenchymal Tumours (Sarcomas)
Bladder sarcomas are rare, locally invasive, and highly aggressive. They differ significantly based on the age group affected.

#### 1. [[Embryonal Rhabdomyosarcoma]] (Sarcoma Botryoides)
*   **Epidemiology:** This is one of the most common malignant mesenchymal tumours in the lower urinary tract of infants and children.
*   **Origin:** Derived from primitive skeletal muscle cells (rhabdomyoblasts).
*   **Gross Morphology:** Highly characteristic appearance. It grows as a soft, fleshy, polypoid, or grape-like mass (botryoid translates to "grape-like") protruding into the bladder lumen.
*   **Microscopy:** 
    * The lesion is highly cellular and mitotically active.
    * Composed of highly anaplastic cells with bizarre appearances.
    * Classic cellular shapes include **racquet shape**, **tadpole appearance**, large **strap cells**, and ribbon shapes containing several nuclei in a row.
    * Often shows a dense subepithelial condensation of tumour cells known as the *cambium layer* (external knowledge).
*   **Special Stains & Immunohistochemistry:** 
    * Cross-striations within the cells can be demonstrated using the PTAH Stain.
    * Immunohistochemically positive for muscle markers: Myogenin, Myo-D1, Desmin, [[Actin]], and [[Myoglobin]].

> **Mnemonic for Rhabdomyosarcoma IHC Markers:** 
> **M**y **M**uscles **D**emand **A**ction 
> (**M**yogenin / **M**yo-D1, **M**yoglobin, **D**esmin, **A**ctin)

#### 2. [[Leiomyosarcoma]]
*   **Epidemiology:** The most common sarcoma of the urinary bladder in adult patients.
*   **Origin:** Malignant transformation of the smooth muscle (detrusor muscle) of the bladder wall.
*   **Gross Morphology:** Bulky, fleshy, and infiltrative mass. Often shows central areas of haemorrhage and tumour necrosis.
*   **Microscopy:** 
    * Spindle-shaped cells displaying marked cytological atypia and pleomorphism.
    * Increased and atypical mitotic figures (usually defined as >10 mitoses per 10 high-power fields).
    * Presence of extensive coagulative tumour necrosis.
*   **Prognosis:** Aggressive with a high rate of recurrence and distant metastasis to the lungs.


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
