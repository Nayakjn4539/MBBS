---
status: pending
tags: []
subject: Physiology
topic: Miscellaneous
up: 1534
---

# Decerebrate preparation

### Definition and Procedure
A decerebrate preparation is an experimental neurophysiological model used to study the integration of posture and movement. The procedure, called decerebration, is achieved by performing a midcollicular transection—a surgical section through the midbrain at the intercollicular level, specifically between the superior colliculi and inferior colliculi. 

This transection isolates the forebrain from the brainstem and spinal cord, effectively interrupting some descending motor pathways while leaving others perfectly intact.

> [!warning] Diagram Alert
> sagittal section of the brain showing the level of midcollicular transection and the resulting isolation of the lower brainstem and spinal cord from the cerebral cortex and basal ganglia

### Neuroanatomical Basis
The midcollicular transection drastically alters the balance of motor signals descending to the spinal cord. 

| Status of Pathway | Specific Pathways / Structures | Consequence |
| :--- | :--- | :--- |
| **Interrupted (Severed)** | Corticospinal tract, corticorubral fibers, corticoreticular fibers | Loss of higher cortical inhibitory control over lower motor centers. |
| **Intact (Preserved)** | Pontine reticular system, medullary reticular system, vestibular nuclei, vestibulospinal tract | Unopposed excitatory output to the spinal cord, specifically targeting antigravity muscles. |

### Hallmarks and Clinical Features
The classic manifestation of a decerebrate preparation is the development of [[decerebrate rigidity]] (often referred to as an "exaggerated standing" posture). This rigidity does not occur in all muscles equally but is heavily localized to the antigravity muscles.

*   **Posture Characteristics:**
    *   **Head and neck:** Hyperextended.
    *   **Trunk:** Extended (opisthotonos).
    *   **Upper extremities:** Rigidly extended, with fingers and forearms intensely pronated.
    *   **Lower extremities:** Rigidly extended with inward pointed toes (plantar flexion).
*   **Reflex Alterations:**
    *   Marked exaggeration of the [[stretch reflex]].
    *   Suppression of the flexion reflex.
    *   Severe hypertonia (spastic rigidity).

> **Mnemonic:** 
> Think of **dEcErEbratE** posturing: The letter **E** is dominant. Therefore, expect **E**xtension of all four **E**xtremities.

### Mechanism of Decerebrate Rigidity
The development of decerebrate rigidity is fundamentally a release phenomenon—a disruption of the normal balance between inhibitory and excitatory currents.

1.  **Loss of Cortical Inhibition:** The transection removes the normal inhibitory drive from the cerebral cortex and [[basal ganglia]] that usually modulates brainstem motor centers.
2.  **Unopposed Excitation:** The pontine reticular formation and the vestibular system (which naturally facilitate extension) are released from higher inhibitory control.
3.  **Spinal Motor Neuron Hyperactivity:** These intact brainstem centers send massive, continuous excitatory signals down the reticulospinal tract and vestibulospinal tract.
4.  **Gamma Motor Neuron Drive:** The excitatory descending signals primarily target the [[gamma motor neurons]] in the ventral horn of the spinal cord. This significantly increases the sensitivity of the [[muscle spindle]], driving excessive reflex activation of [[alpha motor neurons]] that innervate the extensor muscles.

### Clinical Correlates in Humans
While the decerebrate preparation is an experimental animal model, an equivalent phenomenon occurs in humans suffering from catastrophic brain injury.

*   **Etiology:** Space-occupying lesions (like severe intracranial hemorrhage, brain tumor, or [[cerebral edema]]) can cause a downward uncal herniation or central herniation. This physically compresses or damages the midbrain and effectively mimics a midcollicular transection.
*   **Clinical Presentation:**
    *   The patient becomes comatose.
    *   Decerebrate posturing occurs (either spontaneously or in response to a noxious stimulus).
    *   Pupils become fixed and dilated due to compression of cranial nerve III.
    *   As herniation progresses down the brainstem, respiratory patterns alter (e.g., [[Cheyne-Stokes respiration]]) and can eventually lead to apnea if the medulla is compressed.
*   **Prognosis:** The appearance of decerebrate rigidity in a clinical setting implies severe brainstem damage and carries a very poor prognosis.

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
