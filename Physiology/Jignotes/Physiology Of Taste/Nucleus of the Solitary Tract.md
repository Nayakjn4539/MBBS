---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Taste
up: 1503
---

# Nucleus of the Solitary Tract

### Nucleus of the Solitary Tract (NTS)

#### Location and Anatomical Significance
* The **Nucleus of the tractus solitarius** (NTS) is a highly specialized sensory nucleus located within the **medulla oblongata** of the posterior brainstem.
* It serves as the principal central integrating center for both special visceral sensations (such as **gustation** or taste) and general visceral sensations.

#### Role in the Taste Pathway
The NTS acts as the crucial first synaptic relay station for all taste information entering the central nervous system.
1. **Convergence of Sensory Input**: Myelinated, relatively slow-conducting taste fibers from three different cranial nerves unite and synapse in the **gustatory portion** of the NTS:
   * **[[Facial nerve]] (CN VII)**: Afferent fibers travel via the **chorda tympani** branch to carry taste impulses from the anterior two-thirds of the tongue.
   * **[[Glossopharyngeal nerve]] (CN IX)**: Carries taste sensations from the posterior one-third of the tongue, which includes the heavily populated **circumvallate papillae** and **foliate papillae**.
   * **Vagus nerve (CN X)**: Transmits taste signals from the base of the tongue, epiglottis, larynx, and other pharyngeal regions.

> [!warning] Diagram Alert
> Flowchart mapping the convergence of cranial nerves VII, IX, and X into the Nucleus of the Solitary Tract, followed by its ascending projections to the thalamus and collateral projections to the salivatory nuclei

2. **Ascending Central Projections (Second-Order Neurons)**:
   * After synapsing in the NTS, **second-order neurons** ascend through the brainstem via the **ipsilateral medial lemniscus**.
   * These fibers project directly to the parvocellular part of the **[[ventral posteromedial nucleus]] (VPMpc)** of the **[[thalamus]]**.
   * From the thalamus, third-order neurons project to the **[[gustatory cortex]]** (located in the anterior insula and the frontal operculum) for the conscious perception and discrimination of taste.

#### Integration of Taste Reflexes
* The NTS does not solely send information upward for conscious perception; it is also responsible for executing involuntary digestive reflexes.
* Within the brainstem, the NTS transmits collateral taste signals directly to the **superior salivatory nuclei** and **inferior salivatory nuclei**.
* Activation of these nuclei triggers parasympathetic efferent signals to the **submandibular gland**, **sublingual gland**, and **parotid gland**, dictating the copious **secretion of saliva** required for mastication and digestion. 

#### Additional Visceral Functions of the NTS
While its gustatory portion is critical for taste, the wider NTS functions as the primary sensory receiver for nearly all internal organs (except those in the pelvis):
* **Cardiorespiratory Reflexes**: The NTS is intimately connected to the **reticular formation** and houses crucial **cardiorespiratory centers**. It receives input from peripheral baroreceptors and chemoreceptors to govern blood pressure and breathing rates.
* **Autonomic Regulation**: Physiologically, stimulation of the NTS **inhibits sympathetic nervous outflow** (producing a depressor effect) and **stimulates vagal tone (parasympathetic activity)**.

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
