---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 1016
---
# Parasympathetic Nervous System

### Parasympathetic Nervous System: The Craniosacral Outflow

The parasympathetic nervous system is a primary division of the autonomic nervous system, primarily directed toward the conservation and restoration of the body's energy resources. It mediates the "rest and digest" physiological responses of the body, opposing the catabolic "fight or flight" responses of the sympathetic nervous system.

#### Anatomical Organization
*   **Origin:** Often referred to as the Craniosacral outflow, its preganglionic neurons originate from two distinct regions: the brainstem (traveling with cranial nerves III, VII, IX, and X) and the sacral segments S2–S4 of the spinal cord.
*   **Fiber Lengths:** The preganglionic fibers are very long, extending directly to terminal ganglia that are located close to, or embedded within, the walls of the target viscera. Consequently, the postganglionic fibers are very short. 
*   **Neurotransmitters:** The parasympathetic nerve endings are entirely cholinergic; [[Acetylcholine]] is the neurotransmitter released at both the preganglionic and postganglionic synaptic terminals.
*   **Action:** The physiological effects are discrete, localized, and isolated. This specificity occurs because a single parasympathetic preganglionic neuron synapses with relatively few postganglionic neurons, unlike the widespread discharge seen in the sympathetic system.

> [!warning] Diagram Alert
> anatomical pathways of the cranial and sacral parasympathetic outflows showing preganglionic and postganglionic fibers

#### Cranial Outflow
Preganglionic parasympathetic fibers travel via four specific cranial nerves. In the head and neck, they relay in four distinct peripheral parasympathetic ganglia before reaching their effector organs. Fibers traveling via the vagus nerve bypass these four head/neck ganglia and relay in terminal ganglia within the walls of the thoracic and abdominal viscera.

| Cranial Nerve | Associated Nucleus | Parasympathetic Ganglion | Target Organs & Muscles |
| :--- | :--- | :--- | :--- |
| **Oculomotor (CN III)** | Edinger-Westphal nucleus | Ciliary ganglion | Sphincter pupillae (constricts pupil) and Ciliaris muscle (lens accommodation). |
| **Facial (CN VII)** | Superior salivatory & Lacrimatory nuclei | Pterygopalatine & Submandibular ganglia | Lacrimal gland, nasal/palatal glands, submandibular, and sublingual salivary glands. |
| **Glossopharyngeal (CN IX)** | Inferior salivatory nucleus | Otic ganglion | Parotid salivary gland. |
| **Vagus (CN X)** | Dorsal nucleus of Vagus | Terminal ganglia in/near viscera | Heart, lungs, foregut, and midgut up to the right two-thirds of the transverse colon. |

#### Sacral Outflow
*   **Origin:** Preganglionic neurons are located in the lateral horn cells of spinal cord segments S2, S3, and S4.
*   **Course:** The myelinated axons exit the spinal cord through the anterior nerve roots and merge to form the Pelvic splanchnic nerves (also known as nervi erigentes).
*   **Distribution:** These fibers ascend or descend to join the inferior hypogastric (pelvic) plexuses, relaying in terminal ganglia situated on or within the visceral walls.
*   **Target Organs:** They innervate the distal one-third of the transverse colon, descending colon, pelvic colon, rectum, anal canal, urinary bladder, and the erectile tissues of the external genitalia.

#### Physiological Effects on Target Organs
*   **Eye:** Constricts the pupil (miosis) and increases lens curvature for near vision accommodation.
*   **Cardiovascular:** Slows the heart rate (bradycardia) and helps maintain a normal resting blood pressure.
*   **Respiratory:** Induces bronchoconstriction and increases the secretion of pulmonary and bronchial glands.
*   **Gastrointestinal:** Increases the secretory activity of digestive glands (salivary, gastric, pancreatic), enhances gut motility and peristalsis, and relaxes gastrointestinal sphincters to promote efficient digestion.
*   **Genitourinary:** Promotes emptying of the urinary bladder by contracting the detrusor muscle and relaxing the sphincter vesicae; mediates the engorgement and erection of male and female erectile tissues.
*   **Skin:** Unlike the sympathetic division, the parasympathetic system has absolutely *no* effect on the skin (it lacks sudomotor, pilomotor, and cutaneous vasomotor innervation).

#### Easy Mnemonics for Exams
*   To remember the specific **Cranial Nerves** that carry parasympathetic fibers, think of the year **1973** (CN **10, 9, 7, 3**).
*   To remember the four parasympathetic ganglia of the head and neck, think of the word **COPS**:
    *   **C**iliary
    *   **O**tic
    *   **P**terygopalatine
    *   **S**ubmandibular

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
