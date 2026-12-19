---
status: pending
tags: []
subject: Dermatology
topic: Structure And Function Of Skin
up: 5
---

# Nails

### Structure and Physiology of the Nail Unit

**Overview & Functions**
The nail unit is an ectodermal appendage located on the dorsal aspect of the terminal phalanges of the digits. The primary physiological functions of the nails include:
*   Assisting in grasping small objects.
*   Protecting the terminal phalanges and fingertips from trauma.
*   Aiding in the appreciation of fine tactile stimuli.

> [!warning] Diagram Alert
> sagittal and dorsal cross-section of the nail unit showing the nail plate, matrix, bed, folds, cuticle, lunula, and hyponychium

**Anatomical Components**
The nail unit is comprised of the nail plate and its surrounding and underlying supporting structures. 

| Structure | Anatomical Description | Function / Key Features |
| :--- | :--- | :--- |
| **Nail Plate** | A hard, convex, rectangular, and translucent keratinized structure (~0.75 mm thick). | Formed by the nail matrix and rests on the nail bed. The distal edge remains free. |
| **Nail Matrix** | Situated underneath the proximal nail fold. Divided into proximal and distal segments. | Produces the nail plate through matrix keratinization. The proximal matrix forms the dorsal nail plate; the distal matrix forms the ventral nail plate. |
| **Lunula** | The visible, white, semicircular portion at the proximal nail. | Represents the distal portion of the nail matrix. |
| **Nail Bed** | Epithelium overlying a richly vascular dermis that is contiguous with the periosteum of the distal phalanx. | Supports the nail plate. Longitudinal ridges and grooves on its dorsal aspect interdigitate with the undersurface of the nail plate. Contributes slightly to the ventral nail plate. |
| **Nail Folds** | Skin folds surrounding the nail plate on three sides (one proximal nail fold and two lateral nail folds). | Secure the nail plate in place within the skin grooves. |
| **Nail Cuticle** | A thin extension of skin from the proximal nail fold onto the nail plate. | Seals the potential blind space between the nail fold and nail plate to prevent harboring of microorganisms. |
| **Hyponychium** | A narrow zone of skin distal to the nail bed. | Merges with the palmar/plantar skin and the tip of the digit. |

**Microscopic Anatomy and Keratinization**
*   **Keratin Types:** The keratin types found in the nail are a mixture of epidermal and hair types, with the hair types predominating. 
*   **Cellular Origins:** The nail cuticle is formed by [[keratinocytes]] of the proximal nail fold, whereas the nail plate is formed by matrix keratinocytes. [[Merkel cells]] can also be found in the basal layer of the nail bed.
*   **Nail Isthmus:** The keratinization of the nail isthmus differs from the nail bed, characterized by the exclusive presence of keratin 10. 
*   **Rete Ridges:** Unlike most of the skin, which has rete pegs resembling an egg crate, the nail bed contains true parallel rete ridges. This anatomical feature causes small quantities of extravasated red blood cells to track along these parallel paths, creating the clinical sign known as splinter hemorrhages.
*   **Intercellular Spaces:** In clinical conditions presenting with brittle nails, electron microscopy demonstrates a widening of the intercellular space between nail keratinocytes.

> *Mnemonic for Matrix/Plate origin:*
> **P.D.** (Police Department) = **P**roximal matrix forms the **D**orsal nail plate.
> **D.V.** (Domestic Violence) = **D**istal matrix forms the **V**entral nail plate.

**Physiology and Growth Dynamics**
*   **Growth Rate:** Fingernails grow at an average rate of 0.1 mm/day. Toenail growth is significantly slower, averaging 0.03 mm/day.
*   **Replacement Time:** It requires approximately 4–6 months to replace a complete fingernail plate, and 12–18 months to replace the great toenail.
*   **Clinical Diagnostic Value:** Because of this slow, continuous growth pattern, structural abnormalities in the nail plate act as a timeline. They provide the astute clinician with a historical record of systemic diseases, cutaneous diseases, or toxic exposures that occurred several months earlier.

**Clinical Correlates: Nail Pigmentation**
Understanding the origin points within the anatomy helps trace the etiology of pigmentary abnormalities on the nail:
*   **Endogenous pigments** (e.g., melanin produced by a nevus or melanoma) tend to follow the contour of the lunula (distal matrix). By evaluating whether the pigment is embedded in the dorsal or ventral nail plate, a clinician can assess the exact location of a melanocytic lesion within the matrix.
*   **Exogenous pigments** (e.g., topical stains or dirt) tend to follow the contour of the nail cuticle.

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
