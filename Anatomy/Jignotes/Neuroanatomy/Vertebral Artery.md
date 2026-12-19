---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 1004
---
# Vertebral Artery

The **vertebral artery** is the first and largest branch of the first part of the subclavian artery. It runs a long and vital course, primarily functioning to supply the brain (especially the hindbrain and midbrain), the spinal cord, the meninges, and the surrounding musculoskeletal structures of the neck. 

### Parts and Course of the Vertebral Artery
For descriptive and anatomical purposes, the vertebral artery is divided into four distinct parts based on its topographical relations.

> [!warning] Diagram Alert
> Sagittal and lateral view showing the 4 parts of the vertebral artery ascending through the cervical vertebrae and entering the cranial cavity

| Part | Extent & Location | Key Relations & Features |
| :--- | :--- | :--- |
| **First Part (Cervical)** | From its origin at the subclavian artery to the transverse process of the 6th cervical vertebra (C6). | Ascends upwards and backwards in the **scalenovertebral triangle** (between the scalenus anterior and longus colli muscles). Anteriorly related to the carotid sheath and vertebral vein. |
| **Second Part (Vertebral)** | Passes through the *foramina transversaria* of the upper six cervical vertebrae (C6 to C1). | Accompanied by a venous plexus and a large branch from the stellate sympathetic ganglion. Ventral rami of C2–C6 cervical nerves pass posterior to it. |
| **Third Part (Suboccipital)** | Extends from the foramen transversarium of the atlas (C1) to the posterior atlanto-occipital membrane. | Emerges from C1, runs backward and medially in a groove on the posterior arch of the atlas within the **suboccipital triangle**. Separated from the bone by the first cervical nerve (C1). |
| **Fourth Part (Intracranial)** | Extends from the posterior atlanto-occipital membrane to the lower border of the pons. | Pierces the dura mater and arachnoid mater, entering the cranial cavity through the foramen magnum. Ascends on the ventrolateral aspect of the [[medulla oblongata]] between the rootlets of the hypoglossal nerve (CN XII). |

*Termination:* The fourth parts of the right and left vertebral arteries unite at the lower border of the pons to form the midline [[basilar artery]].

### Branches of the Vertebral Artery
The branches are divided into two main groups based on their anatomical region:

**1. Cervical Branches** 
*   **Spinal Branches:** Enter the vertebral canal through the intervertebral foramina to supply the spinal cord and its meninges.
*   **Muscular Branches:** Given off in the suboccipital triangle to supply the deep muscles of the neck.

**2. Cranial (Intracranial) Branches**
*   **Meningeal Branches:** Minute branches that supply the bone and dura mater in the posterior cranial fossa.
*   **Posterior Spinal Artery:** May arise from the vertebral artery or the posterior inferior cerebellar artery. It descends to supply the posterior one-third of the spinal cord.
*   **Anterior Spinal Artery:** Formed by the union of a branch from each vertebral artery near the termination. It descends in the anterior median fissure to supply the medial part of the medulla and the anterior two-thirds of the spinal cord.
*   **Posterior Inferior Cerebellar Artery (PICA):** The largest branch of the vertebral artery. It supplies the posterolateral region of the medulla oblongata, the lower part of the pons, and the inferior surface of the cerebellum.
*   **Medullary Branches:** Several minute vessels that directly supply the medulla oblongata.

> [!warning] Diagram Alert
> Ventral view of the brainstem highlighting the vertebral arteries uniting to form the basilar artery, and giving off the anterior spinal and PICA branches

### Applied/Clinical Anatomy
*   **Lateral Medullary Syndrome (Wallenberg's Syndrome):** Blockage or thrombosis of the posterior inferior cerebellar artery (PICA) or the vertebral artery itself leads to ischemia of the posterolateral medulla. Clinical features include ipsilateral paralysis of palatal and laryngeal muscles (dysphagia, dysarthria), ipsilateral Horner’s syndrome, ipsilateral ataxia, and contralateral loss of pain and temperature sensation.
*   **Medial Medullary Syndrome (Dejerine Syndrome):** Blockage of the anterior spinal artery (a branch of the vertebral artery) causes ischemia to the medial part of the medulla. Features include contralateral hemiplegia (pyramidal tract damage) and ipsilateral deviation/paralysis of the tongue (CN XII damage).
*   **Stellate Ganglion Block:** When administering a stellate ganglion nerve block, the needle is directed at the C6 vertebral level (Chassaignac's tubercle) rather than C7. This is critically important to avoid puncturing the vertebral artery, which enters the foramen transversarium at C6.
*   **Atherosclerosis and Aneurysms:** Atheromatous plaques tend to form where the vertebral arteries abruptly change course or join to form the basilar artery, leading to compromised posterior cerebral circulation and varied sensory/motor deficits.

***

**Mnemonic to remember Subclavian Artery Branches (including Vertebral):**
*“**VIT**amin **C**, **D**”*
*   **V** = **Vertebral artery** (1st part)
*   **I** = Internal thoracic artery (1st part)
*   **T** = Thyrocervical trunk (1st part)
*   **C** = Costocervical trunk (2nd part)
*   **D** = Dorsal scapular artery (3rd part)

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
