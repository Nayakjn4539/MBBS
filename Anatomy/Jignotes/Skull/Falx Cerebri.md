---
status: pending
tags: []
subject: Anatomy
topic: Skull
up: 1057
---
# Falx Cerebri

The falx cerebri is a large, sickle-shaped, vertical fold derived from the meningeal layer of the dura mater. It is the largest of the dural partitions in the cranial cavity and occupies the median longitudinal cerebral fissure, effectively separating the right and left cerebral hemispheres.

#### Core Functions
*   **Protection and Compartmentalization:** It partitions the cerebrum into right and left halves, preventing excessive displacement of the brain tissue.
*   **Mechanical Support:** It acts as a stabilizing septum that limits rotatory movements of the brain within the skull.

#### Anatomical Attachments and Margins
The falx cerebri has distinct ends and margins that anchor it firmly within the cranial vault:

*   **Anterior End:** This end is narrow and strongly attached to the projecting crista galli of the ethmoid bone.
*   **Posterior End:** This end is broad and attaches along the median plane to the superior surface of the [[tentorium cerebelli]].
*   **Superior (Upper) Margin:** This margin is convex and firmly attached to the lips of the sagittal sulcus (along the inner surface of the sagittal suture of the cranial vault).
*   **Inferior (Lower) Margin:** This margin is concave and hangs free (unattached) just above the corpus callosum.

#### Surfaces
*   The **right and left surfaces** of the falx cerebri face the medial surfaces of the corresponding right and left cerebral hemispheres.

> [!warning] Diagram Alert
> sagittal section of the skull showing the falx cerebri tentorium cerebelli and the enclosed dural venous sinuses

#### Associated Dural Venous Sinuses
The splitting of the two layers of the dura mater at the margins of the falx cerebri encloses three major venous sinuses:

*   **Superior Sagittal Sinus:** Lodged within the attached, convex upper margin.
*   **Inferior Sagittal Sinus:** Runs along the free, concave lower margin.
*   **Straight Sinus:** Formed along the line of attachment where the broad posterior end of the falx cerebri meets the tentorium cerebelli.

### Summary Tables

**Table 1: Morphological Features of the Falx Cerebri**
| Feature | Anatomical Description |
| :--- | :--- |
| **Shape** | Sickle-shaped fold of meningeal dura mater |
| **Anterior Attachment** | Crista galli |
| **Posterior Attachment** | Upper surface of the tentorium cerebelli |
| **Upper Margin** | Convex, attached to the lips of the sagittal sulcus |
| **Lower Margin** | Concave and free |

**Table 2: Venous Sinuses Enclosed by the Falx Cerebri**
| Sinus | Location within Falx Cerebri |
| :--- | :--- |
| **Superior sagittal sinus** | Upper convex margin |
| **Inferior sagittal sinus** | Lower concave free margin |
| **Straight sinus** | Line of attachment to the tentorium cerebelli |

***

**Mnemonic to remember the sinuses of the Falx Cerebri:**
*“**S**ickles **I**nclude **S**inuses”*
*   **S**uperior sagittal sinus
*   **I**nferior sagittal sinus
*   **S**traight sinus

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
