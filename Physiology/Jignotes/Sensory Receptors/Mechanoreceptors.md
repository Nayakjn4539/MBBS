---
status: pending
tags: []
subject: Physiology
topic: Sensory Receptors
up: 1131
---

# Mechanoreceptors

### General Overview
Mechanoreceptors are a highly specialized class of sensory receptors designed to detect mechanical compression, stretching, or vibration of tissues. They convert mechanical energy into electrical signals via [[sensory transduction]], initiating [[Action Potential|action potentials]] in first-order somatosensory neurons to inform the central nervous system about contact with the external world.

### Classification by Structure
Mechanoreceptors can be structurally divided into three main categories:
*   **Encapsulated nerve endings**: Receptors covered by complex connective tissue capsules (e.g., [[Pacinian corpuscles]], [[Meissner corpuscles]], Krause's end-bulbs).
*   **Expanded endings**: Nerve terminals featuring expanded tips (e.g., Merkel's disks, [[Ruffini endings]]).
*   **Naked nerve endings / [[Free nerve endings]]**: Unencapsulated terminals found throughout the skin and tissues that can detect crude touch and pressure.

### Major Cutaneous Mechanoreceptors

| Receptor Type | Depth / Location | Adaptation Rate | Stimulus / Function | Afferent Fiber Type |
| :--- | :--- | :--- | :--- | :--- |
| **Meissner corpuscle** | Superficial (beneath epidermis in glabrous skin) | Rapid (FA1) | Low-frequency vibration (5–40 Hz), flutter, and motion across the skin. | Type Aβ fibers |
| **Merkel cell / Merkel's discs** | Superficial (epidermis of glabrous skin) | Slow (SA1) | Sustained pressure, continuous touch, sensing texture and edges. Often grouped in touch domes. | Type Aβ fibers |
| **Pacinian corpuscle** | Deep (dermis and subcutaneous tissue) | Rapid (FA2) | High-frequency vibration (60–500 Hz) and deep pressure. Largest receptor (onion-like capsule). | Type Aβ fibers |
| **Ruffini corpuscle** | Deep (dermis and joints) | Slow (SA2) | Skin stretch and sustained deep pressure. | Type Aβ fibers |
| **Hair follicle receptor** | Base of hair follicles (hairy skin) | Rapid | Extremely sensitive to the displacement/movement of a single hair. | Type Aβ fibers |

> **Mnemonic for Receptor Adaptation:**
> *Rapidly Adapting (Phasic):* **M**eissner & **P**acinian = **M**ovement & **P**ulsation (Vibration).
> *Slowly Adapting (Tonic):* **M**erkel & **R**uffini = **M**aintain & **R**etain (Sustained pressure/stretch).

### Receptive Fields and Spatial Localization
The spatial acuity (ability to localize a stimulus) of a mechanoreceptor depends heavily on its depth and receptive field size:
*   **Superficial receptors** (Meissner corpuscles and [[Merkel cells]]): Oriented to detect stimuli pressing directly down on them. They possess very small [[receptive fields]], making them highly sensitive to two-point discrimination and precise spatial localization. 
*   **Deep receptors** (Pacinian corpuscles and Ruffini endings): Embedded deeper in the connective tissues, making them sensitive to stimuli applied over a much broader territory. They possess large, diffuse receptive fields.

> [!warning] Diagram Alert
> Cross-sectional diagram of the skin showing the anatomical depth and location of Meissner corpuscles, Merkel cells, Pacinian corpuscles, Ruffini endings, and free nerve endings

### Signal Transduction and Impulse Generation
Mechanoreceptors convert mechanical distortion into an electrical signal through the following sequence:
1.  **Mechanical Deformation**: Pressure or vibration deforms the receptor membrane (e.g., compressing the concentric layers of a Pacinian corpuscle).
2.  **Ion Channel Activation**: The distortion causes mechanically-gated ion channels to open, allowing an influx of positive ions (primarily [[sodium]]).
3.  **[[Receptor Potential]] Generation**: This ionic influx creates a local, depolarizing, non-propagated graded response known as a receptor potential (or generator potential). The amplitude of this potential is directly proportional to the intensity of the stimulus.
4.  **Action Potential Initiation**: In the Pacinian corpuscle, the bare axon and first node of Ranvier reside inside the capsule. Once the receptor potential reaches a threshold of approximately 10 mV, it triggers an action potential at this first node.
5.  **Propagation**: The action potential travels rapidly to the [[central nervous system]] via large, myelinated type Aβ fibers (conduction velocity ~40–75 m/s). 

### Sensory Coding
The somatosensory system relies on mechanoreceptors to code four elementary attributes of a stimulus:
*   **Modality**: Maintained by the [[labeled line principle]]; activation of a specific mechanoreceptor pathway is always interpreted by the brain as touch or vibration, regardless of how the nerve was stimulated.
*   **Location**: Encoded by the specific spatial distribution of the activated receptive fields and their topographic projection onto the [[primary somatosensory cortex]].
*   **Intensity**: Coded by either increasing the frequency of action potentials in a single fiber ([[temporal summation]]) or by recruiting more adjacent sensory units as the stimulus spreads ([[spatial summation]]).
*   **Duration**: Signaled by the time course of firing, which is strongly influenced by the receptor's rate of adaptation (rapid vs. slow).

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
