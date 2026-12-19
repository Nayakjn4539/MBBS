---
status: pending
tags: []
subject: Anatomy
topic: Cranial Nerves
up: 1023
---
# Facial Nerve

### General Features
The Facial nerve (Cranial Nerve VII) is a mixed nerve containing both motor and sensory roots (the sensory root is also called the *nervus intermedius* or nerve of Wrisberg). It is the nerve of the second pharyngeal arch and has the longest interosseous course of any cranial nerve. It is often referred to as the "queen of the face" as it controls the muscles of facial expression.

### Functional Columns and Nuclei
The facial nerve derives its fibers from four distinct functional columns located in the [[Pons]] and medulla:

| Functional Component | Nucleus | Function / Distribution |
| :--- | :--- | :--- |
| **Special Visceral Efferent (SVE)** | Motor nucleus of Facial nerve (Pons) | Motor supply to muscles of facial expression, stapedius, posterior belly of digastric, and stylohyoid (2nd arch derivatives). |
| **General Visceral Efferent (GVE)** | Superior salivatory nucleus & Lacrimatory nucleus | Preganglionic parasympathetic (secretomotor) fibers to lacrimal, nasal, palatine, submandibular, and sublingual glands. |
| **Special Visceral Afferent (SVA)** | Nucleus tractus solitarius (NTS) | Taste sensations from the anterior 2/3rd of the tongue and the palate. |
| **General Somatic Afferent (GSA)** | Spinal nucleus of trigeminal | General sensory fibers from the auricle, external acoustic meatus, and tympanic membrane. |

### Course and Relations
1. **Origin:** Emerges from the ventral aspect of the brainstem at the ponto-medullary junction, lateral to the abducent nerve (CN VI) and olive. 
2. **Internal Acoustic Meatus (IAM):** Both motor and sensory roots enter the IAM of the petrous temporal bone alongside the vestibulocochlear nerve (CN VIII).
3. **Intraosseous Course (Facial Canal):** 
   * **Labyrinthine part:** Runs laterally above the vestibule of the inner ear. Here it makes a sharp backward bend harboring the sensory Geniculate ganglion.
   * **Tympanic (Horizontal) part:** Runs backwards in the medial wall of the middle ear.
   * **Mastoid (Vertical) part:** Turns downwards to run in the posterior wall of the middle ear cavity.
4. **Exit:** Leaves the skull via the stylomastoid foramen.
5. **Extracranial Course:** Crosses the base of the styloid process and enters the posteromedial surface of the parotid gland. Within the gland, it runs superficial to the retromandibular vein and external carotid artery, dividing into its terminal branches in a radiating pattern known as the *pes anserinus*.

> [!warning] Diagram Alert
> Flowchart illustrating the intraosseous and extracranial course of the facial nerve from the brainstem to its terminal branches in the parotid gland

### Branches and Distribution
#### 1. Branches within the Facial Canal
* **Greater petrosal nerve:** Arises from the geniculate ganglion, carries secretomotor fibers. It joins the deep petrosal nerve to form the Vidian nerve, terminating in the [[Pterygopalatine ganglion]] (supplies lacrimal, nasal, and palatine glands).
* **Nerve to stapedius:** Arises opposite the pyramid of the middle ear to supply the stapedius muscle (dampens loud sounds).
* **Chorda tympani:** Arises 6 mm above the stylomastoid foramen. It crosses the tympanic membrane, exits the skull via the petrotympanic fissure, and joins the lingual nerve. It carries taste from the anterior 2/3rd of the tongue and secretomotor fibers to the submandibular ganglion (supplying submandibular and sublingual glands).

#### 2. Branches at Exit from Stylomastoid Foramen
* **Posterior auricular nerve:** Supplies the occipitalis and posterior auricular muscles.
* **Nerve to posterior belly of digastric.**
* **Nerve to stylohyoid.**

#### 3. Terminal Branches (within Parotid Gland)
These branches emerge from the anterior border of the parotid gland to supply the muscles of facial expression:
1. **Temporal:** Supplies frontalis, orbicularis oculi, and corrugator supercilii.
2. **Zygomatic:** Supplies orbicularis oculi and muscles of the upper lip.
3. **Buccal:** Supplies buccinator and upper lip muscles.
4. **Marginal mandibular:** Supplies muscles of the lower lip and chin.
5. **Cervical:** Supplies the platysma.

### Clinical Anatomy
#### Upper Motor Neuron (UMN) vs. Lower Motor Neuron (LMN) Lesions
* **UMN Lesion (Supranuclear):** Only the contralateral *lower quadrant* of the face is paralyzed. The upper half of the face (e.g., frontalis) is spared because the portion of the facial nucleus supplying the upper face receives bilateral cortical innervation.
* **LMN Lesion (Infranuclear / Bell's palsy):** Causes sudden, flaccid paralysis of the *entire ipsilateral half* of the face. Features include loss of forehead wrinkles, inability to close the eye, loss of nasolabial fold, and deviation of the angle of the mouth to the normal/unaffected side.

#### Level-Specific Lesion Manifestations
1. **At Stylomastoid Foramen:** Pure motor paralysis of facial muscles (Bell's palsy).
2. **Above Chorda Tympani:** Facial paralysis + loss of taste (anterior 2/3rd of tongue) + decreased salivation.
3. **Above Nerve to Stapedius:** All the above + *Hyperacusis* (normal sounds appear painfully loud due to paralysis of stapedius).
4. **At Geniculate Ganglion / IAM:** All the above + loss of lacrimation (dry eye) + potential involvement of CN VIII (deafness/vertigo).

#### Other Clinical Considerations
* **Newborn Facial Palsy:** The mastoid process is absent at birth, leaving the stylomastoid foramen superficial. The nerve is highly vulnerable to crushing injuries during forceps delivery.
* **Corneal Blink Reflex:** The facial nerve forms the efferent limb of the corneal reflex (closing the eyelids via orbicularis oculi), while the trigeminal nerve (V1) forms the afferent limb. 
* **Clinical Testing:** Ask the patient to look upwards without moving the head (tests Frontalis), tightly close the eyes against resistance (Orbicularis oculi), show teeth (Dilators of mouth), and whistle or puff cheeks (Buccinator).

### Mnemonics

**1. Terminal Branches of the Facial Nerve:**
***T*en *Z*ebras *B*it *M*y *C*at**
* **T**emporal
* **Z**ygomatic
* **B**uccal
* **M**arginal mandibular
* **C**ervical

**2. Features of Bell's Palsy:**
***BELL'S***
* **B**link reflex abnormal
* **E**ar ache
* **L**acrimation (deficient)
* **L**oss of taste in anterior 2/3rd of tongue
* **S**udden onset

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
