---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 960
---
# Occulommotor Nucleus

### Oculomotor Nucleus (CN III)

#### Location and Topography
* Located in the **midbrain** at the level of the superior colliculus.
* Situated within the **central gray matter**, lying anterior to the cerebral aqueduct.
* Positioned immediately posterior to the [[medial longitudinal fasciculus]] (MLF).
* The efferent nerve fibers pass anteriorly from the nucleus, traverse through and around the **red nucleus**, and exit the brainstem ventrally through the **interpeduncular fossa**.

#### Functional Columns and Components
The oculomotor nuclear complex contains two distinct functional columns that serve different muscle groups of the eye:
1. **General Somatic Efferent (GSE):** Supplies the skeletal (extrinsic) muscles of the eyeball (superior rectus, inferior rectus, medial rectus, and inferior oblique) and the levator palpebrae superioris.
2. **General Visceral Efferent (GVE):** Comprises the Edinger-Westphal nucleus, which provides preganglionic parasympathetic fibers to the intrinsic smooth muscles of the eye.

#### The Nuclear Complex
The main somatic motor nucleus is subdivided into specific cell groups, each responsible for innervating a distinct extraocular muscle. 

| Sub-nucleus | Target Muscle | Primary Function/Action |
| :--- | :--- | :--- |
| **Dorsolateral** | Inferior rectus | Depression and extorsion |
| **Intermediate** | Inferior oblique | Elevation and extorsion |
| **Ventromedial** | Medial rectus | Adduction |
| **Caudal central** | Levator palpebrae superioris | Elevation of the upper eyelid |
| **Median raphe** | Superior rectus | Elevation and intorsion |
| **Edinger-Westphal (Accessory)** | Sphincter pupillae & Ciliaris | Pupillary constriction & visual accommodation |

#### Neural Connections
* **Afferent Pathways:**
  * **Corticonuclear (corticobulbar) fibers:** Provide bilateral voluntary control to the motor nucleus (except for the portion supplying the levator palpebrae superioris, which is mostly contralateral).
  * **Tectobulbar tract:** Carries visual reflex information from the superior colliculus for visuoprotective reflexes.
  * **Pretectal nucleus:** Sends fibers directly to the Edinger-Westphal nucleus for the mediation of *direct and consensual pupillary light reflexes*.
  * **Medial Longitudinal Fasciculus (MLF):** Connects the oculomotor nucleus with the trochlear (IV), abducent (VI), and vestibulocochlear (VIII) nerve nuclei to seamlessly coordinate head and eye movements.
* **Efferent Pathways:**
  * Somatic motor fibers travel directly to the extraocular muscles.
  * Parasympathetic fibers synapse in the **ciliary ganglion**, with postganglionic short ciliary nerves reaching the sphincter pupillae and ciliary muscles.

> [!warning] Diagram Alert
> Transverse section of the midbrain at the level of the superior colliculus showing the central gray matter, oculomotor nucleus, Edinger-Westphal nucleus, red nucleus, and emerging oculomotor nerve fibers passing through the crus cerebri

#### Clinical Anatomy
Lesions affecting the oculomotor nucleus or its emerging fibers lead to distinct, localizing clinical presentations:

* **Oculomotor Nerve Palsy (Complete Third Nerve Palsy):**
  * **Ptosis:** Drooping of the upper eyelid due to paralysis of the levator palpebrae superioris.
  * **"Down and Out" Eye:** The eyeball deviates laterally and downward due to the unopposed actions of the lateral rectus (CN VI) and superior oblique (CN IV) muscles.
  * **Dilated Pupil (Mydriasis):** Loss of parasympathetic tone from the Edinger-Westphal nucleus leads to unopposed sympathetic dilator action.
  * **Loss of Reflexes:** Absent pupillary light reflex and accommodation reflex.
* **Midbrain Syndromes involving CN III:**
  * Weber's syndrome: Caused by an infarction of the crus cerebri (involving the corticospinal tract and CN III fibers). Presents with *ipsilateral* oculomotor palsy and *contralateral* hemiplegia.
  * Benedikt's syndrome: A lesion in the tegmentum of the midbrain involving the red nucleus, [[medial lemniscus]], and CN III fibers. Results in *ipsilateral* oculomotor palsy, *contralateral* loss of fine touch/proprioception, and *contralateral* involuntary movements (tremors/ataxia).

#### Mnemonic
To easily remember the extraocular muscle nerve supply, use this chemical-formula-like mnemonic:
**LR6 - SO4 - Rest are 3**
* **L**ateral **R**ectus = CN VI (Abducent)
* **S**uperior **O**blique = CN IV (Trochlear)
* **Rest** of the muscles = CN III (Oculomotor)

To remember the parasympathetic functions of the Edinger-Westphal component:
**C**ats **S**ee **A**ll
* **C**iliaris muscle (Accommodation)
* **S**phincter pupillae (Constriction of pupil)
* **A**ccommodation reflex 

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
