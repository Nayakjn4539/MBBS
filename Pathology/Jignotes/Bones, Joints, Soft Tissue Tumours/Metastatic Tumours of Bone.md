---
status: pending
tags: []
subject: Pathology
topic: Bones, Joints, Soft Tissue Tumours
up: 969
---

# Metastatic Tumours of Bone

### Incidence and General Features
* Metastatic bone tumours are significantly more frequent than primary bone tumours.
* The skeleton is the third most common site for metastatic deposits, exceeded in frequency only by the [[Anantomical development of lungs|lungs]] and liver.
* Carcinomas predominate vastly over sarcomas when metastasising to the bone.

### Pathogenesis and Route of Spread
* Most skeletal metastases are derived via haematogenous spread.
* Tumours arising in close proximity to the vertebral column (e.g., [[Thyroid Carcinomas|thyroid carcinoma]] and prostatic carcinoma) classically embolise through the paravertebral venous plexus.
* The vertebra is the most common osseous site involved by [[metastasis]].

> [!warning] Diagram Alert
> flowchart showing the haematogenous spread of tumour emboli from primary organs like breast and prostate through the paravertebral venous plexus to the axial skeleton

### Primary Sources of Bone Metastasis
Metastatic tumours in the bone usually recapitulate the [[Aneurysmal Bone Cyst#Histology|histology]] of the primary tumour.

#### 1. Carcinomas (Most Common)
* [[Breast carcinoma]]
* Prostatic carcinoma
* [[Lung carcinoma]]
* Kidney carcinoma
* Stomach carcinoma
* Thyroid carcinoma
* Cervical carcinoma
* Urinary bladder carcinoma
* [[Malignant melanoma]]
* [[Neuroblastoma]] (especially in children)

> **Mnemonic for common carcinomas metastasising to bone:**
> **BLT** with a **K**osher **P**ickle
> **B**reast, **L**ung, **T**hyroid, **K**idney, **P**rostate

#### 2. Sarcomas (Less Common)
* [[Embryonal rhabdomyosarcoma]] and alveolar rhabdomyosarcoma
* [[Ewing's sarcoma]]
* [[Osteosarcoma]]

### Radiological and Pathological Types
Depending on the interaction between the tumour cells and the bone microenvironment, metastatic lesions are classified into two major morphological types:

| Feature | Osteolytic Metastasis | Osteoblastic Metastasis |
| :--- | :--- | :--- |
| **Definition** | Bone destruction resulting in radiolucent lesions or punched-out lesions | New bone formation resulting in radiodense lesions or sclerotic lesions |
| **Classic Primary Sources** | Kidney carcinoma, lung carcinoma, gastrointestinal tract carcinomas, malignant melanoma | Prostatic carcinoma, breast carcinoma, carcinoid tumour, |
| **Mechanism** | Release of factors stimulating osteoclast activity causing [[bone resorption]] | Release of factors stimulating osteoblast activity |

### Clinical Features and Complications
* **Bone pain:** Often the presenting symptom, caused by stretching of the periosteum or microfractures.
* **Pathologic fractures:** Extremely common, particularly associated with osteolytic metastasis which severely weakens the cortical bone.
* **Hypercalcaemia:** Released into the bloodstream secondary to massive bone destruction in osteolytic metastasis.

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
