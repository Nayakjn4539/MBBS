---
status: pending
tags: []
subject: Pathology
topic: Skin
up: 920
---

# Dermatofibrosarcoma Protuberans

### Dermatofibrosarcoma Protuberans (DFSP)

#### Overview
Dermatofibrosarcoma protuberans is a neoplastic skin lesion that originates from the tissue elements of the dermis. It represents a category of dermal tumours that arise from the transformation of native connective tissues into neoplastic growths.

#### Microscopic Features (Histopathology)
The diagnosis of dermatofibrosarcoma protuberans relies heavily on its distinctive architectural and cytological characteristics under the microscope. 

*   **Architectural Pattern:** The hallmark of this tumour is the arrangement of cells in a classic storiform pattern, which is also widely described as a cartwheel pattern. 
*   **Cellular Composition:** The lesion is predominantly composed of spindled tumour cells.
*   **Mixed Inflammatory Infiltrate:** These spindle cells are characteristically admixed with histiocytes.
*   **Cellular Atypia:** The tumour demonstrates moderate cellular and nuclear variations, specifically manifesting as moderate anisocytosis (variation in the size of cells) and moderate anisonucleosis (variation in the size of the nuclei).

| Histopathological Feature | Description in DFSP |
| :--- | :--- |
| **Tissue of Origin** | Arises from the elements of the dermis. |
| **Growth Pattern** | Sweeping fascicles forming a storiform pattern or cartwheel pattern. |
| **Predominant Cell Type** | Spindled tumour cells intimately admixed with histiocytes. |
| **Degree of Atypia** | Moderate anisocytosis and moderate anisonucleosis. |

> [!warning] Diagram Alert
> Histological drawing showing spindle-shaped tumour cells arranged in a swirling, cartwheel or storiform pattern, representing the classic architecture of dermatofibrosarcoma protuberans

#### Mnemonic for Exam Recall
To easily remember the defining features of DFSP, use the acronym **D-F-S-P**:
*   **D** – **D**ermis is the site of origin.
*   **F** – **F**ibroblastic/spindle cells admixed with histiocytes.
*   **S** – **S**toriform (cartwheel pattern) architecture.
*   **P** – **P**leomorphism is present as moderate anisocytosis and anisonucleosis.

#### ⚠️ *Beyond the Sources (Supplementary Exam Info)*
*Note: The following high-yield information is not from the provided sources and you may want to independently verify that information for your exams.*
*   **Immunohistochemistry (IHC):** The tumour cells are typically strongly positive for **CD34** and negative for Factor XIIIa (which helps differentiate it from benign dermatofibroma). 
*   **Genetics:** DFSP is highly associated with a characteristic chromosomal translocation **t(17;22)**, which results in the *COL1A1-PDGFB* fusion gene.
*   **Clinical Behavior:** It presents as a slow-growing, indurated, protuberant plaque or nodule on the trunk or extremities. It is a locally aggressive tumour that frequently invades deep into the subcutaneous fat (forming a "honeycomb" pattern) and has a high rate of local recurrence if inadequately excised, though distant metastasis is rare.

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
