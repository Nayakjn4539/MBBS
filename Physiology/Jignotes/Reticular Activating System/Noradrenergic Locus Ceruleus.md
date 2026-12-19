---
status: pending
tags: []
subject: Physiology
topic: Reticular Activating System
up: 1330
---

# Noradrenergic Locus Ceruleus

The **locus ceruleus** (or **locus coeruleus**) is a highly interconnected, small bilateral nucleus that serves as a major component of the Reticular Activating System (RAS). It is the principal site for the synthesis of [[norepinephrine]] (noradrenaline) in the brain. 

#### Anatomical Location
* Situated bilaterally and posteriorly at the juncture between the **pons** and the **mesencephalon** (midbrain).

#### Neurotransmitter Profile
* The neurons of the locus ceruleus are **noradrenergic neurons**, meaning they synthesize and secrete **norepinephrine** as their primary neurotransmitter. 

#### Projections of the Locus Ceruleus System
The locus ceruleus gives rise to a massive and highly divergent network of nerve fibers that spread to virtually every area of the [[central nervous system]] (CNS). Major projection targets include:
*   **Cerebral cortex** (entire neocortex)
*   **[[Thalamus]]** and **Basal forebrain**
*   **Hypothalamus** (specifically the paraventricular nucleus, supraoptic nucleus, and periventricular nucleus)
*   **[[Cerebellum]]**
*   **Spinal cord** (terminating in autonomic and sensory nuclei)

> [!warning] Diagram Alert
> A sagittal brain section depicting the locus ceruleus in the pons with wide-spreading noradrenergic projections reaching the cerebral cortex, thalamus, hypothalamus, cerebellum, and descending to the spinal cord

#### Functions in the Reticular Activating System
The norepinephrine system originating from the locus ceruleus exerts widespread modulatory control over brain excitability and behavioral states.

*   **Arousal and Wakefulness:** 
    *   Norepinephrine secreted by these terminals generally acts as an excitatory hormone, increasing the overall level of brain activity and excitability.
    *   It helps govern the overall activity and mood of the mind, significantly increasing the state of **wakefulness** and alertness.
    *   *Mechanism:* In the reciprocal activity model of consciousness, dominant activity of the norepinephrine-containing neurons in the locus ceruleus (along with serotonin from the raphe nuclei) reduces the activity of acetylcholine-containing neurons, contributing heavily to the maintenance of the awake state.
*   **Regulation of Sleep and Dreaming:**
    *   While generally excitatory, the locus ceruleus exerts inhibitory effects at specific synapses.
    *   It plays an important role in the genesis of dreaming, thus acting as a major trigger for **[[rapid eye movement sleep]]** (**REM sleep**).

#### Other Physiological Roles
Beyond broad cortical arousal, the descending and local projections of the locus ceruleus regulate several specific visceral and sensory functions:
*   **Autonomic and Cardiovascular Control:** Descending fibers project to the thoracic and lumbar levels of the spinal cord, terminating in the intermediolateral cell column and intermediomedial cell columns. Through these connections, the locus ceruleus controls autonomic functions, particularly **vasomotor functions** (control of arterial blood pressure).
*   **Micturition:** The locus ceruleus heavily influences and modulates spinal **micturition reflexes**.
*   **Pain Modulation:** It acts as part of the endogenous descending analgesia system, modulating pain transmission at the level of the dorsal horn in the spinal cord.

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
