---
status: pending
tags: []
subject: Dermatology
topic: Appendageal Tumors
up: 262
---

# Trichoblastoma

**Overview**
A trichoblastoma is a benign adnexal neoplasm that originates from follicular germinative cells. While it predominantly affects adult men and women, it can also develop in children. 

**Clinical Features**
*   **Morphology:** Presents as an asymptomatic, firm nodule measuring *0.5 to 1 cm* in diameter. Lesions can occasionally be pigmented.
*   **Depth:** Usually situated deep within the deep dermis or subcutaneous tissue.
*   **Location:** The scalp is the most common anatomical site. 

**Pathogenesis and Associations**
*   **Nevus Sebaceus Association:** Trichoblastoma frequently arises within organoid nevi, most notably the nevus sebaceus of Jadassohn. Historically, the majority of basaloid tumors arising in a nevus sebaceus were misdiagnosed as *[[basal cell carcinoma]]*, but they are now recognized primarily as trichoblastomas.
*   **Curry-Jones Syndrome:** A rare multisystem disorder that features multiple trichoblastomas. Patients typically present with:
    *   Cutaneous streaky hypopigmentation.
    *   Hyperpigmented linear atrophic lines on the soles.
    *   Associated musculoskeletal defects, ocular defects, and gastrointestinal defects.
*   **Other Syndromes:** Also reported in association with **Brooke-Spiegler syndrome** and **Schimmelpenning-Feuerstein-Mims syndrome**.

**Histopathology**
*   **Cellular Architecture:** Composed of islands of **basaloid cells** demonstrating varying degrees of follicular differentiation.
*   **Epidermal Connection:** The tumor islands may connect directly with the overlying [[epidermis]], a feature particularly common when the tumor arises in the setting of an organoid nevus.
*   **Stroma:** Features a highly specific fibrous stroma identical to that of a [[trichoepithelioma]], characteristically containing **papillary mesenchymal bodies**.
*   **Additional Findings:** **[[Merkel cells]]** may be prominently scattered within the tumor, and deposits of **amyloid** are sometimes found.

> [!warning] Diagram Alert
> histologic features of trichoblastoma showing basaloid cell islands, follicular differentiation, and the characteristic papillary mesenchymal bodies within the fibrous stroma

**Variants**
*   **Cutaneous lymphadenoma:** A highly distinct variant of trichoblastoma.
    *   *Histology:* Characterized by extensive infiltration of the tumor islands by **[[lymphocytes]]** and **histiocytes**. 
    *   *Structure:* A single or double row of basaloid tumor cells is seen forming the periphery of each island, while the central area is densely packed with inflammatory cells.

**Comparison Table: Trichoblastoma vs. Basal Cell Carcinoma**

| Clinical/Histologic Feature | Trichoblastoma | Basal Cell Carcinoma |
| :--- | :--- | :--- |
| **Origin** | Follicular germinative cells | Epidermal basal cells |
| **Stroma** | Fibrous stroma with papillary mesenchymal bodies | Loose, fibromyxoid stroma |
| **Association with Nevus Sebaceus** | Highly common (most frequent basaloid tumor in this setting) | Rare (often historically misdiagnosed) |

**Management**
*   **Surgical excision** is considered the treatment of choice and is completely curative.

***

**Mnemonic to remember Trichoblastoma:**
Think of the tumor as a **BLAST**:
**B** - **Basaloid cells** forming islands
**L** - **Lymphadenoma** (its classic variant)
**A** - **Amyloid** and Merkel cells can be present
**S** - **Scalp** location and **Sebaceus** nevus association
**T** - **Treatment** is simple surgical excision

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
