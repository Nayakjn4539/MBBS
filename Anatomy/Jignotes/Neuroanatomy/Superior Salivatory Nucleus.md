---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 970
---
# Superior Salivatory Nucleus

#### Location and Functional Component
The **Superior Salivatory Nucleus** is a collection of parasympathetic neurons situated in the brainstem.
*   **Location:** It lies in the **lower part of the pons**, located just above the inferior salivatory nucleus and dorsomedial to the motor nucleus of the facial nerve.
*   **Functional Column:** It belongs to the **General Visceral Efferent (GVE)** column. 
*   **Associated Nerve:** It provides the preganglionic parasympathetic (secretomotor) fibers for the [[Facial nerve]] (Cranial Nerve VII), specifically traveling through its sensory and autonomic root known as the **nervus intermedius** (nerve of Wrisberg).

#### Target Organs
This nucleus is responsible for the secretomotor innervation to almost all major glands of the head and face, *except* the parotid gland (which is supplied by the inferior salivatory nucleus).
*   **Major Salivary Glands:** Submandibular and Sublingual glands.
*   **Tear Glands:** Lacrimal gland (the specific caudal part of the superior salivatory nucleus projecting here is often functionally distinguished as the *lacrimatory nucleus*).
*   **Minor Mucous Glands:** Glands of the nasal cavity, palate, and pharynx.

#### Anatomical Course and Pathways
The efferent fibers from the superior salivatory nucleus split into two distinct pathways to reach their respective peripheral parasympathetic ganglia:

**1. Pathway to the Submandibular and Sublingual Glands**
*   Preganglionic fibers originate in the superior salivatory nucleus.
*   They exit the brainstem via the nervus intermedius and join the main trunk of the facial nerve.
*   The fibers pass *through* the geniculate ganglion (without synapsing) and travel via the **chorda tympani nerve**.
*   The chorda tympani exits the middle ear and joins the [[lingual nerve]] in the infratemporal fossa.
*   The preganglionic fibers synapse in the [[submandibular ganglion]], which is suspended from the lingual nerve.
*   *Postganglionic fibers* then distribute directly to the submandibular and sublingual salivary glands to stimulate viscous and serous saliva secretion.

**2. Pathway to the Lacrimal, Nasal, and Palatal Glands**
*   Preganglionic fibers originate from the lacrimatory portion of the nucleus.
*   Fibers travel via the nervus intermedius and the facial nerve trunk to the geniculate ganglion.
*   From the geniculate ganglion, they branch off as the greater petrosal nerve.
*   The greater petrosal nerve joins the deep petrosal nerve (carrying postganglionic sympathetic fibers) to form the **nerve of the pterygoid canal (Vidian nerve)**.
*   The Vidian nerve enters the pterygopalatine fossa, where the preganglionic parasympathetic fibers synapse in the [[pterygopalatine ganglion]].
*   *Postganglionic fibers* hitchhike on branches of the maxillary nerve (V2):
    *   To the **lacrimal gland**: via the zygomatic nerve to the zygomaticotemporal nerve, finally communicating with the lacrimal nerve.
    *   To the **nasal and palatal glands**: via the greater/lesser palatine and nasal nerves.

> [!warning] Diagram Alert
> pathway of the superior salivatory nucleus showing its parasympathetic connections to various head and neck glands

#### Summary of Superior Salivatory Nucleus Relays

| Cranial Nerve Branch | Intervening Ganglion | Target Organ / Gland |
| :--- | :--- | :--- |
| **Chorda Tympani Nerve** | Submandibular ganglion | Submandibular & Sublingual glands |
| **Greater Petrosal Nerve** | Pterygopalatine ganglion | Lacrimal, Nasal, & Palatine glands |

#### Applied Anatomy
*   **Facial Nerve Lesions:** A lesion of the facial nerve proximal to the geniculate ganglion (e.g., at the internal acoustic meatus) will disrupt the outflow from the superior salivatory nucleus. This leads to a loss of reflex lacrimation (dry eye) and severely reduced salivation.
*   **Frey's Syndrome:** Abnormal regeneration of secretomotor fibers following parotid gland surgery can result in parasympathetic fibers of the auriculotemporal nerve crossing over to innervate sweat glands. While Frey's primarily involves the inferior salivatory nucleus, damage to branches communicating with the superior salivatory pathways (like the chorda tympani) can also result in localized dysautonomia.

#### Mnemonic
To remember the glands supplied by the Superior Salivatory Nucleus, think of: 
***S*uper *S*aliva *L*acks *N*o *P*ower**
*   **S**uperior Salivatory Nucleus
*   **S**ubmandibular & **S**ublingual glands
*   **L**acrimal gland
*   **N**asal glands
*   **P**alatal glands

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
