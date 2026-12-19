---
status: pending
tags: []
subject: Physiology
topic: Sensation Of Pain, Itch And Temperature
up: 1182
---

# Warm and Cold Receptors

[[Thermoreceptors]] are sensory receptors specialized to detect changes in temperature. They are predominantly [[free nerve endings]] distributed throughout the superficial layers of the skin, as well as in certain deep tissues. Temperature sensation is mediated by two distinct submodalities: warmth and cold, which operate through distinct pathways and receptor proteins.

#### Anatomical Distribution and Features
*   **Density**: The skin contains discrete cold-sensitive and heat-sensitive spots. There are generally **4 to 10 times as many cold receptors as warm receptors** in most areas of the body.
*   **Location**: Highest density of thermoreceptors is found on the lips, face, and fingers, whereas areas like the trunk have a lower density. 
*   **Morphology**: Both warm and cold receptors lack specialized encapsulations, functioning as free nerve endings situated in the subepidermal layers.

#### Nerve Fiber Classification
Thermal sensations are carried by different classifications of sensory nerve fibers based on their myelination and conduction velocities:
*   **Cold Receptors**: Transmitted primarily by thinly myelinated **Aδ fibers** (conduction velocity of ~12–30 m/s). Some innocuous cold signals are also carried by unmyelinated **Sensation Of Pain, Itch And Temperature**.
*   **Warm Receptors**: Transmitted entirely by unmyelinated **C fibers** (conduction velocity of ~0.5–2 m/s). Because they are unmyelinated, warmth sensation is transmitted more slowly than cold sensation.

#### Temperature Ranges and Discharge Frequencies
Thermoreceptors respond specifically within certain temperature ranges. When skin temperature moves outside the physiological innocuous range, [[nociceptors]] (pain receptors) are recruited.
*   **Freezing/Cold Pain**: Temperatures **below 10°C to 15°C** stimulate cold-pain fibers rather than normal cold receptors. 
*   **Cold Receptors**: Firing begins around **10°C to 15°C**, peaks at **24°C to 25°C**, and fades out slightly above **40°C**.
*   **Warm Receptors**: Firing begins above **30°C**, peaks around **45°C**, and fades out at **49°C**.
*   **Burning/Heat Pain**: Temperatures **above 45°C** stimulate heat-pain fibers. Paradoxically, some cold fibers can also be stimulated by extreme heat (above 45°C), which contributes to the phenomenon where extreme heat can temporarily feel like "freezing cold."

> [!warning] Diagram Alert
> Graph plotting the discharge frequencies of cold pain fibers, cold receptors, warmth receptors, and heat pain fibers against varying skin temperatures (0°C to 60°C)

#### Mechanism of Transduction
Thermal stimuli are converted into electrical signals via the activation of **Transient receptor potential channels (TRP channels)**. These are non-selective cation channels that allow the influx of Na⁺ and Ca²⁺, leading to a [[receptor potential]] and subsequent [[action potential]].

| TRP Channel Type | Primary Sensation | Activation Temperature | Associated Chemical Agonist |
| :--- | :--- | :--- | :--- |
| **TRPA1** | Noxious Cold / Pain | < 17°C | Mustard oil, garlic |
| **TRPM8** | Innocuous Cold | 8°C to 28°C | Menthol, eucalyptol |
| **TRPV4** | Warmth | > 27°C | Osmotic changes |
| **TRPV3** | Warmth | > 31°C | Camphor |
| **TRPV1** | Noxious Heat / Pain | > 45°C | Capsaicin, H⁺ (acid) |
| **TRPV2** | Extreme Heat / Pain | > 52°C | - |

*Mnemonic to remember TRP channels:* 
**"V is for Volcano (TRPVs handle warmth and burning heat), M is for Menthol (TRPM8 handles cold), A is for Absolute zero (TRPA1 handles painful/extreme cold)."**

#### Properties of Thermoreceptors
*   **Phasic-Tonic Adaptation**: Thermoreceptors are highly sensitive to *changes* in temperature rather than steady states. When subjected to an abrupt change (e.g., suddenly dropping the temperature), a cold receptor is strongly stimulated at first. This intense firing fades rapidly during the first few seconds (rapid adaptation) and then progressively more slowly over 30 minutes, settling into a steady, continuous firing rate. They adapt to a great extent, but never 100%.
*   **Spatial Summation**: Because the number of thermoreceptors in any given patch of skin is relatively low, temperature changes affecting a large surface area of the body are much easier to detect than changes affecting a tiny area. The signals from multiple receptors summate centrally.

#### Neural Pathway for Temperature Sensation
Temperature signals follow the **[[Anterolateral system]]** (specifically the [[Lateral spinothalamic tract]]) to reach the brain.
1.  **First-Order Neurons**: Cell bodies reside in the **[[Dorsal root ganglion]]** (DRG). The central processes enter the spinal cord via the tract of Lissauer and ascend or descend 1–2 segments.
2.  **Second-Order Neurons**: The fibers synapse in the **Dorsal horn** of the spinal cord, primarily within laminae I, II (substantia gelatinosa), and III. The axons of these second-order neurons immediately cross (decussate) to the opposite side of the spinal cord through the anterior white commissure. They then ascend via the **Lateral spinothalamic tract**.
3.  **Third-Order Neurons**: Ascending fibers terminate in the reticular formation of the brainstem and in the **[[Ventral posterolateral nucleus]] (VPL)** of the **[[Thalamus]]**. (Temperature signals from the face relay via the [[trigeminal nerve]] to the [[Ventral posteromedial nucleus]] (VPM)).
4.  **Cortical Termination**: From the thalamus, signals project to the **[[Primary somatosensory cortex]]** in the postcentral gyrus for conscious perception and localization of temperature.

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
