---
status: pending
tags: []
subject: Physiology
topic: Sensory Receptors
up: 1133
---


# Nociceptors (Pain Receptors)

Nociceptors are specialized sensory receptors responsible for detecting noxious or potentially tissue-damaging stimuli (nociception). These receptors are exclusively [[free nerve endings]] rather than encapsulated structures. 

### Distribution
*   **Abundant:** Found widely in the superficial layers of the skin and in specific deep tissues such as the periosteum, arterial walls, joint surfaces, and the dura mater (specifically the falx and tentorium) in the cranial vault.
*   **Absent:** The neural tissue of the brain itself completely lacks nociceptors.

### Classification of Nociceptors by Adequate Stimulus
Nociceptors are categorized based on the specific type of noxious stimulus they detect:
*   **Mechanical nociceptors:** Respond to strong pressure, such as a sharp object or crushing force.
*   **Thermal nociceptors:** Activated by extreme temperatures that can damage tissue, specifically heat above 45°C or severe cold below 20°C.
*   **Chemically sensitive nociceptors:** Respond to exogenous irritants or endogenous chemicals released during tissue damage, such as [[bradykinin]], [[histamine]], and high acidity.
*   **Polymodal nociceptors:** Respond to a combination of mechanical, thermal, and chemical stimuli; these are primarily associated with unmyelinated nerve fibers.

### Nerve Fibers Transmitting Pain
Pain impulses are transmitted to the [[central nervous system]] via two distinct types of afferent nerve fibers, which correlate to the two different qualities of pain experienced after an injury.

| Feature | Aδ Fibers (A-delta) | C Fibers |
| :--- | :--- | :--- |
| **Myelination** | Thinly myelinated | Unmyelinated |
| **Diameter** | 2–5 µm | 0.4–1.2 µm |
| **Conduction Velocity** | 12–35 m/s (Fast) | 0.5–2 m/s (Slow) |
| **Type of Pain Mediated** | [[Fast pain]] / First pain | [[Slow pain]] / Second pain |
| **Pain Quality** | Sharp, pricking, well-localized, discriminative | Dull, aching, intense, diffuse, throbbing |
| **Primary Neurotransmitter** | [[Glutamic acid\|Glutamate]] (acts instantaneously) | Glutamate and Substance P (builds up slowly) |
| **Receptor Type Association** | Mechanical and Thermal nociceptors | Polymodal nociceptors |

> [!warning] Diagram Alert
> table comparing characteristics of a delta fibers and c fibers including diameter myelination conduction speed and neurotransmitters

### Central Terminations in the Spinal Cord
Pain fibers enter the spinal cord via the dorsal root and terminate in highly specific laminae of the dorsal horn before second-order neurons cross the midline to ascend via the [[anterolateral system]] (such as the spinothalamic tract).
*   **Aδ fibers:** Terminate primarily in **Lamina I** (marginal zone), **Lamina V**, and **Lamina X**. 
*   **C fibers:** Terminate primarily in **Lamina I** and **Lamina II**. Lamina II and III are collectively known as the [[substantia gelatinosa]]. 

### Receptor Molecules and Chemical Mediators
At the molecular level, nociceptors express specific ion channels and receptors on their membranes that transducer noxious stimuli into electrical receptor potentials:
*   **TRPV1 (Transient Receptor Potential Vanilloid 1):** A capsaicin receptor that is activated by noxious heat, protons (high acidity), and products of [[inflammation]].
*   **Other Channels:** ASIC (acid-sensing ion channels), TRPA1, P2X, and P2Y.
*   **Nav1.8:** A tetrodotoxin-resistant voltage-gated sodium channel uniquely associated with nociceptive neurons in the dorsal root ganglia.

When tissue is damaged, local cells and immune cells release a "soup" of chemical mediators that either directly activate or sensitize free nerve endings. 

*Mnemonic to remember major endogenous pain mediators:* 
**B**ig **H**urt **P**roduces **S**creams 
*   **B**radykinin
*   **H**istamine
*   **P**rostaglandins
*   **S**erotonin

### Clinical Terminology Related to Nociceptors
*   **[[Hyperalgesia]]:** An exaggerated response to a painful stimulus due to a lowered threshold of nociceptors, often caused by inflammatory mediators like substance P and [[prostaglandins]].
*   **Allodynia:** A state where a stimulus that is normally innocuous (like light touch) elicits pain. This can occur when normally silent wide-dynamic range neurons become overly sensitized.
*   **Neuropathic pain:** Pain resulting directly from injury or disease of the nerves themselves rather than peripheral tissue damage (e.g., [[trigeminal neuralgia]], diabetic neuropathy).

> [!warning] Diagram Alert
> schematic of a pain pathway showing free nerve endings in the skin tracing through a delta and c fibers to the dorsal horn of the spinal cord and ascending via the spinothalamic tract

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
