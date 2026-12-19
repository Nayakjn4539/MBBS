---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 966
---
# Nucleus of Facial Nerve

### Anatomical Location and Organization
The facial nerve (Cranial Nerve VII) contains multiple functional components. Its nuclei are situated within the reticular formation of the lower part of the pons. The term "nucleus of the facial nerve" primarily refers to its **main motor nucleus**, though it shares other nuclei for its autonomic and sensory functions.

**Functional Columns and Associated Nuclei**

| Functional Component | Associated Nucleus | Innervation Target |
| :--- | :--- | :--- |
| **Special Visceral Efferent (SVE) / Branchial Efferent (BE)** | **Main Motor Nucleus of Facial Nerve** | Muscles of facial expression, stapedius, posterior belly of digastric, stylohyoid. |
| **General Visceral Efferent (GVE)** | **Superior Salivatory Nucleus** | Parasympathetic secretomotor supply to lacrimal, submandibular, sublingual, nasal, and palatine glands. |
| **Special Visceral Afferent (SVA)** | **Nucleus Tractus Solitarius (upper part)** | Taste sensations from the anterior two-thirds of the tongue (via chorda tympani) and palate. |
| **General Somatic Afferent (GSA)** | **Spinal Nucleus of Trigeminal Nerve** | General sensations (pain, touch, temperature) from the auricle and external acoustic meatus. |

### The Main Motor Nucleus of the Facial Nerve
The main motor nucleus is located deep within the reticular formation of the lower pons. 

#### Internal Course of Motor Fibers (The Internal Genu)
The motor fibers of the facial nerve exhibit a very characteristic and highly tested anatomical course within the brainstem:
1. The fibers initially travel dorsally and medially towards the floor of the fourth ventricle.
2. They loop prominently around the dorsal aspect of the [[abducent nucleus]] (CN VI). 
3. This arching loop creates a visible surface elevation on the floor of the fourth ventricle known as the facial colliculus.
4. After looping, the fibers course ventrolaterally to exit the brainstem at the pontomedullary junction, emerging between the olive and the inferior cerebellar peduncle.

> [!warning] Diagram Alert
> internal course of the facial nerve looping around the abducent nucleus forming the facial colliculus

#### Corticonuclear (Upper Motor Neuron) Control
Understanding the cortical control of the facial motor nucleus is paramount for clinical diagnosis. The motor nucleus is divided functionally into two halves:
*   **Upper Half of the Face:** The portion of the nucleus supplying the muscles of the upper half of the face (e.g., frontalis, orbicularis oculi) receives corticonuclear fibers from **both** cerebral hemispheres (bilateral representation).
*   **Lower Half of the Face:** The portion of the nucleus supplying the muscles of the lower half of the face (e.g., buccinator, orbicularis oris) receives corticonuclear fibers **only from the contralateral** cerebral hemisphere.

---

### Terminal Branches of the Facial Nerve 
Once the facial nerve exits the stylomastoid foramen, it gives off branches to the posterior belly of the digastric, stylohyoid, and occipitalis, and then enters the parotid gland. Within the gland, it divides into its five terminal branches to supply the facial muscles:

**Mnemonic to remember the terminal branches:**
"*Ten Zebras Bit My Cat*"
*   **T**emporal
*   **Z**ygomatic
*   **B**uccal
*   **M**arginal mandibular
*   **C**ervical

---

### Clinical Anatomy

#### Upper Motor Neuron (UMN) vs. Lower Motor Neuron (LMN) Lesions
Because of the distinct corticonuclear innervation pattern, evaluating facial paralysis easily identifies whether a lesion is central or peripheral.

| Type of Lesion | Affected Region of Face | Clinical Presentation |
| :--- | :--- | :--- |
| **UMN Lesion** (e.g., Stroke in internal capsule) | **Contralateral** lower quadrant of the face. | Paralysis of the lower face. The upper face (forehead wrinkling, eye closure) is spared due to bilateral cortical innervation. |
| **LMN Lesion** (e.g., Bell's palsy) | **Ipsilateral** entire half of the face (upper and lower quadrants). | Complete facial paralysis on one side. Disappearance of nasolabial fold, inability to close the eye, loss of forehead wrinkles, and drooping of the corner of the mouth. |

#### Associated Brainstem Syndromes
*   **Millard-Gubler Syndrome:** A pontine lesion (often due to vascular occlusion) that damages the facial nerve fibers, the abducent nerve fibers, and the corticospinal tract. This results in ipsilateral facial paralysis, ipsilateral lateral rectus palsy (medial strabismus), and contralateral hemiplegia.
*   **Foville's Syndrome:** Involvement of the pontine paramedian reticular formation along with the facial nerve and corticospinal tract, leading to ipsilateral facial paralysis, contralateral hemiplegia, and paralysis of conjugate gaze to the side of the lesion.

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
