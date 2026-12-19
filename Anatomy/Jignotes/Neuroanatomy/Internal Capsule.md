---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 1001
---
# Internal Capsule

The internal capsule is a massive, compact band of white matter (projection fibers) located in the inferomedial part of each cerebral hemisphere. It serves as a major neurovascular highway, containing both ascending (sensory) and descending (motor) nerve fibers that connect the cerebral cortex to the brainstem and spinal cord. 

#### Shape and Boundaries
When viewed in horizontal sections of the brain, the internal capsule appears **V-shaped** with its concavity directed laterally.

*   **Medial Boundaries:** Head of the [[caudate nucleus]] (anteriorly) and the [[thalamus]] (posteriorly).
*   **Lateral Boundary:** The [[lentiform nucleus]] (comprising the putamen and globus pallidus), which occupies the lateral concavity of the "V".
*   **Superior Continuity:** As the fibers ascend and fan out toward the cerebral cortex, they become continuous with the corona radiata.
*   **Inferior Continuity:** As the fibers descend and converge, they become continuous with the crus cerebri of the midbrain.

> [!warning] Diagram Alert
> horizontal section of the brain showing the v shaped internal capsule and its anatomical relations to the caudate nucleus thalamus and lentiform nucleus

---

#### Parts of the Internal Capsule
For anatomical and clinical description, the internal capsule is divided into five distinct parts based on its relationship to the surrounding basal nuclei and thalamus:

1.  **Anterior Limb:** The segment situated between the head of the caudate nucleus medially and the lentiform nucleus laterally.
2.  **Genu:** The central "bend" or vertex of the V-shape, located at the junction of the anterior and posterior limbs, adjacent to the interventricular foramen.
3.  **Posterior Limb:** The segment situated between the thalamus medially and the lentiform nucleus laterally.
4.  **Sublentiform Part:** The portion of fibers passing directly *inferior* to the lentiform nucleus.
5.  **Retrolentiform Part:** The portion of fibers passing directly *posterior* to the lentiform nucleus.

---

#### Constituent Fibres 
The internal capsule contains specific ascending and descending tracts organized strictly by region. 

| Part of Internal Capsule | Descending (Motor) Fibres | Ascending (Sensory) Fibres |
| :--- | :--- | :--- |
| **Anterior Limb** | Frontopontine fibers | Anterior thalamic radiation (fibers from anterior and medial thalamic nuclei to the frontal lobe) |
| **Genu** | Corticonuclear (corticobulbar) fibers to motor nuclei of cranial nerves | Anterior part of the superior thalamic radiation |
| **Posterior Limb** | Corticospinal fibers (arranged sequentially: upper limb, trunk, lower limb) | Superior thalamic radiation (thalamocortical fibers for general sensation to the parietal lobe) |
| **Sublentiform Part** | Temporopontine, parietopontine, and occipitopontine fibers | Auditory radiation (fibers from the medial geniculate body to the auditory cortex) |
| **Retrolentiform Part** | Parietopontine and occipitopontine fibers | Optic radiation (fibers from the lateral geniculate body to the visual cortex) |

> **Mnemonic for Motor Fiber Somatotopy:** 
> Remember **HUT L** (from Genu to Posterior Limb) for the arrangement of motor fibers:
> **H**ead & Neck (Corticonuclear fibers in the Genu)
> **U**pper Limb
> **T**runk
> **L**ower Limb (Corticospinal fibers in the Posterior Limb)

> [!warning] Diagram Alert
> schematic representation of the internal capsule components highlighting the specific locations of the ascending and descending tracts

---

#### Clinical Correlation

The dense packing of vital motor and sensory fibers in the internal capsule means that even a microscopic lesion here can produce devastating, widespread neurological deficits. 

*   **Vascular Lesions (Stroke):** The most common pathology affecting the internal capsule is vascular, primarily hemorrhage or thrombosis. The region is heavily supplied by the lateral and medial striate branches of the middle cerebral artery. 
    *   *Charcot's Artery of Cerebral Hemorrhage:* The larger lateral striate artery is notoriously prone to rupture in patients with chronic hypertension.
*   **Contralateral Hemiplegia:** A lesion in the genu and posterior limb (which house the corticonuclear and corticospinal tracts) causes an upper motor neuron type of paralysis on the *opposite* half of the body, including the lower half of the face.
*   **Sensory Deficits:** Because the posterior limb also contains the superior thalamic radiation, a lesion here often produces contralateral hemianesthesia (loss of general sensation on the opposite side of the body).
*   **Visual and Auditory Deficits:** Damage extending into the retrolentiform or sublentiform parts can sever the optic or auditory radiations, leading to contralateral homonymous hemianopia (visual field loss) or subtle hearing impairments, respectively.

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
