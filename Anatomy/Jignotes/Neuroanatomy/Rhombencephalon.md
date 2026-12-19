---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 937
---
# Rhombencephalon

# Rhombencephalon (Hindbrain)

The rhombencephalon, commonly known as the hindbrain, is the most caudal of the three primary brain vesicles that develop from the embryonic neural tube. It forms the crucial lower segment of the brainstem and the cerebellum, serving as a vital conduit for neural tracts and housing essential autonomic reflex centers.

### Embryological Subdivisions and Derivatives
During the fifth week of embryonic development, the rhombencephalon divides into two secondary brain vesicles: the Metencephalon and the Myelencephalon.

| Primary Vesicle | Secondary Vesicle | Adult Brain Derivative | Associated Cavity |
| :--- | :--- | :--- | :--- |
| Rhombencephalon | Metencephalon | Pons and Cerebellum | Upper part of Fourth Ventricle |
| | Myelencephalon | Medulla Oblongata | Lower part of Fourth Ventricle |

> [!warning] Diagram Alert
> Embryological development of the Rhombencephalon showing primary and secondary vesicles, flexures, and adult derivatives

### Brain Flexures
The development of the rhombencephalon is heavily influenced by the formation of specific neural tube flexures:
*   **Cervical Flexure:** Appears at the junction between the rhombencephalon and the developing spinal cord.
*   **Pontine Flexure:** A deep furrow that appears in the middle of the rhombencephalon, dividing it into the rostral metencephalon and the caudal myelencephalon. The formation of this flexure stretches the roof plate, causing the sensory (alar) laminae to lie lateral to the motor (basal) laminae in the floor of the fourth ventricle.

### Major Anatomical Components
#### 1. Metencephalon
The metencephalon differentiates into two major adult structures:
*   **Pons:** The ventral derivative of the metencephalon. It acts as a bridge connecting the medulla oblongata to the midbrain and links the two cerebellar hemispheres via the middle cerebellar peduncles. It contains numerous cranial nerve nuclei and massive transverse pontocerebellar fibers.
*   **[[Cerebellum]]:** The dorsal derivative of the metencephalon. It lies in the posterior cranial fossa and is responsible for coordinating voluntary movements, maintaining posture, and regulating muscle tone and equilibrium. 

#### 2. Myelencephalon
*   **[[Medulla oblongata]]:** The sole derivative of the myelencephalon. It is the direct rostral continuation of the spinal cord, extending from the lower border of the pons to the foramen magnum. It contains vital autonomic centers (cardiovascular and respiratory) and serves as a conduit for ascending and descending tracts (such as the pyramidal decussation).

#### 3. [[Fourth ventricle]]
*   This is the tent-shaped cavity of the rhombencephalon. 
*   It is situated dorsal to the pons and the upper medulla, and ventral to the cerebellum. 
*   It communicates rostrally with the third ventricle via the cerebral aqueduct (of Sylvius) and caudally with the central canal of the spinal cord.

### Cranial Nerve Associations
The nuclei of the last eight cranial nerves (CN V to CN XII) are located within the derivatives of the rhombencephalon:
*   **Pons (Metencephalon):** Trigeminal (V), Abducent (VI), Facial (VII), and Vestibulocochlear (VIII) nerves.
*   **Medulla Oblongata (Myelencephalon):** Glossopharyngeal (IX), Vagus (X), Accessory (XI), and Hypoglossal (XII) nerves.

### Neuromeric Organization (Rhombomeres)
In early development, the hindbrain is segmented into discrete transverse swellings called **rhombomeres** (designated r0 through r11). 
*   This segmentation is tightly regulated by the expression of *HOX* (homeobox) genes.
*   The isthmus and the cerebellum develop from the most rostral segments, while the pons forms predominantly from r3 and r4, and the medulla spans r7 to r11.
*   This highly conserved segmentation dictates the specific cranial nerve nuclei arrangements and the precise migration paths of neural crest cells into the pharyngeal arches.

### Clinical Anatomy
*   **Arnold-Chiari Malformation:** A congenital anomaly where parts of the rhombencephalon (specifically the cerebellar tonsils and the medulla oblongata) herniate inferiorly through the foramen magnum into the cervical vertebral canal. It is frequently associated with hydrocephalus and thoracic myelocele.
*   **Rhombencephalitis:** Inflammation specific to the hindbrain, which can critically affect the vital respiratory and vasomotor centers housed in the medulla oblongata.

> **Mnemonic for Rhombencephalon Derivatives:**
> **Met** a **P**olice **C**aptain, **My** **M**edal.
> **Met**encephalon = **P**ons + **C**erebellum.
> **My**elencephalon = **M**edulla oblongata.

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
