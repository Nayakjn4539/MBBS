---
status: pending
tags: []
subject: Physiology
topic: Color Vision
up: 1441
---

# Mechanism of Vision

### Phototransduction: Origin of the Visual Signal

The visual pathway begins in the [[Retina]], where Photoreceptors convert light energy into an electrical signal through a process called [[Phototransduction]]. 

*   **Resting State (Dark):** In the dark, cGMP levels are high, keeping cGMP-gated Na⁺ and Ca²⁺ channels open. This inward current (the dark current) keeps the photoreceptor depolarized, leading to the continuous release of the inhibitory neurotransmitter [[Glutamic acid|Glutamate]].
*   **Activation by Light:**
    1.  Light strikes the photopigment (e.g., [[Photopigments and Rhodopsin|Rhodopsin]] in rods or Cone pigments in cones). 
    2.  The light energy causes a conformational change in the pigment, converting 11-cis retinal to its All-trans retinal isomer.
    3.  This separation activates the G-protein Transducin.
    4.  Activated transducin stimulates the enzyme Phosphodiesterase.
    5.  Phosphodiesterase hydrolyzes cGMP, drastically reducing intracellular cGMP levels.
    6.  The reduction in cGMP closes the Na⁺/Ca²⁺ channels, causing **hyperpolarization** of the photoreceptor membrane.
    7.  Hyperpolarization decreases the release of Glutamate at the synaptic terminal, which subsequently excites (depolarizes) or inhibits (hyperpolarizes) downstream Bipolar cells depending on their receptor type.

> [!warning] Diagram Alert
> Flowchart detailing the biochemical cascade of phototransduction from photon absorption to cell hyperpolarization

### Retinal Processing

Before the signal leaves the eye, it undergoes complex processing by a neural network within the Retina.
*   **Bipolar cells:** Receive direct input from photoreceptors. 
*   **Horizontal cells:** Connect photoreceptors laterally. They provide Lateral inhibition, which sharpens contrast and helps define borders in the visual field.
*   **Amacrine cells:** Modulate signals between bipolar cells and ganglion cells.
*   **Retinal Ganglion cells:** The only output cells of the retina. Their axons form the [[Optic nerve]]. They are divided into distinct functional classes:
    *   **M cells (Magnocellular):** Large receptive fields, rapid conduction. They are concerned with movement, depth, and stereopsis.
    *   **P cells (Parvocellular):** Small receptive fields, slower conduction. They subtract input from one type of cone from another and are primarily concerned with color, texture, shape, and fine detail.

### The Visual Pathway (Transmission)

The transmission of the visual signal from the eye to the brain follows a highly organized, topographically mapped route:
1.  **Optic Nerve (Cranial Nerve II):** Formed by the axons of retinal ganglion cells leaving the eye at the Optic disk (the blind spot).
2.  **[[Optic Chiasm]]:** Fibers from the nasal halves of each retina cross to the contralateral side, while fibers from the temporal halves remain ipsilateral. This ensures that the left visual field of both eyes is processed by the right hemisphere, and vice versa.
3.  **[[Optic Tract]]:** Carries the reorganized fibers from the chiasm to the thalamus.
4.  **Lateral Geniculate Nucleus (LGN):** Located in the [[Thalamus]], acting as the primary sensory relay station. 

> [!warning] Diagram Alert
> Schematic showing the visual pathway from the retinas, passing through the optic chiasm, optic tracts, lateral geniculate nucleus, optic radiations, and terminating in the primary visual cortex

### Thalamic Relay: The Lateral Geniculate Nucleus (LGN)

The Lateral Geniculate Nucleus separates visual information into distinct parallel streams based on input from the M and P ganglion cells. The LGN has six well-defined layers:
*   **Magnocellular pathway (Layers 1 and 2):** Receives input from M cells. Carries signals for the detection of movement, depth, and flicker.
*   **Parvocellular pathway (Layers 3, 4, 5, and 6):** Receives input from P cells. Carries signals for color vision, texture, shape, and fine detail.
*   *Note on ocular dominance:* Layers 1, 4, and 6 receive input from the contralateral eye, whereas layers 2, 3, and 5 receive input from the ipsilateral eye.

### Cortical Decoding

Axons from the LGN form the Optic radiation (geniculocalcarine tract) and project to the [[Primary visual cortex]] (also known as V1, Striate cortex, or Brodmann area 17) located around the Calcarine fissure of the occipital lobe.

#### Primary Visual Cortex (V1)
*   **Topographic Organization:** The [[Macula]] (central vision) has a disproportionately large representation at the posterior pole of the occipital lobe, while the peripheral retina projects more anteriorly.
*   **Orientation and Columns:** V1 cells are arranged in vertical columns. Some columns respond best to specific orientations of light (simple and complex cells). 
*   **Color Blobs:** Layers 2 and 3 of the cortex contain peg-like clusters of cells rich in the enzyme cytochrome oxidase. These "blobs" receive parvocellular input and are specifically dedicated to decoding color vision.

#### Extrastriate Visual Cortex (Higher Processing)
From V1, visual information is routed to secondary/association visual areas (like V2, V3, V4, etc.) via two major processing streams:
1.  **Dorsal pathway (Parietal pathway):** The "Where" or "How" pathway. Primarily receives magnocellular input. It projects to the posterior parietal cortex and is concerned with motion detection, spatial relationships, and guiding eye movements.
2.  **Ventral pathway (Temporal pathway):** The "What" pathway. Primarily receives parvocellular input. It projects to the inferior temporal cortex and is highly specialized for high-resolution form recognition, facial recognition, and detailed color processing.

### Mechanisms of Color Vision

The decoding of color relies on two major physiological theories that operate at different levels of the visual pathway:

1.  **Trichromatic theory (Young-Helmholtz Theory):** Operates at the receptor level. It postulates that there are three types of cones, each maximally sensitive to a different wavelength of light:
    *   Blue cones (Short wavelength)
    *   Green cones (Medium wavelength)
    *   Red cones (Long wavelength)
    *   The brain interprets the specific color based on the *ratio* of stimulation across these three cone types.

2.  **Opponent-process theory (Neural Theory):** Operates at the level of the retinal ganglion cells, LGN, and visual cortex. It proposes that color perception is controlled by the activity of antagonistic (opponent) neural pathways:
    *   Red vs. Green
    *   Blue vs. Yellow
    *   Black vs. White (Luminance)
    *   For example, an opponent cell might be excited by red light (Red-On) in the center of its receptive field but inhibited by green light (Green-Off) in the surround. This mechanism is crucial for color contrast and explains phenomena like negative afterimages.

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
