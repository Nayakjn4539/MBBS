---
status: pending
tags: []
subject: Pediatrics
topic: Skin Disorders
up: 507
---
# Melanocytic Nevi

### Definition
Melanocytic nevi (MN) are localized proliferations of melanocytes composed of nests of melanocytic nevus cells. They represent a developmental disorder characterized by a circumscribed hyperplasia of epidermal structures or dermal structures.

### Classification
Based on the time of onset, they are broadly classified into two categories:
1. **[[Acquired melanocytic nevi]]**
2. **[[Congenital melanocytic nevi]]**

---

### Acquired Melanocytic Nevi
Acquired lesions generally present as small brown lesions, usually less than 5 mm in size, evenly pigmented with a regular shape and border. Depending on the histological location of the nevus cells within the skin layers, they are further classified into three types:

> [!warning] Diagram Alert
> Cross-section of skin showing the histological location of nevus cells in junctional, compound, and dermal melanocytic nevi

**1. Junctional nevus**
*   **Pathology:** The nevus cells lie solely at the dermoepidermal junction.
*   **Age of onset:** Early childhood.
*   **Morphology:** Present as macules with a smooth margin. The color ranges from brown to dark brown-black with some color variation. They are characteristically hairless.
*   **Common sites:** Palms, soles, or genitals.
*   **Complications:** [[Human Papillomavirus - Epidermodysplasia Verruciformis#Malignant Transformation|Malignant transformation]] is rare.

**2. Compound nevus**
*   **Pathology:** The nevus cells are located both at the dermoepidermal junction and within the dermis.
*   **Age of onset:** Childhood.
*   **Morphology:** Dome-shaped, smooth papules. The color is brown-black with variation. Unlike junctional nevi, they may possess hair.
*   **Common sites:** Face.
*   **Complications:** Can undergo inflammation; malignant transformation is rare.

**3. Dermal nevus**
*   **Pathology:** The nevus cells lie exclusively in the dermis. 
*   **Note:** This variant is typically seen in adults and is not common in children.

---

### Congenital Melanocytic Nevi (CMN)
These lesions are present at birth or become evident within the first few months of life. 

**Clinical Features**
*   **Morphology:** They can present as macules, papulonodules, or plaques. The margins, color, and surface are often irregular. They are frequently hairy, possessing coarse hair that may appear whorled. 
*   **Growth:** These lesions grow in proportion to the child's somatic growth. 

**Categorization by Size and Malignant Potential**
*   **Small CMN:** 1 to 1.5 cm. (Prevalence: 0.01% of the population). The risk of developing [[malignant melanoma]] is small.
*   **Intermediate CMN:** 1.5 to 20 cm. (Prevalence: 0.1% of the population). The risk of developing malignant melanoma is small.
*   **Large or Giant CMN:** Greater than 20 cm. (Prevalence: 0.001% of the population). These are associated with a significantly increased risk of developing malignant melanoma (estimated between 6% and 8%).

**Complications**
*   Malignant melanoma (especially in giant lesions).
*   Midline lesions on the back may be associated with underlying structural anomalies like [[Neural Tube defects|spina bifida]] or meningeal involvement.

---

### Other Clinical Variants

**[[Halo Nevus]]**
*   Characterized by a white, depigmented patch appearing around a central pigmented nevus. 
*   It is an immunological reaction predominantly seen in children and is completely benign. Sometimes, the central nevus itself depigments. 
*   Patients may have coexisting [[vitiligo]] or a family history of it.

**Naevus spilus (Speckled lentiginous naevus)**
*   Presents as a background café au lait macule superimposed with multiple dark brown speckles. 

---

### Management
*   **Acquired melanocytic nevi**: Most are benign and can be left alone. Surgical excision is rarely required unless there are suspicious features (irregular edges, uneven color, or rapid growth) suggestive of malignant melanoma. 
*   **Congenital melanocytic nevi**: Small and intermediate lesions can be observed. Giant or large CMN (> 20 cm) require careful and regular observation due to the higher risk of malignant transformation.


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
