---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 969
---
# Edinger Westphal Nucleus

### Location and Topography
The Edinger-Westphal nucleus is a critical parasympathetic center located in the central nervous system. 
* It is situated in the [[Midbrain]] at the level of the superior colliculus.
* Topographically, it lies in the central gray matter close to the median plane, situated just posterior to the medial longitudinal fasciculus and adjacent to the main somatic motor nucleus of the Oculomotor nerve (CN III).

### Functional Component
This nucleus provides the autonomic motor control for the eye. 
* It contains **General Visceral Efferent (GVE)** fibers, which act as the preganglionic parasympathetic outflow for the oculomotor nerve. 

### Dichotomous Anatomical Division
Recent structural and functional evaluations have established that the Edinger-Westphal complex is actually comprised of two distinct parts:
1. **Preganglionic Nucleus:** Projects exclusively to the ciliary ganglion to mediate ocular functions. 
2. **Centrally Projecting Nucleus:** Projects to a variety of central nervous system targets and does not communicate with the ciliary pathways.

> [!warning] Diagram Alert
> neural pathway showing the preganglionic and postganglionic parasympathetic fibers from the Edinger-Westphal nucleus to the eye

### Neural Pathway and Connections
The parasympathetic outflow follows a highly specific pathway to reach its target end-organs in the eyeball. 
1. **Afferent Input:** The nucleus receives its afferent fibers from the pretectal nucleus, which is the relay center for the direct and consensual pupillary light reflexes.
2. **Efferent Preganglionic Course:** The preganglionic parasympathetic fibers arise from the Edinger-Westphal nucleus, travel within the trunk of the oculomotor nerve (CN III), and pass between the posterior cerebral artery and the superior cerebellar artery.
3. **Orbital Course:** Upon entering the orbit, these fibers travel through the inferior division of the oculomotor nerve and then branch off via the nerve to the inferior oblique muscle.
4. **Synapse:** The preganglionic fibers terminate and synapse in the [[Ciliary ganglion]].
5. **Postganglionic Course:** The postganglionic parasympathetic fibers leave the ciliary ganglion via the short ciliary nerves to pierce the sclera and innervate the intraocular muscles.

### Target Muscles and Actions
The Edinger-Westphal nucleus exclusively controls two smooth muscles inside the eye. 

| Target Muscle | Innervation Pathway | Function / Action |
| :--- | :--- | :--- |
| **Sphincter pupillae** | Short ciliary nerves | Constricts the pupil (Miosis) in response to bright light (Pupillary Light Reflex) |
| **Ciliaris muscle** | Short ciliary nerves | Contracts to release tension on the suspensory ligaments of the lens, increasing its convexity for near vision (Accommodation Reflex) |

*Mnemonic:* To remember the functions of the Edinger-Westphal nucleus, think of the acronym **E-W**: **E**yes **W**ince (Pupils constrict to bright light) and **E**yes **W**atch (Accommodation to watch near objects). 

### Clinical Anatomy
* **Third Nerve Palsy (Internal Ophthalmoplegia):** Compression of the oculomotor nerve (such as from an aneurysm of the posterior communicating artery) often affects the superficially located parasympathetic fibers from the Edinger-Westphal nucleus first. This results in a dilated, fixed pupil that is unresponsive to light and an inability to accommodate for near vision.
* **Argyll Robertson Pupil:** A classic clinical sign classically seen in neurosyphilis, where the pupil is small and fixed. The pupil does not react to light but actively constricts with accommodation. This is caused by a lesion interrupting the fibers running from the pretectal nucleus to the Edinger-Westphal nucleus, sparing the accommodation pathways.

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
