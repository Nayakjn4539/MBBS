---
status: pending
tags: []
subject: Physiology
topic: Miscellaneous
up: 1535
---

# Decorticate preparation

### Decorticate Preparation and Rigidity

A decorticate preparation is an experimental or pathological condition produced by removing the cerebral cortex or by a complete transection of the neuraxis rostral to the superior colliculus. This separates the cerebral cortex from the brainstem and spinal cord, leaving the [[basal ganglia]] and diencephalon (in some preparations) and all brainstem motor centers intact. 

The classic manifestation of this lesion is [[decorticate rigidity]] (or decorticate posturing), which is a specific type of upper motor neuron lesion presentation indicating severe brain damage.

#### Level of Lesion
*   **Anatomical site:** Transection is located **rostral to the superior colliculus** and above the red nucleus of the midbrain.
*   **Consequence:** It disconnects the cerebral cortex (and the corticospinal tract) from the lower motor centers but spares the red nucleus, vestibular nuclei, and reticular formation.

> [!warning] Diagram Alert
> sagittal view of the brainstem and spinal cord showing the level of decorticate transection above the midbrain and the resulting flexed upper limb and extended lower limb posture

---

### Characteristics of Decorticate Rigidity

The hallmark of a decorticate preparation is a highly specific abnormal posture characterized by flexion in the upper extremities and extension in the lower extremities. 

| Body Part | Characteristic Posture |
| :--- | :--- |
| **[[Trauma in Children#Head and Neck\|Head and Neck]]** | Extended |
| **Upper Limbs** | Flexed (at the elbows, wrists, and fingers) |
| **Forearms** | Pronated |
| **Lower Limbs** | Extended (at the knees and hips), inward pointed toes, plantar flexed |

> **Mnemonic for Decorticate Posturing:**
> Think of the word **COR**E in de**cor**ticate. 
> In decorticate posturing, the patient brings their arms and hands inward toward the **CORE** of their body (flexion).

---

### Physiological Mechanism 

The posture seen in decorticate rigidity is the result of an imbalance between competing descending motor pathways. Because the transection is above the midbrain, certain tracts lose their cortical inhibition, while others remain fully functional.

#### 1. Interrupted Tracts (Loss of Function)
*   **Corticospinal tract**: Normally facilitates fine, skilled, voluntary movements and provides inhibitory control over certain lower brainstem motor nuclei. Its loss results in widespread motor dysfunction and hypertonia.
*   **Corticorubral tract**: The normal cortical input to the red nucleus is severed. 

#### 2. Intact Tracts (Overactive/Uninhibited Function)
*   **[[Rubrospinal tract]]**: 
    *   *Origin:* Red nucleus (located in the midbrain, below the level of the decorticate lesion).
    *   *Action:* It heavily facilitates the flexor motor neurons of the upper extremities. Because the red nucleus is intact but disconnected from cortical inhibition, it drives the characteristic **upper limb flexion**.
*   **Vestibulospinal tract & Reticulospinal tract**: 
    *   *Origin:* Medulla and pons (far below the lesion).
    *   *Action:* These medial motor pathways strongly facilitate the extensor motor neurons, predominantly in the lower extremities, to maintain posture against gravity. Without cortical modulation, these tracts drive the characteristic **lower limb extension**.

#### Summary of Pathway Imbalance

| Descending Tract | Origin | Status in Decorticate Preparation | Motor Effect |
| :--- | :--- | :--- | :--- |
| **Corticospinal tract** | Cerebral cortex | Transected (Lost) | Loss of voluntary control and cortical inhibition |
| **Rubrospinal tract** | Red nucleus (Midbrain) | Intact and Disinhibited | Drives **flexion** of the upper limbs |
| **Vestibulospinal tract** | Vestibular nuclei (Medulla/Pons)| Intact and Disinhibited | Drives **extension** of the lower limbs |
| **Reticulospinal tract** | Reticular formation | Intact and Disinhibited | Contributes to **extension** of the lower limbs |

---

### Clinical Significance

*   **Indicator of Lesion Level:** In human patients (e.g., following severe [[traumatic brain injury]], cerebral hemorrhage, or intracranial space occupying lesion), the presence of decorticate posturing indicates that the brainstem is likely still intact, but there is massive hemispheric or internal capsule damage. 
*   **Progression to Decerebrate:** If the brain damage worsens and causes uncal herniation or central herniation that compresses the midbrain (specifically destroying the red nucleus), the patient's posture will shift from decorticate rigidity (flexed arms) to [[decerebrate rigidity]] (extended arms). This is a sign of clinical deterioration and impending medullary failure.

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
