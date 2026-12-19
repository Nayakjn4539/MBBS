---
status: pending
tags: []
subject: Anatomy
topic: Nose
up: 1180
---
# Frontal Air Sinuses

**Location and General Features**
*   The frontal air sinuses are paranasal, air-filled cavities located within the outer and inner tables of the [[Frontal bone]], deep to the superciliary arches.
*   The right and left sinuses are usually unequal in size and are separated by a bony septum (interfrontal septum). 
*   Occasionally, one or both sinuses may be absent.
*   They are generally better developed in males than in females, contributing to a more prominent superciliary arch.

**Dimensions**
*   **Average height:** ~2.5 cm
*   **Average width:** ~2.5 cm
*   **Anteroposterior depth:** ~2.5 cm

**Development**
*   **At birth:** Rudimentary or completely absent.
*   **Childhood:** Become well developed between 7 and 8 years of age.
*   **Puberty:** Reach their full adult size only after puberty.

**Drainage Pathway**
*   The frontal sinus drains into the anterior part of the Middle meatus of the nasal cavity.
*   It specifically opens at the anterior end of the Hiatus semilunaris.
*   Drainage occurs either directly through the ethmoidal infundibulum or via the frontonasal duct.

> [!warning] Diagram Alert
> Sagittal section of the lateral wall of the nasal cavity with the middle concha removed, showing the drainage pathway of the frontal sinus into the hiatus semilunaris

**Neurovascular and Lymphatic Supply**
| Structure | Supply / Drainage |
| :--- | :--- |
| **Arterial Supply** | Supraorbital artery |
| **Venous Drainage** | Supraorbital vein and superior ophthalmic vein |
| **Nerve Supply** | Supraorbital nerve (a branch of the ophthalmic division of the [[Trigeminal nerve]]) |
| **Lymphatic Drainage** | Submandibular lymph nodes |

*(Mnemonic: Remember the **"3 S's"** of the Frontal Sinus: **S**upraorbital artery, **S**upraorbital nerve, **S**ubmandibular nodes)*

**Surface Marking**
The frontal sinus can be projected on the surface of the face as a triangular area formed by joining the following three points:
1.  **Point 1:** The nasion (the median point at the root of the nose where the internasal suture meets the frontonasal suture).
2.  **Point 2:** A point 2.5 cm directly above the nasion.
3.  **Point 3:** The junction of the medial one-third and lateral two-thirds of the supraorbital margin (at the supraorbital notch).

> [!warning] Diagram Alert
> Anterior view of the skull and face showing the surface marking of the frontal sinus as a triangular area above the nasion

**Clinical Anatomy**
*   **Frontal Sinusitis:** Infection of the frontal sinus causes a severe, persistent headache and pain over the forehead. Because both the frontal sinus and the skin of the forehead are supplied by the ophthalmic division of the trigeminal nerve, the pain from the sinus is strongly referred to the forehead.
*   **Secondary Eyelid Edema:** Due to their close proximity to the orbit and shared venous drainage channels, frontal sinusitis can cause secondary swelling and edema of the eyelids.
*   **Craniofacial Fractures:** Severe facial trauma can result in a compound craniofacial fracture that disrupts both the anterior and posterior walls of the frontal sinus. This can lead to a torn dura mater and exposed intracranial contents. Surgical treatment focuses on establishing a "safe sinus" by completely sealing off the frontonasal duct and meticulously removing all traces of the sinus mucosal epithelium to prevent future complications.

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
