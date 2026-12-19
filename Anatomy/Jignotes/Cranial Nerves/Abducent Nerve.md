---
status: pending
tags: []
subject: Anatomy
topic: Cranial Nerves
up: 1022
---
# Abducent Nerve

### Functional Components and Nuclei
*   **General Somatic Efferent (GSE):** Provides pure motor innervation to the lateral rectus muscle for the abduction (lateral movement) of the eyeball.
*   **General Somatic Afferent (GSA):** Carries proprioceptive impulses from the muscle fibers of the lateral rectus. These sensory fibers bypass the abducent nucleus and terminate in the mesencephalic nucleus of the trigeminal nerve (CN V).

| Functional Component | Nucleus | Function |
| :--- | :--- | :--- |
| **GSE** | Abducent nucleus | Motor supply to the lateral rectus muscle |
| **GSA** | Mesencephalic nucleus of CN V | Proprioception from the lateral rectus muscle |

### Nucleus of the Abducent Nerve
*   **Location:** Situated in the upper part of the floor of the fourth ventricle, located in the lower pons.
*   **Relations:**
    *   *Ventral/Medial:* Closely related to the medial longitudinal fasciculus (MLF).
    *   *Dorsal:* The fibers of the facial nerve (CN VII) loop and wind around the dorsal aspect of the abducent nucleus. This looping creates a distinct surface elevation on the floor of the fourth ventricle known as the facial colliculus.

> [!warning] Diagram Alert
> transverse section of the lower pons showing the abducent nucleus and the looping fibers of the facial nerve forming the facial colliculus

### Course and Relations
The abducent nerve has the **longest intradural course** of all the cranial nerves, making it highly vulnerable to stretching and compression.

1.  **Brainstem Emergence:** The nerve emerges from the ventral aspect of the brainstem at the pontomedullary junction, specifically between the lower border of the pons and the pyramid of the medulla oblongata.
2.  **Cranial Cavity:**
    *   It courses anteriorly, passing through the cisterna pontis.
    *   It pierces the inner dural layer and runs through a bow-shaped bony-dural canal known as **Dorello's canal** (within the inferior venous compartment of the petroclival venous confluence).
    *   It then bends sharply across the upper border of the petrous part of the temporal bone.
3.  **Cavernous Sinus:**
    *   The nerve enters the [[cavernous sinus]] and runs horizontally forward.
    *   *Crucial Relation:* Within the sinus, the abducent nerve lies centrally, directly **lateral to the internal carotid artery**. This is unique, as the other cranial nerves in this region (CN III, CN IV, V1, and V2) are embedded in the lateral dural wall of the sinus.
4.  **Orbit:**
    *   It enters the orbit through the inferomedial part of the superior orbital fissure, passing strictly within the common tendinous ring (Annulus of Zinn).
    *   It passes forwards to enter the medial (ocular) surface of the lateral rectus muscle to innervate it.

> [!warning] Diagram Alert
> coronal section of the cavernous sinus illustrating the abducent nerve positioned freely in the sinus, immediately lateral to the internal carotid artery

### Muscle Innervated
*   **Lateral Rectus:** The sole muscle supplied by the abducent nerve. Its primary action is to abduct the eyeball (turn the eye outward, away from the midline).

> **Mnemonic for Extraocular Muscle Innervation:**
> **LR6 SO4 Rest 3**
> **L**ateral **R**ectus = CN **6** (Abducent)
> **S**uperior **O**blique = CN **4** (Trochlear)
> All the **Rest** = CN **3** (Oculomotor)

### Clinical Anatomy and Applied Aspects
*   **Abducent Nerve Palsy (CN VI Palsy):**
    *   Results in complete or partial paralysis of the lateral rectus muscle.
    *   **Medial Squint (Strabismus):** The affected eye rests in a medially deviated position. This occurs due to the unopposed pulling action of the intact medial rectus muscle (supplied by CN III).
    *   **Diplopia (Double Vision):** The patient experiences horizontal double vision that prominently worsens when attempting to look towards the paralyzed side (lateral gaze palsy).
*   **False Localizing Sign:** Because of its exceptionally long intradural course and its sharp downward bend over the petrous temporal bone, the abducent nerve is frequently stretched by a downward shift of the brainstem in cases of generalized **raised intracranial pressure (ICP)**. Therefore, a CN VI palsy can occur secondary to a distant space-occupying lesion (like a supratentorial tumor), acting as a misleading "false localizing sign."
*   **Facial Colliculus Syndrome:** A structural lesion in the lower pons affecting the facial colliculus will damage both the abducent nucleus and the internal genu of the facial nerve. This yields an ipsilateral lateral rectus palsy combined with ipsilateral lower motor neuron facial paralysis.
*   **Cavernous Sinus Lesions:** Pathologies within the cavernous sinus, such as an internal carotid artery aneurysm or cavernous sinus thrombosis, frequently present with an early abducent nerve palsy because the nerve lies freely next to the artery, lacking the protection of the dural wall.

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
