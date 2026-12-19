---
status: pending
tags: []
subject: Physiology
topic: Organization Of Nervous System
up: 1098
---

# Sensory Receptors

### Definition and Functional Concept
Sensory receptors are specialized structures or free nerve endings that detect various forms of physical or chemical energy from the external or internal environment and transduce them into electrical signals (action potentials) for transmission to the [[central nervous system]]. 

### Classification of Sensory Receptors
Based on the specific type of adequate stimulus they detect, sensory receptors are broadly classified into five primary categories:

*   **[[Mechanoreceptors]]**: Detect mechanical compression or stretching of the receptor or adjacent tissues. 
*   **[[Thermoreceptors]]**: Detect changes in temperature, with distinct populations for warmth and cold.
*   **[[Nociceptors]] (Pain Receptors)**: Detect physical or chemical damage occurring in the tissues. They are subclassified into mechanical, thermal, chemically sensitive, and polymodal nociceptors.
*   **[[Electromagnetic Receptors]] (Photoreceptors)**: Detect light energy; represented exclusively by the rods and cones on the [[retina]] of the eye.
*   **[[Chemoreceptors]]**: Detect changes in chemical concentrations. These include receptors in [[taste buds]], the [[olfactory epithelium]], carotid bodies and aortic bodies (detecting arterial oxygen), [[osmoreceptors]] in the Adrenal Gland, and central receptors detecting blood CO2 and pH.

**Mnemonic to remember receptor classes:**
**M**any **T**herapists **N**ever **E**xpect **C**omplaints 
(Mechanoreceptors, Thermoreceptors, Nociceptors, Electromagnetic receptors, Chemoreceptors)

### Major Cutaneous Mechanoreceptors
Cutaneous mechanoreceptors mediate the sensations of touch, pressure, vibration, and skin stretch. They are distributed throughout glabrous (hairless) and hairy skin.

| Receptor Type | Receptive Field | Adaptation Rate | Primary Sensation / Adequate Stimulus |
| :--- | :--- | :--- | :--- |
| **Meissner corpuscle** | Small | Rapid | Touch, tap, low-frequency vibration (flutter) |
| **Pacinian corpuscle** | Large | Rapid | Deep pressure, high-frequency vibration |
| **[[Merkel cells]]** | Small | Slow | Touch, sustained pressure, texture detection |
| **Ruffini corpuscle** | Large | Slow | Skin stretch, sustained pressure |
| **Hair follicle receptor** | Variable | Rapid | Motion, light touch on hairy skin |

### Sensory Transduction and Generator Potentials
When a stimulus is applied to a sensory receptor, the receptor converts the stimulus energy (mechanical, thermal, chemical) into an electrical response. 

1.  **Creation of the Potential:** The stimulus induces a change in membrane permeability, leading to a local, non-propagated depolarizing electrical response known as a [[receptor potential]] or generator potential.
2.  **Graded Response:** The magnitude of this generator potential is directly proportional to the intensity of the stimulus applied.
3.  **Action Potential Generation:** If the generator potential reaches a critical threshold (e.g., approximately 10 mV in a Pacinian corpuscle), it triggers the opening of voltage-gated channels at the first node of Ranvier of the sensory nerve fiber, producing an [[action potential]].

> [!warning] Diagram Alert
> diagram illustrating sensory transduction in a pacinian corpuscle showing a mechanical stimulus creating a graded receptor potential which then triggers action potentials at the first node of ranvier

### Attributes of Sensory Coding
To accurately interpret the environment, the sensory system encodes four elementary attributes of a stimulus:

1.  **Modality (Type of Sensation):** 
    *   Encoded by the specific sensory pathway activated, a concept known as the [[labeled line principle]] or Muller's doctrine of specific nerve energies. 
    *   Regardless of how a specific nerve fiber is stimulated (whether by its adequate stimulus, electricity, or trauma), the sensation perceived is consistently the one for which the receptor is specialized.
2.  **Location:** 
    *   Encoded by the spatial distribution of the population of receptors activated. 
    *   The specific area of skin or tissue that, when stimulated, affects a single sensory neuron is called its receptive field. Precision is highest for receptors with the smallest receptive fields (e.g., Merkel cells and [[Meissner corpuscles]]).
3.  **Intensity:** 
    *   **Frequency Coding ([[Temporal summation]]):** As stimulus strength increases, the amplitude of the receptor potential rises, leading to an increased frequency of action potentials traveling along a single afferent nerve fiber.
    *   **Population Coding ([[Spatial summation]]):** A stronger stimulus spreads over a larger area, recruiting multiple parallel sensory nerve fibers in the surrounding tissue.
4.  **Duration:** 
    *   Encoded by the time course of firing of the receptor and heavily influenced by the receptor's rate of adaptation.

### Receptor Adaptation
If a continuous, unchanging stimulus is applied to a receptor, the receptor initially responds with a high impulse frequency, which progressively decreases over time. This phenomenon is known as [[receptor adaptation]].

*   **Rapidly Adapting Receptors (Phasic receptors):** These receptors respond intensely at the onset (and sometimes the offset) of a stimulus but quickly cease firing if the stimulus remains constant. They are highly specialized for detecting changes in stimulus intensity. Examples include [[Pacinian corpuscles]] and Meissner corpuscles.
*   **Slowly Adapting Receptors (Tonic receptors):** These receptors continue to transmit impulses for the entire duration of the stimulus, allowing the brain to be constantly apprised of the status of the body. Examples include muscle spindles, nociceptors, Merkel cells, and [[Ruffini endings]].

### Sensory Nerve Fiber Classification
Sensory information from receptors is relayed to the spinal cord via afferent nerve fibers of varying diameters, which determines their conduction velocity. 

*   **A-alpha fibers (Ia, Ib) & A-beta fibers (II):** Large, heavily myelinated fibers with the fastest conduction velocities (30–120 m/s). They transmit proprioception, conscious touch, and pressure (e.g., signals from muscle spindles, Golgi tendon organs, and cutaneous mechanoreceptors).
*   **A-delta fibers (III):** Thin, lightly myelinated fibers with intermediate conduction velocities (12–30 m/s). They mediate the discriminatory aspect of pain ([[fast pain]]/first pain) and cold temperatures.
*   **Sensation Of Pain, Itch And Temperature (IV):** Small, unmyelinated fibers with the slowest conduction velocities (0.5–2 m/s). They mediate diffuse, dull, aching pain ([[slow pain]]/second pain), warmth, and some types of crude touch.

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
