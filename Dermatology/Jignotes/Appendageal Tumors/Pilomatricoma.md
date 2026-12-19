---
status: pending
tags: []
subject: Dermatology
topic: Appendageal Tumors
up: 260
---

# Pilomatricoma

### Pilomatricoma (Calcifying Epithelioma of Malherbe)

Pilomatricoma, also known as calcifying epithelioma of Malherbe or pilomatrixoma, is a benign appendageal tumor derived from hair matrix cells. 

#### Epidemiology & Demographics
*   **Age of Onset:** Exhibits a bimodal age distribution, presenting predominantly in the first and sixth decades of life. 
*   **Gender:** Females are affected more frequently than males.

#### Clinical Features
*   **Morphology:** Presents as an asymptomatic, deeply seated, firm nodule ranging from 0.5 to 7 cm in diameter. 
*   **Overlying Skin:** The surface may be covered by normal or pink skin. Overlying epidermal atrophy is common, which can give the lesion an appearance resembling anetoderma or striae.
*   **Locations:** Most often found on the face, neck, and proximal upper extremity. It can also occasionally occur on the scalp, trunk, and lower extremities.

**Key Clinical Signs**
*   **Tent sign:** When the skin overlying the tumor is stretched, the lesion reveals multiple facets and angles.
*   **Skin crease sign:** Gentle pinching of the lesion produces a central longitudinal crease.

> [!warning] Diagram Alert
> Clinical presentation of Pilomatricoma showing a firm facial nodule demonstrating the tent sign upon stretching and the skin crease sign upon pinching

#### Clinical Variants
Although the classic presentation is a solitary nodule, several atypical variants exist:
*   **Giant pilomatricoma** 
*   **Bullous pilomatricoma**
*   **Pigmented pilomatricoma**
*   **Proliferating pilomatricoma**

#### Associated Syndromes
While most cases are solitary and sporadic, the presence of **multiple pilomatricomas** should raise high clinical suspicion for an underlying genetic disorder:
*   **[[Myotonic dystrophy]]**
*   **[[Turner syndrome]]**
*   **Trisomy 9**

> **Mnemonic for Pilomatricoma Clinical Features: "TENT"**
> *   **T**ent sign (multiple angles when stretched)
> *   **E**pidermal atrophy (resembling anetoderma)
> *   **N**eck, face, and upper extremities (most common locations)
> *   **T**wo distinct age peaks (Bimodal: 1st and 6th decades)

#### Histopathology & Diagnosis
*   **Cellular Origin:** Arises from hair matrix cells.
*   **Secondary Changes:** These tumors are notorious for developing dystrophic calcification or ossification.
*   **Cytology:** Fine-needle aspiration cytology (FNAC) can be used, but it has recognized diagnostic limits for this specific tumor.

**Differential Diagnosis Table**

| Feature | Pilomatricoma | [[Epidermal inclusion cyst]] |
| :--- | :--- | :--- |
| **Consistency** | Extremely firm to rock-hard (due to dystrophic calcification) | Compressible, but not fluctuant |
| **Age of Onset** | Bimodal (common in young children and older adults) | Rarely appears before puberty |
| **Clinical Signs** | Positive tent sign and skin crease sign | Central punctum often present, exuding cheesy material |

#### Malignant Pilomatricoma (Pilomatrix Carcinoma)
*   **Behavior:** A rare, locally aggressive malignant tumor with limited metastatic potential. 
*   **Metastasis:** When metastasis occurs, it most commonly spreads to the regional lymph nodes.
*   **Diagnostic Pitfall:** Many cases historically labeled as "malignant" may have actually been benign "proliferating" pilomatricomas. Careful histopathological distinction is required.

#### Treatment and Management
*   **Benign Pilomatricoma:** Treated with complete surgical excision.
*   **Pilomatrix carcinoma:** Requires surgical removal with clear margins. [[Mohs micrographic surgery]] is heavily considered to ensure complete removal of this locally aggressive variant.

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
