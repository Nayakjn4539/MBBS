---
status: pending
tags: []
subject: Physiology
topic: Sensation Of Pain, Itch And Temperature
up: 1171
---

# Fast Pain

Fast pain is a type of pain sensation that is felt within about 0.1 second after a noxious stimulus is applied. It is responsible for the immediate, sharp, and localized warning signal that prompts a rapid [[withdrawal reflex]] to prevent further tissue damage. 

#### Synonyms and Characteristics
*   **Alternative Names:** Sharp pain, pricking pain, acute pain, electric pain, or first pain.
*   **Tissue Distribution:** Felt primarily in the skin and superficial tissues, and is almost never felt in most deep tissues of the body. 
*   **Perception and Localization:** Mediates the discriminative aspect of pain, allowing the individual to precisely localize the site and intensity of the noxious stimulus. 

#### Stimuli and Receptors
*   **Receptors:** The receptors for fast pain are [[free nerve endings]].
*   **Adequate Stimuli:** Fast pain is typically elicited by mechanical or thermal pain stimuli. It is not generally elicited by chemical stimuli.

#### Nerve Fibers and Neurotransmission
*   **Nerve Fibers:** Fast pain signals are transmitted to the spinal cord by Type Aδ fibers.
*   **Fiber Characteristics:** These are small, thinly myelinated axons (2–5 µm in diameter) that conduct impulses at rapid velocities between 6 and 30 m/sec.
*   **Neurotransmitter:** [[Glutamic acid|Glutamate]] is the primary excitatory neurotransmitter released by the presynaptic terminals of Type Aδ fibers in the spinal cord. Glutamate acts instantaneously, with its effects lasting for only a few milliseconds, which perfectly suits the rapid nature of this pain modality.

#### Central Pathway: The Neospinothalamic Tract
Fast pain is transmitted to the brain via the neospinothalamic tract. The anatomical course involves the following steps:
1.  **First-Order Neurons:** The Type Aδ fibers enter the spinal cord via the dorsal roots and terminate mainly in Lamina I (also known as the lamina marginalis) of the dorsal horns.
2.  **Second-Order Neurons:** In Lamina I, these fibers synapse with second-order neurons. The axons of these second-order neurons cross immediately to the contralateral side of the cord through the [[anterior commissure]].
3.  **Ascending Tract:** After crossing, the fibers turn upward and ascend to the brain via the anterolateral columns.
4.  **Termination:** Most of these fibers bypass the brain stem and project all the way to the ventrobasal complex of the [[thalamus]]. From the thalamus, third-order neurons relay the signals to the [[primary somatosensory cortex]], allowing for precise localization of the pain.

> [!warning] Diagram Alert
> anatomical flowchart showing the pathway of fast pain from cutaneous free nerve endings via type A-delta fibers to lamina I of the dorsal horn, crossing the anterior commissure, ascending the neospinothalamic tract, and terminating in the ventrobasal complex of the thalamus

#### Comparison Table: Fast Pain vs. Slow Pain

| Feature | Fast Pain | Slow Pain |
| :--- | :--- | :--- |
| **Onset** | < 0.1 seconds | > 1 second (gradually increases) |
| **Alternative Names** | Sharp, acute, pricking, first pain | Aching, dull, chronic, second pain |
| **Nerve Fibers** | Type Aδ fibers (Myelinated) | Type C fibers (Unmyelinated) |
| **Conduction Velocity** | 6 - 30 m/sec | 0.5 - 2.0 m/sec |
| **Primary Stimuli** | Mechanical and thermal | Chemical, mechanical, and thermal |
| **Neurotransmitter** | Glutamate | Substance P and Glutamate |
| **Ascending Pathway** | Neospinothalamic tract | Paleospinothalamic tract |
| **Spinal Termination** | Lamina I (Lamina marginalis) | Laminae II and III ([[Substantia gelatinosa]]) |
| **Localization** | Highly precise | Poorly localized, diffuse |

#### Mnemonic for Fast Pain
To remember the core features of Fast Pain, use the acronym **FAST**:
*   **F** - **F**irst pain (onset < 0.1 sec)
*   **A** - **A-delta** fibers (myelinated)
*   **S** - **S**harp, **S**hooting, **S**omatosensory cortex localization
*   **T** - **T**hermal and mechanical stimuli (via neospinothalamic **T**ract)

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
