---
status: pending
tags: []
subject: Anatomy
topic: Cranial Nerves
up: 1025
---
# Glossopharyngeal Nerve

### **Glossopharyngeal Nerve (Cranial Nerve IX)**

The Glossopharyngeal nerve (CN IX) is a mixed cranial nerve containing both motor and sensory fibers. It is the nerve of the third pharyngeal arch and is primarily responsible for the sensory innervation of the pharynx, the posterior third of the tongue, and the autonomic innervation of the parotid gland.

#### **Functional Components and Nuclei**
The glossopharyngeal nerve possesses five distinct functional components, each associated with a specific brainstem nucleus.

| Functional Component | Nucleus in Brainstem | Function / Distribution |
| :--- | :--- | :--- |
| **Special Visceral Efferent (SVE)** | [[Nucleus ambiguus]] | **Motor:** Supplies the stylopharyngeus muscle (derived from the 3rd pharyngeal arch). |
| **General Visceral Efferent (GVE)** | Inferior salivatory nucleus | **Parasympathetic (Secretomotor):** Provides preganglionic fibers to the otic ganglion to supply the [[Parotid gland]]. |
| **General Visceral Afferent (GVA)** | Nucleus tractus solitarius (lower part) | **Visceral Sensation:** Carries general sensation from the tonsil, pharynx, posterior 1/3 of the tongue, Carotid sinus (baroreceptor), and carotid body (chemoreceptor). |
| **Special Visceral Afferent (SVA)** | Nucleus tractus solitarius (upper part) | **Special Sensation:** Carries taste sensations from the posterior 1/3 of the tongue, including the circumvallate papillae. |
| **General Somatic Afferent (GSA)** | Spinal nucleus of trigeminal nerve | **General Sensation:** Sensation from the middle ear, mastoid antrum, and eustachian tube. |

> [!warning] Diagram Alert
> functional components and brainstem nuclei of the glossopharyngeal nerve

#### **Origin and Course**
1. **Brainstem Exit:** The nerve emerges from the upper part of the medulla oblongata as a series of 3 to 4 rootlets attached to the posterolateral sulcus, specifically in the groove between the olive and the inferior cerebellar peduncle.
2. **Cranial Exit:** It runs laterally in the posterior cranial fossa and exits the skull through the anterior part of the Jugular foramen. Inside the foramen, it possesses two sensory ganglia: a smaller *superior ganglion* and a larger *inferior ganglion*.
3. **Course in the Neck:** 
   * As it exits the skull, it descends between the internal jugular vein and the internal carotid artery.
   * It passes deep to the styloid process and its attached muscles.
   * It curves forward, winding around the lateral aspect of the stylopharyngeus muscle.
   * Finally, it passes between the superior and middle constrictor muscles of the pharynx to reach the side of the pharynx and the posterior third of the tongue.

> [!warning] Diagram Alert
> course and relations of the glossopharyngeal nerve from the medulla to the posterior tongue and pharynx

#### **Branches and Distribution**

To remember the major branches of the Glossopharyngeal Nerve, use this easy mnemonic: 
**T**hree **C**razy **P**rofessors **M**ake **T**errible **L**earners 
(*Tympanic, Carotid, Pharyngeal, Muscular, Tonsillar, Lingual*)

*   **Tympanic Branch (Jacobson’s Nerve):** Arises from the inferior ganglion, enters the middle ear cavity, and forms the Tympanic plexus with sympathetic fibers. It provides sensory supply to the middle ear, mastoid antrum, and auditory tube. It gives off the *lesser petrosal nerve*, which carries preganglionic secretomotor fibers to the otic ganglion for the parotid gland.
*   **Carotid Nerve:** Descends along the internal carotid artery to supply the carotid body (chemoreceptor measuring O2/CO2) and the carotid sinus (baroreceptor monitoring blood pressure).
*   **Pharyngeal Branches:** 3-4 filaments that unite with the pharyngeal branch of the vagus nerve and sympathetic fibers to form the pharyngeal plexus on the middle constrictor muscle. They supply sensory innervation to the mucosa of the pharynx.
*   **Muscular Branch:** Provides motor innervation solely to the stylopharyngeus muscle.
*   **Tonsillar Branches:** Form a plexus around the palatine tonsil to supply sensory fibers to the tonsils, soft palate, and fauces.
*   **Lingual Branches:** The terminal branches that supply the posterior one-third of the tongue (including circumvallate papillae) with both general sensation (touch, pain, temperature) and special sensation (taste).

#### **Clinical Anatomy (Applied Aspect)**

*   **Gag Reflex (Pharyngeal Reflex):** The glossopharyngeal nerve forms the *afferent (sensory) limb* of the gag reflex, while the vagus nerve (CN X) forms the efferent (motor) limb. Testing the gag reflex by touching the posterior pharyngeal wall clinically evaluates CN IX.
*   **Glossopharyngeal Nerve Lesions:** Isolated lesions are rare but can occur due to jugular foramen syndrome (tumor or trauma). Symptoms include:
    *   Loss of the gag reflex.
    *   Loss of taste and general sensation in the posterior 1/3 of the tongue.
    *   Loss of sensation in the pharynx, tonsils, and fauces.
    *   Decreased salivation from the parotid gland.
    *   Mild dysphagia (due to stylopharyngeus paralysis).
*   **Glossopharyngeal Neuralgia:** Characterized by sudden, short, excruciating attacks of stabbing pain localized to the root of the tongue, throat, or tonsillar area. The pain is typically triggered by swallowing, chewing, coughing, or talking. 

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
