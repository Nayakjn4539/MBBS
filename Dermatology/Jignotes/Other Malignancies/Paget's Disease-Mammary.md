---
status: pending
tags: []
subject: Dermatology
topic: Other Malignancies
up: 289
---

# Paget's Disease-Mammary

### Mammary Paget's Disease 

Mammary Paget's disease is a rare cutaneous malignancy primarily affecting the nipple and areola complex. It is highly associated with underlying breast malignancies and presents distinct clinical and histopathological diagnostic features. 

#### Clinical Features
*   **Lesion Morphology**: Typically presents as a chronic, unilateral, eczematous, or psoriasiform plaque involving the nipple and spreading to the areola. 
*   **Pigmented Variant**: Lesions can sometimes be darkly pigmented (*pigmented mammary Paget's disease*), which can closely mimic [[malignant melanoma]]. 
*   **Associated Symptoms**: Lesions may exhibit scaling, erosion, oozing, and crusting. 

#### Association with Internal Malignancy
The presence of Mammary Paget's disease is a strong indicator of an underlying breast malignancy.
*   **With Underlying Tumor (95%)**: The vast majority of patients possess either an invasive breast carcinoma or an intraductal carcinoma.
*   **Without Underlying Tumor (5%)**: A small subset of patients has [[Paget's Disease of Bone|Paget's disease]] without confirmed evidence of underlying carcinoma. However, it is crucial to note that even when no underlying carcinoma is identified upon surgical removal, the sentinel lymph node may still be positive for metastatic disease.

#### Histopathology
The histopathological evaluation of a skin biopsy is definitive for diagnosis. 

> [!warning] Diagram Alert
> Histological section of Mammary Paget's disease showing large, pale-staining Paget cells in the epidermis separated from the basement membrane by a layer of crushed basal cells

*   **Paget cells**: The hallmark of the disease. These are large, round, pale-staining cells with large nuclei. 
*   **Cell Arrangement**: The cells appear singly or in small nests situated between the normal squamous cells of the epidermis.
*   **Intercellular Bridges**: Characteristically absent between Paget cells.
*   **Epidermal Changes**: 
    *   Acanthosis (epidermal thickening) is typically present.
    *   The [[granular layer]] of the epidermis is preserved.
    *   Parakeratosis is usually absent, although atypical cells can sometimes be "spat out" into the stratum corneum.
*   **Basal Layer Sparing**: A layer of normal basal cells typically separates the nests of Paget cells from the basement membrane. This basal layer is often seen "crushed" beneath the nests of Paget cells. *This is a critical feature distinguishing it from pagetoid melanoma and Bowen's disease.*
*   **Dermal Changes**: An underlying inflammatory reaction is often present in the dermis.

#### Diagnostic Markers and Stains
Immunohistochemical staining is essential to differentiate Mammary Paget's disease from its morphological mimics.
*   **Carcinoembryonic antigen (CEA)**: Positive.
*   **Mucin**: Positive (demonstrating the glandular origin of the cells).

#### Differential Diagnosis
Mammary Paget's disease must be carefully distinguished from other conditions that present with similar clinical or histological pagetoid spread.

| Disease | Key Differentiating Histological & Staining Features |
| :--- | :--- |
| **Mammary Paget's Disease** | Positive for **mucin** and **CEA**. Normal basal cells separate the tumor cells from the basement membrane. Intervening nonvacuolated epidermal cells are *not* atypical. |
| **Bowen's disease** (*Squamous cell carcinoma in situ*) | **Dyskeratosis** is present (unlike Paget's). Negative for mucin and CEA. Shows full-thickness epidermal atypia. |
| **Malignant Melanoma** (*Pagetoid type*) | Usually lacks the preserved, crushed basal cell layer. Positive for melanocytic markers (e.g., S-100, HMB-45, Melan-A) and negative for mucin and CEA. |

#### Mnemonic for Histopathology
To remember the key microscopic features, think of **PAGET**:
*   **P** - **P**ale, large cells with prominent nuclei
*   **A** - **A**canthosis is present
*   **G** - **G**landular origin markers positive (mucin, CEA)
*   **E** - **E**pidermal basal cells preserved (crushed at the bottom)
*   **T** - **T**umor underneath (95% associated with underlying [[breast carcinoma]])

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
