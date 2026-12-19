---
status: pending
tags: []
subject: Dermatology
topic: Cysts
up: 272
---

# Steatocystoma Multiplex

### Definition and Etiology
Steatocystoma multiplex is a benign disorder of the pilosebaceous unit characterized by the development of multiple sebum-containing cystic papules. 
*   **Onset:** Typically appears during adolescence or early adulthood, correlating with the peak of sebaceous gland activity. However, initial development in late adulthood is also possible.
*   **Inheritance:** Often occurs sporadically, but familial cases exist. It can be inherited in an autosomal dominant pattern.
*   **Genetic Association:** Strongly associated with pachyonychia congenita type 2, which is linked to a missense mutation in the KRT17 gene (encoding Keratin 17).

> [!warning] Diagram Alert
> clinical photograph of multiple yellowish cystic papules on the anterior trunk and a histological slide showing shark teeth cuticle

### Clinical Features
*   **Morphology:** Presents as multiple, uniform, yellowish to skin-colored cystic papules or subcutaneous nodules that are smooth and compressible. 
*   **Size:** Generally ranges from 2 to 6 mm in diameter.
*   **Punctum:** Notably lacks a central punctum (unlike an epidermoid cyst).
*   **Contents:** Incision or pressure expresses a syrupy, yellowish, odorless, and oily fluid. Vellus hairs may sometimes be present within the cyst fluid.
*   **Sites of Predilection:** Most commonly located on the upper anterior portion of the trunk (presternal region), axillae, upper arms, thighs, and neck. In severe cases, the lesions may be generalized, sparing only the palms and soles.

### Clinical Variants
1.  **Steatocystoma multiplex suppurativum:** The lesions are larger (up to 2 cm) and highly prone to rupture and suppuration. Colonization by bacteria can lead to a foul odor and significant disfigurement, often resulting in social isolation.
2.  **Facial papular variant:** Lesions are strictly limited to the face and scalp.
3.  **Steatocystoma simplex:** A solitary, non-familial version of the cyst. It occurs with equal frequency in men and women, commonly on the face, trunk, or extremities, and contains the same oily yellow fluid.
4.  **Other rare forms:** Congenital, linear, localized genital, or acral variants have been reported. Some may resemble multiple lipomas as deep subcutaneous masses.

### Histopathology
*   The cyst wall is lined by a folded stratified squamous epithelium that lacks a [[granular layer]].
*   The prominent diagnostic feature is the presence of a corrugated red cuticle lining the sebaceous duct portion of the cyst, which undulates sharply to create a characteristic **"shark's teeth"** pattern.
*   Flattened sebaceous gland lobules are typically found in or immediately adjacent to the cyst wall.

### Differential Diagnosis
The condition is most frequently confused with the epidermoid cyst or eruptive vellus hair cysts. 

| Feature | Steatocystoma multiplex | Epidermoid cyst |
| :--- | :--- | :--- |
| **Number** | Always multiple | Single or multiple |
| **Punctum** | Absent (smooth surface) | Present (central punctum) |
| **Expressed Material** | Oily, syrupy yellowish fluid | Cheesy, foul-smelling keratinous material |
| **Primary Location** | Presternal region, neck, proximal limbs, axillae | Face, upper back, retro-auricular region |

### Management
Because Steatocystoma multiplex is benign, treatment is primarily sought for cosmetic reasons or if lesions become inflamed and suppurative.
*   **Surgical Interventions:** 
    *   **Simple excision:** Excision *in toto* or enucleation via a tiny stab incision (using a surgical blade, dermatologic punch, or vein hook). The cyst wall must be entirely removed or destroyed to prevent recurrence.
    *   **Ablation:** Perforation and extirpation using a carbon dioxide laser or erbium-doped fiber laser.
    *   **Chemical destruction:** Cauterizing the lining with trichloroacetic acid after expressing the contents.
*   **Medical Therapy:**
    *   **Intralesional corticosteroids:** Injection of triamcinolone acetonide is useful for acutely inflamed cysts (often given under the cover of systemic antibiotics).
    *   **Isotretinoin:** Oral therapy combined with cryotherapy is highly effective for the inflammatory steatocystoma multiplex suppurativum variant to reduce size and suppuration.

***

### Mnemonic
To easily recall the key features of **STEATO**cystoma Multiplex:
*   **S** – **S**hark’s teeth cuticle on histopathology / **S**yrupy, oily fluid
*   **T** – **T**runk (anterior), Thighs (common locations)
*   **E** – **E**arly adulthood/adolescence onset
*   **A** – **A**utosomal dominant / **A**bsent punctum
*   **T** – **T**ype 2 Pachyonychia congenita association (KRT17 mutation)
*   **O** – **O**dorless (unless suppurative)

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
