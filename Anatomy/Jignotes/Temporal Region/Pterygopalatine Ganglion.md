---
status: pending
tags: []
subject: Anatomy
topic: Temporal Region
up: 1152
---

# Pterygopalatine Ganglion

The pterygopalatine ganglion (also known as the *Sphenopalatine Ganglion*, *Meckel's Ganglion*, or the *Ganglion of Hay Fever*) is the largest peripheral parasympathetic ganglion in the human body. It serves as a major relay station for secretomotor fibers destined for the lacrimal gland and the mucous glands of the nasal cavity, paranasal sinuses, palate, and pharynx.

#### Location and Topography
*   **Location:** It is situated deeply within the [[pterygopalatine fossa]], positioned just below the [[maxillary nerve]] (V2), in front of the pterygoid canal, and lateral to the sphenopalatine foramen.
*   **Topographical Connection:** It is structurally suspended from and topographically related to the maxillary nerve via two ganglionic branches.
*   **Functional Connection:** It is functionally connected to the [[facial nerve]] (VII) via the greater petrosal nerve.

> [!warning] Diagram Alert
> roots branches and connections of the pterygopalatine ganglion

#### Roots of the Ganglion
The ganglion receives three distinct roots, but *only the parasympathetic fibers synapse (relay)* within the ganglion.

1.  **Parasympathetic (Secretomotor) Root:** 
    *   Derived from the nerve of the pterygoid canal (also known as the Vidian nerve). 
    *   Preganglionic parasympathetic fibers originate from the superior salivatory and lacrimatory nuclei in the pons. 
    *   *Pathway:* Facial nerve $\rightarrow$ Geniculate ganglion $\rightarrow$ Greater petrosal nerve $\rightarrow$ Joins deep petrosal nerve to form the nerve of the pterygoid canal $\rightarrow$ **Relays** in the pterygopalatine ganglion.
2.  **Sympathetic Root:**
    *   Derived from the deep petrosal nerve, which arises from the sympathetic plexus around the internal carotid artery. 
    *   Contains postganglionic sympathetic fibers that pass through the ganglion *without relaying* to provide vasomotor supply to the mucous membranes and glands.
3.  **Sensory Root:**
    *   Formed by two ganglionic branches descending from the maxillary nerve (V2).
    *   These general sensory fibers pass through the ganglion *without relaying* and are distributed to the orbit, palate, nasal cavity, and pharynx.

#### Branches and Distribution
The branches arising from the ganglion contain a mix of sensory, postganglionic parasympathetic, and postganglionic sympathetic fibers.

**Mnemonic:** **P**lease **N**ote **P**arasympathetics **L**eave **O**ften (**P**alatine, **N**asal, **P**haryngeal, **L**acrimal, **O**rbital)

| Branch Category | Specific Nerves | Distribution Area |
| :--- | :--- | :--- |
| **Palatine Branches** | Greater (anterior) palatine nerve <br> Lesser (posterior) palatine nerves | Mucous membranes and glands of the hard palate, soft palate, and palatine tonsil. |
| **Nasal Branches** | Nasopalatine nerve <br> Posterior superior lateral nasal nerves <br> Posterior superior medial nasal nerves | Mucous membranes and glands of the nasal septum and the lateral wall of the nasal cavity. |
| **Pharyngeal Branch** | Pharyngeal nerve | Passes through the palatovaginal canal to supply the mucosa and glands of the nasopharynx behind the auditory tube. |
| **Lacrimal Branch** | Communicating branch from zygomaticotemporal nerve | Travels a complex route to supply the [[lacrimal gland]]. |
| **Orbital Branches** | Fine orbital filaments | Enter the orbit via the inferior orbital fissure to supply the orbital periosteum and orbital muscle. |

*Note on the Lacrimal Secretomotor Pathway:* Postganglionic parasympathetic fibers leave the ganglion and join the maxillary nerve $\rightarrow$ pass into the zygomatic nerve $\rightarrow$ travel via the zygomaticotemporal nerve $\rightarrow$ jump through a communicating branch to the lacrimal nerve (V1) $\rightarrow$ finally supply the lacrimal gland.

#### Clinical Anatomy

*   **Ganglion of Hay Fever:** When this ganglion is irritated or infected (e.g., allergic rhinitis), it causes severe parasympathetic overstimulation. This leads to marked congestion and hypersecretion of the nasal, palatal, and pharyngeal mucous glands (runny nose) alongside profuse lacrimation (watering eyes). 
*   **Pterygopalatine Fossa Block:** For complex dental or maxillofacial surgical procedures, the maxillary nerve and the pterygopalatine ganglion can be effectively anesthetized. A needle is typically passed through the mandibular notch, directed medially through the infratemporal fossa, and advanced through the pterygomaxillary fissure into the pterygopalatine fossa.
*   **Referred Pain:** Due to its vast sensory distribution via V2, pathologies involving the ganglion or pterygopalatine fossa can cause pain referred to the upper teeth, palate, nasal cavity, and the mid-face.

# Anatomy # HeadAndNeck # PterygopalatineGanglion # CranialNerves # Neuroanatomy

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
