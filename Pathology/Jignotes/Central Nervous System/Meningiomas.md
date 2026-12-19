---
status: pending
tags: []
subject: Pathology
topic: Central Nervous System
up: 1074
---

# Meningiomas

### Overview and Pathogenesis
A [[meningioma]] is a benign tumor originating from arachnoid cells, specifically the cap cell layer of the arachnoid. It is the most common benign CNS tumor in adults. 

*   **Age and Gender:** It is most frequently found in the 2nd to 6th decades of life. There is a significant female preponderance because these tumors are hormone dependent; they are rare in children.
*   **Genetics:** The most common molecular abnormality is the loss of chromosome 22 (involving deletions in the region 22q12). While mostly solitary, meningiomas have an increased frequency and occur as multiple lesions in patients with [[neurofibromatosis type 2]].

### Clinical Features
*   The primary clinical presentation is often [[seizures]] due to irritation of the adjacent brain tissue. 
*   Depending on the anatomical location, it may produce focal neurological deficits by exerting a mass effect. Importantly, the tumor compresses the underlying cerebral cortex but classically does not invade it.

### Anatomic Locations
Meningiomas predominantly arise in the front half of the head. 
*   **Common sites:** Superior sagittal sinus, lateral cerebral convexities, midline along the falx cerebri, sphenoid ridge, tuberculum sellae, and olfactory grooves.
*   **Less frequent sites:** Within the cerebral ventricles, foramen magnum, cerebellopontine angle, and the spinal cord.

### Gross Pathology
> [!warning] Diagram Alert
> Gross and cross-sectional illustration of a meningioma showing its broad-based attachment to the dura, the indentation of the underlying cerebral cortex without direct parenchymal invasion, and the focal reactive thickening of the overlying skull bone.

*   Appears as a well-circumscribed, well-demarcated, solid, spherical or hemispherical mass (ranging from 1-10 cm in diameter). 
*   It is firmly attached to the dura mater and buries itself in a cup-like bed on the surface of the brain, causing distinct indentation without actual invasion into the cerebrum.
*   The cut surface is typically firm, fibrous, and shows a distinctive whorled appearance. 
*   The adjacent overlying bone frequently displays hyperostosis (reactive bone thickening). 
*   Less commonly, it may display foci of calcification, ossification, cysts, necrosis, and haemorrhage.

### Microscopic Pathology
The classic microscopic hallmark of a meningioma is the arrangement of polygonal meningothelial cells into a tight **whorled pattern**. This architecture is frequently accompanied by psammoma bodies, which are concentric, lamellated foci of dystrophic calcification formed from the calcification of the central core of these whorls. 

> **Mnemonic: PSaMMoma Bodies** are commonly seen in:
> *   **P**apillary carcinoma of thyroid
> *   **S**erous cystadenocarcinoma of ovary
> *   **M**eningioma
> *   **M**esothelioma (Malignant)

#### Histological Subtypes
Meningiomas are classified into five major morphological subtypes, forming a spectrum of cellular appearances:

| Subtype | Microscopic Characteristics |
| :--- | :--- |
| **Meningotheliomatous meningioma** | Also known as the syncytial type; resembles normal arachnoid cap cells. Composed of solid masses of polygonal cells with poorly defined cell membranes (giving a syncytial appearance), round/oval central nuclei, and abundant, finely granular cytoplasm. |
| **Fibrous meningioma** | Also called fibroblastic type; composed of spindle-shaped cells forming parallel or interlacing bundles. |
| **Transitional meningioma** | A mixed pattern combining both syncytial and fibroblastic features. Displays a conspicuous whorled pattern of tumor cells, often surrounding central capillaries. Contains abundant psammoma bodies. |
| **Angioblastic meningioma** | Features a highly vascular structure resembling haemangioblastoma or haemangiopericytoma. Known for a notably high rate of local recurrences. |
| **Anaplastic meningioma** | The malignant variant (WHO Grade III/IV). Displays overt features of anaplasia and breaks the rule of benignity by directly invading the underlying brain or spinal cord. Associated with extraneural metastases, primarily to the lungs. |

#### Criteria for Malignant Change (Anaplastic Meningioma)
While the vast majority of meningiomas are benign, certain aggressive histological features indicate a transition to an anaplastic (Grade III/IV) state:
1.  Direct infiltration of the underlying brain mimicking a high-grade sarcoma.
2.  Abundant mitoses (>20 mitoses/10 High Power Fields).
3.  Multifocal microscopic foci of necrosis.
4.  Prominent nucleoli and the presence of small cells.
5.  Loss of normal architecture.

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
