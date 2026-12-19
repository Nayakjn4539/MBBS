---
status: pending
tags: []
subject: Anatomy
topic: Cranial Nerves
up: 1019
---
# Occulomotor Nerve

### Functional Components
The Oculomotor nerve (Cranial Nerve III) is a major motor nerve of the eye that contains three distinct functional components:

| Functional Component | Abbreviation | Function |
| :--- | :---: | :--- |
| **General Somatic Efferent** | GSE | Motor supply to the extraocular muscles (except lateral rectus and superior oblique). Elevates upper eyelid, turns eyeball upward, downward, and medially. |
| **General Visceral Efferent** | GVE | Parasympathetic supply to intraocular muscles (sphincter pupillae and ciliaris) via the [[ciliary ganglion]] for pupillary constriction and accommodation. |
| **General Somatic Afferent** | GSA | Carries proprioceptive impulses from the extraocular muscles to the mesencephalic nucleus of the trigeminal nerve. |

### Nuclei of the Oculomotor Nerve
The oculomotor nerve arises from two main nuclei situated in the [[midbrain]] at the level of the superior colliculus:

*   **Main Motor Nucleus (GSE)**: Located in the ventromedial part of the central gray matter. It supplies all extraocular muscles except the superior oblique and lateral rectus. The nucleus has specific sub-regions corresponding to individual muscles (e.g., dorsolateral to the inferior rectus, intermediate to the inferior oblique, ventromedial to the medial rectus).
*   **Edinger-Westphal Nucleus (GVE)**: The parasympathetic nucleus situated posterior/dorsal to the main motor nucleus. It provides preganglionic parasympathetic fibers that synapse in the ciliary ganglion to control the sphincter pupillae and ciliaris muscles.

> [!warning] Diagram Alert
> Transverse section of the midbrain at the level of the superior colliculus showing the oculomotor and Edinger-Westphal nuclei

### Course and Relations
1.  **Origin**: The nerve fibers pass anteriorly through the red nucleus and emerge from the ventral aspect of the midbrain in the interpeduncular fossa.
2.  **Cisternal Course**: Upon exiting the brainstem, the nerve passes strictly between two major arteries: the **posterior cerebral artery** and the **superior cerebellar artery**. 
3.  **Cavernous Sinus**: It pierces the dura mater and runs forward in the lateral wall of the [[cavernous sinus]], positioned superior to the trochlear nerve.
4.  **Orbital Course**: The nerve divides into a superior and an inferior division just before it enters the orbit through the superior orbital fissure, passing within the common tendinous ring.

### Branches and Distribution
Within the orbit, the nerve distributes via its two divisions:

*   **Superior Division**: 
    *   Passes above the optic nerve.
    *   Supplies the **superior rectus** and the **levator palpebrae superioris** muscles.
*   **Inferior Division**: 
    *   Larger than the superior division.
    *   Supplies the **medial rectus**, **inferior rectus**, and **inferior oblique** muscles.
    *   Gives off a thick, short motor (parasympathetic) root to the ciliary ganglion from the nerve supplying the inferior oblique. This root carries preganglionic parasympathetic fibers to innervate the ciliaris and sphincter pupillae muscles.

> [!warning] Diagram Alert
> Course and distribution of the oculomotor nerve from midbrain to the extraocular muscles

### Clinical Anatomy
Lesions of the oculomotor nerve produce a highly characteristic set of clinical signs:

#### Oculomotor Nerve Palsy (Third Nerve Palsy)
A complete lesion of the oculomotor nerve results in:
*   **Ptosis**: Drooping of the upper eyelid due to paralysis of the levator palpebrae superioris.
*   **"Down and Out" Eye**: The eyeball deviates downward and outward (laterally) because of the unopposed action of the lateral rectus (CN VI) and superior oblique (CN IV) muscles.
*   **Dilated Pupil**: Due to the paralysis of the sphincter pupillae (parasympathetic loss), the dilator pupillae (sympathetic control) acts unopposed. 
*   **Loss of Reflexes**: Absence of both the direct and consensual light reflexes, as well as the accommodation reflex.

#### Brainstem Syndromes Involving CN III
*   **Weber's Syndrome**: A vascular lesion in the crus cerebri of the midbrain involving the oculomotor nerve fascicles and the corticospinal tract. Features include ipsilateral CN III palsy and contralateral hemiplegia.
*   **Benedikt's Syndrome**: A lesion in the tegmentum of the midbrain involving the CN III fascicles, medial lemniscus, and red nucleus. Features include ipsilateral CN III palsy, contralateral loss of proprioception, and contralateral intention tremors/athetosis.

#### Aneurysm Compression
Because of its intimate relationship with the posterior cerebral and superior cerebellar arteries, the oculomotor nerve is highly susceptible to compression from an aneurysm arising from these vessels or from the posterior communicating artery. This is a surgical emergency and typically presents with a painful CN III palsy with early pupillary involvement (dilated pupil).

### Mnemonic
**Extraocular Muscle Innervation**:
**"LR6 SO4 Rest 3"**
*   **L**ateral **R**ectus is supplied by cranial nerve **6** (Abducent)
*   **S**uperior **O**blique is supplied by cranial nerve **4** (Trochlear)
*   All the **Rest** of the extraocular muscles are supplied by cranial nerve **3** (Oculomotor).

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
