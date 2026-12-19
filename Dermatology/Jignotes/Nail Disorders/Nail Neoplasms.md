---
status: pending
tags: []
subject: Dermatology
topic: Nail Disorders
up: 216
---

# Nail Neoplasms

### General Overview of Nail Neoplasms

Various benign and malignant neoplasms may occur within or overlying the nail matrix and the nail bed. Because the nail unit is a highly specialized structure, tumors in this area can present with a wide variety of structural changes, discolorations, and inflammatory signs that may mimic non-neoplastic conditions. 

#### Signs and Symptoms
The presence of a nail neoplasm is often heralded by distinct clinical signs and patient-reported symptoms. 

**Clinical Signs:**
*   Paronychia
*   Ingrown nail (onychocryptosis)
*   [[Onycholysis]] (separation of the nail plate from the nail bed)
*   Presence of a pyogenic granuloma
*   Nail plate dystrophy
*   Longitudinal erythronychia (red longitudinal band in the nail plate)
*   Bleeding
*   Discolorations (e.g., localized single or bifid streaks on a single digit)

**Patient Symptoms:**
*   Pain
*   Itching
*   Throbbing

*Mnemonic to remember the clinical features of Nail Neoplasms:* **BLOOD PIN PIT**
*   **B** - Bleeding
*   **L** - Longitudinal erythronychia
*   **O** - Onycholysis
*   **O** - Overlying Discolorations 
*   **D** - Dystrophy (nail plate dystrophy)
*   **P** - Paronychia
*   **I** - Ingrown nail
*   **N** - Nodules (pyogenic granuloma)
*   **P** - Pain
*   **I** - Itching
*   **T** - Throbbing

#### Classification of Common Nail Neoplasms

| Classification | Tumor Types |
| :--- | :--- |
| **Benign Tumors** | • [[Human Papilloma Virus\|Verruca]] <br> • Pyogenic granuloma <br> • Fibromas <br> • Nevus cell nevi <br> • Myxoid cysts <br> • Angiofibromas (also known as Koenen tumors) <br> • Onychopapillomas <br> • Epidermoid cysts (including intraosseous epidermoid cysts) <br> • Onychomatricoma <br> • Glomangioma (presents with exquisite tenderness) |
| **Malignant Tumors** | • [[Squamous cell carcinoma]] <br> • Amelanotic melanoma <br> • Subungual melanoma <br> • Onycholemmal carcinoma <br> • Bowen's disease |

---

### Onychomatricoma

Onychomatricoma is a specific, rare, benign tumor originating directly from the nail matrix. Due to its origin, it profoundly alters the structure and appearance of the growing nail plate.

> [!warning] Diagram Alert
> Clinical presentation and typical features of Onychomatricoma showing thickened yellow nail plate, increased transverse curvature, and proximal splinter hemorrhages

#### Clinical Presentation
The physical examination of a digit affected by onychomatricoma classically reveals the following morphological changes:
*   **Color & Thickness:** A distinctly yellow, thickened nail plate that grows out from under the proximal nailfold and extends distally in a longitudinal band.
*   **Curvature:** There is an increased transverse curvature of the affected nail.
*   **Hemorrhages:** Splinter hemorrhages are frequently observed within the proximal portion of the nail.
*   **Atypical Variants:** Infrequently, the tumor may present as a cutaneous horn emanating directly from the proximal nailfold, occasionally accompanied by dorsal pterygium formation. 
*   **Mimicry:** The lesion may clinically simulate a [[pterygium]], making pathological confirmation crucial.

#### Diagnosis
*   **Primary Diagnostic Modality:** A biopsy taken precisely at the matrix origin is required.
*   **Pathology:** Histologic examination will definitively confirm the nature of this benign tumor and rule out malignancies that may share similar features (such as squamous cell carcinoma or amelanotic melanoma).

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
