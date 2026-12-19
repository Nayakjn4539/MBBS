---
status: pending
tags: []
subject: Anatomy
topic: Skull
up: 1060
---
# Diaphgrama Sellae

### Morphology and Location
The **diaphragma sellae** is a small, circular, horizontal fold of the meningeal layer of the dura mater. It is located in the middle cranial fossa and forms a tent-like roof over the hypophyseal fossa (sella turcica) of the sphenoid bone, serving as a protective membranous cover for the pituitary gland (hypophysis cerebri) housed beneath it. 

### Attachments and Borders
The diaphragma sellae acts as a tight, fibrous ceiling over the sella turcica. Its attachments are distinct and clearly defined by the bony landmarks of the sphenoid bone:

*   **Anterior Attachment:** Attached to the *tuberculum sellae* (the anterior elevation of the sella turcica).
*   **Posterior Attachment:** Attached to the *dorsum sellae* (the posterior square-like plate of the sella turcica).
*   **Lateral Attachments:** On each side, it is continuous with the dural roof of the middle cranial fossa and forms the roof of the [[cavernous sinus]].

| Border/Aspect | Anatomical Attachment / Relation |
| :--- | :--- |
| **Anterior** | Tuberculum sellae |
| **Posterior** | Dorsum sellae |
| **Lateral** | Continuous with middle cranial fossa dura mater |
| **Inferior** | Pituitary gland (Hypophysis cerebri) |
| **Superior** | Base of the brain / Optic chiasma |

> [!warning] Diagram Alert
> sagittal section of the sphenoid bone showing the diaphragma sellae roofing the hypophyseal fossa with the infundibulum passing through

### Important Structures Transmitted
The diaphragma sellae is not completely sealed; it features a central aperture (opening) that allows communication between the hypothalamus above and the pituitary gland below. 
*   **The Central Aperture:** This opening transmits the infundibulum (pituitary stalk) and the accompanying blood vessels extending from the hypothalamus to the posterior pituitary.

### Associated Venous Sinuses
The margins of the diaphragma sellae are intimately related to the venous drainage system of the cranial cavity. It encloses small venous channels within its attached margins:
1.  **Anterior Intercavernous Sinus:** Located at the anterior attached margin (tuberculum sellae).
2.  **Posterior Intercavernous Sinus:** Located at the posterior attached margin (dorsum sellae).
*Note: These sinuses connect the right and left cavernous sinuses across the midline, forming a venous circle around the infundibulum.*

### Mnemonic
To easily remember the attachments and function of the Diaphragma Sellae, use the mnemonic: **T**op **D**og **C**overs **P**ituitary!
*   **T** = **T**uberculum sellae (Anterior attachment)
*   **D** = **D**orsum sellae (Posterior attachment)
*   **C** = **C**avernous sinus roof (Lateral continuity)
*   **P** = **P**ituitary gland (Structures it covers)

### Clinical Anatomy
*   **Pituitary Tumors (Adenomas):** When a tumor of the pituitary gland enlarges, it initially grows upward. The tough, unyielding nature of the diaphragma sellae causes it to stretch. The stretching of the dural nerve endings (supplied by the meningeal branches of the trigeminal nerve) leads to severe, localized headaches.
*   **Visual Disturbances:** As a macroadenoma pushes through the central aperture of the diaphragma sellae or balloons the diaphragm significantly upwards, it can compress the overlying optic chiasma. This compression typically damages the crossing nasal retinal fibers, resulting in a characteristic visual field defect known as *bitemporal hemianopsia* (loss of peripheral vision). 
*   **Empty Sella Syndrome:** A condition where the central aperture of the diaphragma sellae is abnormally large or the diaphragm is incompetent, allowing cerebrospinal fluid (CSF) to herniate down into the hypophyseal fossa. This compresses the pituitary gland against the bony walls, making the sella turcica appear "empty" on MRI or CT scans.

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
