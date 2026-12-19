---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Taste
up: 1502
---
# Gustatory Afferent Pathways

### Peripheral Innervation of Taste Buds
The [[taste buds]] are innervated by three cranial nerves, which carry gustatory sensations from specific regions of the [[oral cavity]], [[pharynx]], and [[larynx]]:

*   **Anterior Two-Thirds of the Tongue**: Taste buds in the fungiform papillae are innervated by the chorda tympani nerve, a branch of the [[facial nerve]] (CN VII). 
    *   *Note*: Taste buds located in the palate are supplied by the greater superficial petrosal nerve, another sensory branch of the facial nerve.
*   **Posterior One-Third of the Tongue**: Taste buds in the circumvallate papillae and foliate papillae are innervated by the [[glossopharyngeal nerve]] (CN IX).
*   **Extra-lingual Regions (Pharynx, Larynx, Epiglottis, and Upper Esophagus)**: Innervated by the vagus nerve (CN X).

**Mnemonic for Taste Cranial Nerves:**
**F**lavor **G**oes **V**ery far!
**F**acial (VII) ➔ **G**lossopharyngeal (IX) ➔ **V**agus (X)

### Role of the Trigeminal Nerve in the Oral Cavity
Sensory fibers of the [[trigeminal nerve]] (CN V) also innervate the tongue and oral mucosa. While these fibers do not convey true taste modalities, they detect tactile, temperature, and nociceptive stimuli. For example, the burning sensation experienced from spicy foods (e.g., capsaicin) is mediated by TRPV1 receptors located on trigeminal nociceptive fibers surrounding the taste buds.

### Central Gustatory Pathways
The transmission of taste signals from the peripheral [[chemoreceptors]] to the cerebral cortex involves a highly organized three-neuron chain.

> [!warning] Diagram Alert
> Flowchart of the Gustatory Pathway from the tongue and pharynx to the Gustatory Cortex, showing cranial nerves VII, IX, and X, the Nucleus Tractus Solitarius, VPM nucleus of the Thalamus, and the Insular Cortex

#### First-Order Neurons
*   The cell bodies of the primary afferent fibers are located in their respective cranial nerve ganglia:
    *   **Geniculate ganglion**: Houses cell bodies for the facial nerve (CN VII).
    *   **Petrosal ganglion**: Houses cell bodies for the glossopharyngeal nerve (CN IX).
    *   **Nodose ganglion**: Houses cell bodies for the vagus nerve (CN X).
*   The central processes of these afferent fibers enter the medulla oblongata, join the solitary tract, and synapse in the gustatory portion of the **nucleus of the tractus solitarius** (**NTS**).

#### Second-Order Neurons
*   From the nucleus of the tractus solitarius, the axons of second-order neurons ascend through the ipsilateral medial lemniscus.
*   These fibers project directly to the small-celled (parvocellular) region of the **[[ventral posteromedial nucleus]]** (**VPMpc**) of the [[thalamus]].

#### Third-Order Neurons
*   From the thalamus, the axons of third-order neurons project to the **[[gustatory cortex]]**.
*   The primary cortical receiving areas are located in the anterior insula and the frontal operculum of the ipsilateral cerebral cortex.
*   This specific cortical region mediates the conscious perception of taste and taste discrimination.

### Reflexes Associated with Taste
Gustatory afferents also participate in reflex arcs mediated primarily at the level of the brainstem to prepare the body for digestion.

*   **Taste-Salivary Reflex**: Afferent signals arriving at the nucleus of the tractus solitarius project to the **superior salivatory nucleus** and **inferior salivatory nucleus**. Efferent fibers from these nuclei travel via the facial nerve and glossopharyngeal nerve to innervate the [[salivary glands]] (submandibular, sublingual, and parotid glands), stimulating copious [[salivary secretion]] upon encountering tastants.
*   **Gastrointestinal Reflexes**: The presence of food in the mouth and the perception of a pleasant taste stimulate vagal efferent fibers that descend to the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]. This vagal output enhances gastric secretion and pancreatic secretion, priming the alimentary tract for the digestion of incoming food (part of the cephalic phase of digestion).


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
