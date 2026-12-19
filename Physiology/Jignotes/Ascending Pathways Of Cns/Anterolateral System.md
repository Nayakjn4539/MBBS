---
status: pending
tags: []
subject: Physiology
topic: Ascending Pathways Of Cns
up: 1166
---

# Anterolateral System

### **Overview of the Anterolateral System**
The Anterolateral System is a major ascending sensory pathway in the [[central nervous system]] (CNS) responsible for transmitting crude or non-discriminative sensory modalities from the periphery to the brain. 

### **Sensations Carried**
The sensory modalities transmitted by this system include:
*   Pain (both fast/pricking and slow/burning pain)
*   Temperature (warmth and cold)
*   Crude touch and pressure
*   Tickle and itch sensations
*   Sexual sensations

### **General Anatomy and Pathway**
The Anterolateral System is composed of multiple tracts, primarily the spinothalamic tract (anterior and lateral), the [[spinoreticular tract]], and the spinomesencephalic tract. The general three-neuron relay system is organized as follows:

*   **First-Order Neurons:**
    *   **Receptors:** Naked nerve endings act as nociceptors, thermoreceptors, and mechanoreceptors.
    *   **Cell Bodies:** Located in the [[dorsal root ganglion]] (DRG).
    *   **Course:** The central processes enter the spinal cord through the dorsal root and terminate in specific laminae of the dorsal horn.
*   **Second-Order Neurons:**
    *   **Cell Bodies:** Located within the dorsal horn laminae (primarily laminae I, II, III, and V).
    *   **Course:** The axons of these neurons decussate (cross) to the contralateral side of the spinal cord via the anterior white commissure. They then ascend in the anterior and lateral white columns (ventrolateral funiculus) toward the brainstem and thalamus.
*   **Third-Order Neurons:**
    *   **Cell Bodies:** Located mainly in the [[ventral posterolateral nucleus]] (VPL) and intralaminar nuclei of the [[thalamus]].
    *   **Course:** Axons project through the internal capsule and terminate in the [[primary somatosensory cortex]] (SI) and secondary somatosensory cortex (SII) for perception.

> [!warning] Diagram Alert
> Schematic diagram tracing the course of the anterolateral system from the peripheral receptors, decussating in the spinal cord, and ascending to the thalamus and somatosensory cortex

### **Subdivisions of the Anterolateral System**

#### **1. Neospinothalamic Pathway (Lateral Spinothalamic Tract)**
*   **Function:** Transmits fast, pricking, and highly localized pain and temperature.
*   **Nerve Fibers:** Fast-conducting, myelinated Aδ fibers.
*   **Spinal Termination:** Fibers mainly terminate in **Lamina I** (lamina marginalis) of the dorsal horn.
*   **Ascent:** Second-order neurons cross immediately through the [[anterior commissure]] and ascend as the [[lateral spinothalamic tract]].
*   **Thalamic Relay:** Terminates heavily in the ventral posterolateral nucleus (VPL) of the thalamus. This projection accounts for the sensory-discriminative aspects of pain.
*   **Neurotransmitter:** [[Glutamic acid|Glutamate]] is the primary, rapid-acting excitatory neurotransmitter released at the spinal cord level.

#### **2. Paleospinothalamic Pathway**
*   **Function:** Transmits slow, chronic, burning, and poorly localized pain.
*   **Nerve Fibers:** Slow-conducting, unmyelinated type C fibers.
*   **Spinal Termination:** Fibers terminate almost entirely in **Laminae II and III** (the [[substantia gelatinosa]]), then relay to **Lamina V** before crossing.
*   **Brainstem and Thalamic Relay:** Only 10% to 25% of these fibers reach the thalamus directly. The majority terminate widely in the lower brain regions:
    *   Reticular nuclei of the medulla, pons, and mesencephalon.
    *   Tectal area of the mesencephalon.
    *   Periaqueductal gray region.
    *   From these brainstem areas, multiple short-fiber neurons relay the signals upward into the intralaminar nuclei of the thalamus and the Adrenal Gland. This widespread distribution contributes to the motivational-affective and suffering aspects of pain.
*   **Neurotransmitters:** Co-release of Substance P (acts slowly, builds up over seconds/minutes) and Glutamate.

#### **3. Anterior Spinothalamic Tract**
*   **Function:** Transmits **crude touch** and **pressure**.
*   **Ascent:** Axons ascend in the anterior white column of the spinal cord after decussating in the anterior white commissure.

#### **4. Spinoreticular and Spinomesencephalic Tracts**
*   These tracts ascend parallel to the spinothalamic tracts in the ventrolateral funiculus.
*   **Function:** They provide extensive inputs into the reticular formation and midbrain structures, playing a critical role in mediating autonomic, emotional, and arousal responses associated with painful stimuli.

### **Clinical and Applied Physiology**

*   **Lesions of the Anterolateral System:** Because the fibers of the Anterolateral System cross over within the spinal cord segment of entry (or 1-2 segments above), a unilateral lesion in the anterolateral white column will cause a loss of pain, temperature, and crude touch sensations on the **contralateral (opposite)** side of the body below the level of the lesion.
*   **[[Brown-Séquard Syndrome]]:** A hemisection of the spinal cord produces distinct sensory deficits. It results in a loss of pain and temperature sensation on the contralateral side (due to interrupted Anterolateral System tracts) and a loss of fine touch, vibration, and proprioception on the ipsilateral side (due to interrupted dorsal column pathways).
*   **[[Dissociated Anesthesia]]:** A condition where some sensory modalities (like pain and temperature) are lost while others (like fine touch and proprioception) are preserved. A classic example is [[syringomyelia]], where a central cavity forms in the spinal cord and specifically compresses the crossing anterolateral fibers in the anterior white commissure, leading to bilateral loss of pain and temperature sensation in a cape-like distribution.
*   **Cordotomy:** Anterolateral cordotomy is a neurosurgical procedure that deliberately severs the pain tracts in the ventrolateral spinal cord to relieve intractable pain, often used in patients with terminal cancer.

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
