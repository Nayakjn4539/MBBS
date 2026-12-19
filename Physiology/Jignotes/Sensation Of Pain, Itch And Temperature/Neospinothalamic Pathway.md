---
status: pending
tags: []
subject: Physiology
topic: Sensation Of Pain, Itch And Temperature
up: 1173
---

# Neospinothalamic Pathway

### Neospinothalamic Tract

The neospinothalamic tract is a major ascending sensory pathway within the [[anterolateral system]] that is primarily responsible for the transmission of [[fast pain]] (also described as sharp, pricking, or acute pain) and acute thermal pain. It provides the brain with the critical sensory-discriminative aspects of pain, allowing for precise localization and intensity interpretation of painful stimuli.

#### 1. Receptors and First-Order Neurons
*   **Receptors:** The pathway begins at peripheral [[nociceptors]], which are [[free nerve endings]] widely distributed in the superficial layers of the skin and certain deep tissues.
*   **Nerve Fibers:** Pain signals are transmitted from the periphery to the spinal cord via fast-conducting, thinly myelinated Aδ fibers. These fibers transmit mechanical and acute thermal pain. 
*   **Synapse in the Spinal Cord:** The Aδ fibers enter the dorsal horn of the spinal cord and terminate predominantly in Lamina I (also known as the lamina marginalis).
*   **Neurotransmitter:** The primary excitatory neurotransmitter released by the presynaptic terminals of the Aδ fibers is glutamate. Glutamate is a fast-acting neurotransmitter whose effects last for only a few milliseconds, ensuring rapid signal relay.

#### 2. Second-Order Neurons and Spinal Decussation
*   **Origin:** The second-order neurons originate directly from Lamina I of the dorsal horn.
*   **Decussation (Crossing Over):** The axons of these second-order neurons immediately cross to the contralateral (opposite) side of the spinal cord through the [[anterior commissure]].
*   **Ascending Pathway:** After crossing, the fibers turn upward and ascend toward the brainstem within the anterolateral columns (or ventrolateral funiculus) of the spinal cord.
*   **Termination:** Unlike the older paleospinothalamic tract, most fibers of the neospinothalamic tract pass entirely through the brainstem without synapsing and terminate directly in the [[thalamus]]. The primary target nuclei are the ventroposterolateral nucleus (VPL nucleus) and the ventroposterioinferior nucleus (VPI nucleus).

#### 3. Third-Order Neurons and Cortical Projection
*   **Origin:** The third-order neurons arise from the thalamic nuclei (mainly the VPL nucleus).
*   **Cortical Target:** The fibers project from the thalamus to the [[primary somatosensory cortex]] (SI) and the secondary somatosensory cortex (SII). 
*   **Function:** Activation of the somatosensory cortex allows the individual to consciously perceive the exact location, quality, and intensity of the pain sensation.

> [!warning] Diagram Alert
> cross section of the spinal cord showing the neospinothalamic tract crossing the anterior commissure and ascending in the anterolateral column

### Summary of the Neospinothalamic Pathway

| Neuron Order | Cell Body Location | Axonal Trajectory | Synaptic Termination |
| :--- | :--- | :--- | :--- |
| **First-Order Neuron** | [[Dorsal root ganglion]] | Enters via dorsal root into the spinal cord | Lamina I (lamina marginalis) of the dorsal horn |
| **Second-Order Neuron** | Lamina I | Crosses via anterior commissure, ascends in anterolateral columns | VPL nucleus and VPI nucleus of the thalamus |
| **Third-Order Neuron** | Thalamus | Ascends through the internal capsule | Primary somatosensory cortex and secondary somatosensory cortex |

### Clinical Significance
*   **Lesions of the Anterolateral Pathway:** Because the second-order neurons cross to the opposite side immediately upon entering the spinal cord, a unilateral lesion of the anterolateral columns (such as in [[Brown-Séquard syndrome]]) will result in the loss of pain sensation and temperature sensation on the **contralateral** (opposite) side of the body below the level of the lesion.
*   **Thalamic Lesions:** Damage to the somatosensory thalamus can result in a condition known as thalamic pain syndrome, where even a slight touch feels excruciatingly painful due to abnormal rewiring or loss of inhibition in the pain pathways.
*   **Cordotomy:** In cases of severe, intractable pain, a surgical procedure called an anterolateral cordotomy (cutting the spinothalamic tract) can be performed to provide pain relief on the contralateral side. 

### Memory Aid

To easily recall the core features of the neospinothalamic pathway, think of the word **FAST**:
*   **F** - **F**ast pain (sharp, acute, pricking pain).
*   **A** - **A**-delta fibers (Aδ fibers).
*   **S** - **S**omatosensory cortex (projects here for precise localization).
*   **T** - **T**halamus (terminates directly in the VPL nucleus without brainstem relays).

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
