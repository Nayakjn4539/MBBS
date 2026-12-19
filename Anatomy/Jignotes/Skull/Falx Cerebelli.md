---
status: pending
tags: []
subject: Anatomy
topic: Skull
up: 1059
---
# Falx Cerebelli

The **falx cerebelli** is a small, midline, sickle-shaped fold of the meningeal layer of the dura mater. It is located within the posterior cranial fossa and projects forwards into the posterior cerebellar notch, where it partly separates the two cerebellar hemispheres.

> [!warning] Diagram Alert
> Sagittal view of the posterior cranial fossa showing the dural folds including the falx cerebelli and tentorium cerebelli

#### Anatomical Location and Attachments
The falx cerebelli bridges the space below the [[tentorium cerebelli]] and anchors to the bony features of the occipital bone. Its key attachments are defined as follows:

*   **Base (Superior border):** The broad base is directed upwards and is attached to the posterior part of the inferior surface of the tentorium cerebelli in the median plane.
*   **Posterior margin:** This border is fixed and attached to the **internal occipital crest** of the occipital bone. 
*   **Apex (Inferior border):** The narrow lower apex extends downwards towards the foramen magnum. It frequently divides into two small diverging folds that fade away and disappear at the lateral margins of the foramen magnum.

#### Contained Structures
As the meningeal layer of the dura folds upon itself to form the falx cerebelli, it creates an endothelium-lined space along its bony attachment.
*   **Occipital sinus:** This small dural venous sinus is enclosed within the posterior attached margin of the falx cerebelli, running longitudinally along the internal occipital crest.

#### Summary Table: Features of the Falx Cerebelli
| Feature | Anatomical Description |
| :--- | :--- |
| **Shape** | Small, sickle-shaped dural fold |
| **Derivation** | Inner meningeal layer of the cranial dura mater |
| **Function** | Provides a partial physical partition between the two cerebellar hemispheres |
| **Superior Attachment** | Posterior part of the inferior surface of the tentorium cerebelli |
| **Posterior Attachment** | Internal occipital crest |
| **Inferior Extent** | Reaches the foramen magnum, often splitting into two small folds |
| **Enclosed Venous Sinus** | Occipital sinus |

#### Mnemonic
To quickly recall the defining traits and contents of the Falx Cerebelli, remember **CBO**:
*   **C**erebellum (separates the two hemispheres)
*   **B**elow the tentorium cerebelli
*   **O**ccipital sinus (the venous sinus contained within its margin)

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
