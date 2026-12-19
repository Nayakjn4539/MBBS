---
status: pending
tags: []
subject: Physiology
topic: Ascending Pathways Of Cns
up: 1161
---

# Second Order Neurons

### **Second Order Neurons in [[Ascending Pathways]]**

Second Order Neurons are the intermediate neurons in the typical three-neuron chain of the Sensory Pathways (ascending tracts) of the [[Central Nervous System]]. They receive sensory input from [[First Order Neurons]] (primary afferents) and transmit the signal to higher processing centers. 

> [!warning] Diagram Alert
> Flowchart illustrating the 3-neuron chain of ascending sensory pathways showing the first, second, and third-order neurons with decussation at the second-order level

#### **Key Characteristics**
*   **Location of Cell Bodies:** Always located within the Central Nervous System, specifically residing in either the Spinal Cord or the Brainstem.
*   **Decussation (Crossing Over):** A fundamental rule of most ascending somatic sensory pathways is that the axons of the **Second Order Neurons** cross to the contralateral (opposite) side of the Central Nervous System before ascending higher.
*   **Termination:** They typically synapse onto neurons located in the Ventral Posterior Lateral Nucleus or Ventral Posterior Medial Nucleus of the [[Thalamus]], or project to various Brainstem nuclei.

#### **Second Order Neurons in Specific Ascending Tracts**

**1. [[Anterolateral System]] / Spinothalamic Tract**
This pathway is responsible for transmitting pain, temperature, and crude touch.
*   **Neospinothalamic Tract (Fast Pain/Temperature):**
    *   **Cell Body Location:** Lamina I (Lamina Marginalis) of the Dorsal Horn of the Spinal Cord.
    *   **Axon Trajectory:** Axons cross *immediately* to the opposite side of the spinal cord through the [[Anterior Commissure]].
    *   **Ascension:** They ascend in the Anterolateral Columns as the contralateral Spinothalamic Tract.
*   **Paleospinothalamic Tract (Slow/Chronic Pain):**
    *   **Cell Body Location:** Mainly Lamina V of the Dorsal Horn (after receiving signals from type C fibers via interneurons in the [[Substantia Gelatinosa]] encompassing Laminae II and III).
    *   **Axon Trajectory:** Axons cross the midline through the Anterior Commissure and join the Anterolateral Pathway.
    *   **Termination:** Only 10-25% reach the Thalamus directly. The majority project to three major Brainstem regions: the Reticular Nuclei (medulla and pons), the Tectal Area (mesencephalon), and the Periaqueductal Gray region.

**2. Dorsal Column-Medial Lemniscus Pathway**
This pathway is responsible for fine touch, vibration, two-point discrimination, and conscious proprioception.
*   **Cell Body Location:** Located in the Caudal Medulla of the Brainstem, specifically within the Dorsal Column Nuclei:
    *   **Nucleus Gracilis:** Receives sensory information from the lower part of the body and leg.
    *   **Nucleus Cuneatus:** Receives sensory information from the upper part of the body and arm.
*   **Ascension:** After synapsing in these nuclei, the axons of the Second Order Neurons decussate and ascend as a distinct fiber tract called the Medial Lemniscus to target the Thalamus.

**3. Visceral Pain Pathway**
*   Some Second Order Neurons that carry visceral nociceptive signals take a unique route.
*   Instead of using the anterolateral system exclusively, their axons ascend through the Dorsal Columns to terminate in the Nucleus Gracilis. 
*   These eventually project to the Ventral Posterior Lateral Nucleus of the Thalamus.

**4. Trigeminal Pathway (Sensory to the Face)**
*   **Cell Body Location:** Primary afferent fibers supplying the face and head synapse on Second Order Neurons located in several brainstem nuclei, including the Main Sensory Nucleus and the Descending Nucleus of the Trigeminal Nerve.

#### **Summary Comparison of Second Order Neurons**

| Pathway | Cell Body Location | Decussation Site | Primary Termination | Modality Conveyed |
| :--- | :--- | :--- | :--- | :--- |
| **Dorsal Column-Medial Lemniscus Pathway** | Nucleus Gracilis & Nucleus Cuneatus (Medulla) | Medulla | Thalamus | Fine touch, proprioception |
| **Neospinothalamic Tract** | Lamina I of Spinal Cord Dorsal Horn | Spinal Cord (Anterior Commissure) | Thalamus | Fast pain, temperature |
| **Paleospinothalamic Tract** | Lamina V of Spinal Cord Dorsal Horn | Spinal Cord (Anterior Commissure) | Brainstem (Reticular formation, PAG), Thalamus | Slow, chronic, aching pain |
| **Trigeminal Pathway** | Trigeminal Nuclei (Brainstem) | Brainstem | Thalamus | Facial fine touch, pain, temperature |

> **Mnemonic:** **"The SECOND crosses the STREET"**
> In almost all major sensory pathways, it is the **Second** order neuron that decussates (crosses the midline/street) to the contralateral side of the central nervous system.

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
