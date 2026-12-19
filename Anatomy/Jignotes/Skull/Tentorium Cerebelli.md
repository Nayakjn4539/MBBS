---
status: pending
tags: []
subject: Anatomy
topic: Skull
up: 1058
---
# Tentorium Cerebelli

The **Tentorium Cerebelli** is a large, crescent-shaped or tent-shaped fold of the meningeal layer of dura mater that forms the roof of the posterior cranial fossa. It is a critical anatomical partition within the cranial cavity, separating the hindbrain from the forebrain and midbrain.

### Anatomical Position and Subdivisions
*   It forms a roof over the superior surface of the [[cerebellum]] and physically separates it from the occipital lobes of the cerebral hemispheres above.
*   It broadly divides the cranial cavity into two main compartments:
    *   **Supratentorial compartment**: Contains the forebrain.
    *   **Infratentorial compartment**: The posterior cranial fossa, containing the hindbrain and the lower part of the midbrain.

### Margins and Attachments
The tentorium cerebelli features two distinct margins: an inner free margin and an outer attached (fixed) margin.

**1. The Free Margin**
*   The anterior free margin is sharply concave and U-shaped. 
*   It bounds a large curved hiatus known as the tentorial notch (or tentorial incisure).
*   **Structures passing through:** The tentorial notch is occupied by the midbrain and the anterior part of the superior vermis of the cerebellum.
*   **Attachment:** The anterior ends of this "U" project forward to attach to the anterior clinoid processes of the sphenoid bone.

**2. The Attached (Fixed) Margin**
*   The outer attached margin is convex in shape.
*   **Attachments:** From anterior to posterior, it is attached to:
    1.  The posterior clinoid processes.
    2.  The superior borders of the petrous temporal bones.
    3.  The posteroinferior angles of the parietal bones.
    4.  The lips of the transverse sulci on the inner surface of the occipital bone.

**The Crossing of the Margins**
*   The free border runs forward, crosses over the attached border, and affixes to the anterior clinoid process. 
*   **Clinical relation:** At the exact point where these two borders cross, the third (oculomotor) and fourth (trochlear) cranial nerves pass forward to pierce the dura and enter the lateral wall of the [[cavernous sinus]].

> [!warning] Diagram Alert
> superior view of the cranial cavity showing the tentorium cerebelli and tentorial notch

### Dural Venous Sinuses Enclosed
The margins of the tentorium cerebelli split to enclose several important cranial venous sinuses:
*   **Transverse sinuses:** Enclosed along its posterior attached margin (at the lips of the transverse sulci of the occipital bone).
*   **Superior petrosal sinuses:** Enclosed along its anterolateral attached margin (at the superior border of the petrous temporal bone).
*   **Straight sinus:** Located in the midline where the superior surface of the tentorium cerebelli meets the inferior sagittal attachment of the falx cerebri.

### Table: Summary of Tentorium Cerebelli Margins
| Margin | Shape | Bony Attachments | Associated Venous Sinuses |
| :--- | :--- | :--- | :--- |
| **Free Margin** | U-shaped, concave | Anterior clinoid processes | None (forms the tentorial notch) |
| **Attached Margin** | Convex | Posterior clinoid processes, superior border of petrous temporal bone, posteroinferior parietal bone, transverse sulci of occipital bone | Superior petrosal sinuses, transverse sinuses |

### Clinical Anatomy
**Tentorial (Transincisural) Herniation**
Because the cranial cavity is a rigid closed box, any rapidly expanding space-occupying lesion (such as a massive subdural or epidural hematoma, or tumor) above the tentorium cerebelli increases supratentorial pressure. 
*   **Pathophysiology:** This elevated pressure forces the uncus of the temporal lobe inferiorly through the tentorial notch (hiatus), a condition known as uncal or downward transincisural herniation.
*   **Consequences:** This dangerous displacement exerts direct pressure on the midbrain and the exiting oculomotor nerve (CN III). 
*   **Signs:** This results in an ipsilateral dilated pupil (due to CN III compression), hemiparesis, somnolence, stupor, and ultimately compromises brainstem viability, which can lead to decerebrate posturing and death.

***

**Mnemonic** for the bony attachments of the **Attached Margin** of the Tentorium Cerebelli:
**P**lease **P**rotect **O**ur **P**osterior!
*   **P**etrous temporal bone (superior border)
*   **P**arietal bone (posteroinferior angle)
*   **O**ccipital bone (transverse sulci)
*   **P**osterior clinoid process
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
