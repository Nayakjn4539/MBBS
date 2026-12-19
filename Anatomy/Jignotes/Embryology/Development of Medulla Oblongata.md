---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 269
---

# Development of Medulla Oblongata

### Origin and Primary Vesicles
The [[medulla oblongata]] develops from the myelencephalon, which is the most caudal portion of the rhombencephalic vesicle (hindbrain). 

### Morphological Subdivisions
During development, the medulla oblongata differentiates into two distinct anatomical regions based on the morphology of its cavity and the positioning of its walls:

#### Caudal Closed Part
*   Develops in a manner very similar to the [[spinal cord]].
*   It contains a central cavity that persists as the central canal.
*   The lateral wall is divided by a longitudinal groove known as the sulcus limitans.
*   The sulcus limitans distinctly separates the dorsal alar lamina from the ventral basal lamina.

#### Rostral Open Part
*   The thin roof plate becomes greatly widened and stretched laterally.
*   This widening causes the alar laminae to be displaced laterally, eventually coming to lie dorsolateral to the basal laminae.
*   As a result of this displacement, both the alar lamina and basal lamina contribute to the floor of the developing [[fourth ventricle]].

> [!warning] Diagram Alert
> transverse sections of developing medulla oblongata showing the widening of the roof plate and lateral displacement of the alar lamina

### Histogenesis and Nuclear Derivatives
The neuroblasts within the neural tube differentiate to form the specific [[cranial nerve nuclei]] and other major nuclear masses of the medulla oblongata. 

*   **Derivatives of the Alar Plate:** Neuroblasts originating from the alar plate give rise to the sensory nuclei of the medulla. 
    *   *Migration:* Cells developing in the lateral part of each alar lamina actively migrate ventrally. They reach the marginal layer that overlies the ventrolateral aspect of the basal lamina and differentiate to form the olivary nuclei (inferior olive).
*   **Derivatives of the Basal Plate:** Neuroblasts originating from the basal plate give rise to the motor nuclei of the medulla.

| Embryonic Origin | Relative Position (Open Medulla) | Functional Modality | Nuclear Derivatives |
| :--- | :--- | :--- | :--- |
| **Alar lamina** | Dorsolateral | Sensory (Afferent) | Sensory nuclei of medulla, olivary nuclei (via ventral migration) |
| **Basal lamina** | Ventromedial | Motor (Efferent) | Motor nuclei of medulla |

*Mnemonic to remember laminae functions:*
**"Alar is Afferent, Basal is Bossy"** 
The **A**lar plate handles **A**fferent (sensory) input, while the **B**asal plate is the **B**oss that issues Motor (efferent) commands. 

### Molecular and Neuromeric Organization
Recent molecular studies mapping developmental gene expression (e.g., Hox genes) have refined our understanding of brainstem embryogenesis. The brainstem is structurally divided into segments called neuromeres or rhombomeres.

*   The medulla oblongata strictly corresponds to the **caudal hindbrain**, encompassing rhombomere 7 (r7) through rhombomere 11 (r11).
*   The inferior olive develops within the bounds of r8 through r11.
*   The decussation of the pyramids, traditionally marking the caudal end of the gross medulla, is now reassigned embryologically to an expanded C1 segment of the cervical spinal cord.

> [!warning] Diagram Alert
> neuromeric organization of the brainstem mapping rhombomeres 7 to 11 to the medulla oblongata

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
