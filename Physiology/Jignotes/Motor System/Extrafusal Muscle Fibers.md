---
status: pending
tags: []
subject: Physiology
topic: Motor System
up: 1225
---

# Extrafusal Muscle Fibers

Extrafusal muscle fibers are the standard, force-generating skeletal muscle fibers that make up the vast bulk of any skeletal muscle. They are responsible for executing voluntary and reflex movements by generating the mechanical tension required for skeletal mobility and postural support. 

#### Structural and Functional Characteristics
*   **Composition:** Form the major contractile mass of a skeletal muscle. 
*   **Innervation:** Strictly innervated by large, rapidly conducting [[alpha motor neurons]] (Aα fibers), which have their cell bodies located in the ventral horn of the spinal cord or in cranial motor nuclei of the brainstem.
*   **Motor Unit:** A single alpha motor neuron and all the extrafusal muscle fibers it innervates collectively form a [[motor unit]]. 
    *   *Rule of Innervation:* While a single alpha motor neuron branches to innervate multiple extrafusal fibers (from a few to thousands), each extrafusal muscle fiber in mammals is supplied by *only one* alpha motor neuron.
*   **Mechanical Role:** Contraction of these fibers physically shortens the muscle, pulling on the tendons to move the attached bone.

> [!warning] Diagram Alert
> anatomical relationship between extrafusal muscle fibers, intrafusal muscle fibers within the muscle spindle, and their respective alpha and gamma motor neuron innervations

#### Relationship with Intrafusal Muscle Fibers
Extrafusal muscle fibers lie functionally and anatomically in parallel with [[intrafusal muscle fibers]], which are specialized sensory structures housed inside the [[muscle spindle]].
*   **Alpha-Gamma Coactivation:** When descending motor pathways stimulate alpha motor neurons to contract the extrafusal muscle fibers, they simultaneously stimulate [[gamma motor neurons]] supplying the intrafusal muscle fibers. 
*   **Unloading Phenomenon:** If extrafusal muscle fibers were to contract alone, the muscle spindle would become slack (unloaded), halting sensory feedback about muscle length. Coactivation ensures the spindle remains taut and sensitive to stretch during muscle shortening.

#### Excitation-Contraction Coupling
The sequence of events translating a neural signal into physical contraction in extrafusal muscle fibers is highly specialized:
1.  **Action Potential Arrival:** An [[action potential]] travels down the alpha motor neuron to the neuromuscular junction (motor end plate).
2.  **Neurotransmitter Release:** [[Acetylcholine]] (ACh) is released from presynaptic vesicles into the [[synaptic cleft]].
3.  **Receptor Binding:** ACh binds to nicotinic acetylcholine receptors on the extensively folded post-synaptic [[sarcolemma]] (muscle membrane).
4.  **End Plate Potential:** Due to a high safety factor, the influx of sodium ions rapidly generates a suprathreshold [[end plate potential]] (EPP), ensuring a propagated muscle action potential.
5.  **Calcium Release:** The action potential travels deep into the fiber via T-tubules, triggering conformational changes in dihydropyridine receptors which open ryanodine receptors on the [[Release of Calcium Ions by Sarcoplasmic Reticulum|sarcoplasmic reticulum]].
6.  **Cross-Bridge Cycling:** Released calcium ions bind to troponin C, moving [[tropomyosin]] and allowing [[myosin]] heads to bind to [[actin]]. ATP hydrolysis drives the "power stroke," sliding the filaments and shortening the sarcomere.

#### Types of Extrafusal Muscle Fibers
Extrafusal muscle fibers are categorized based on their myosin ATPase activity, metabolic pathways, and fatigability. All fibers within a single motor unit are of the same type.

| Feature | Type I Fibers (Slow Oxidative) | Type II Fibers (Fast Glycolytic / Fast Oxidative) |
| :--- | :--- | :--- |
| **Alternative Name** | Red muscle | White muscle |
| **Contraction Speed** | Slow | Fast |
| **Myoglobin Content** | High (appears red) | Low (appears pale/white) |
| **Mitochondrial Density** | High | Low |
| **Primary Energy Source** | Oxidative phosphorylation (aerobic) | Glycolysis (anaerobic) |
| **Fatigability** | Fatigue-resistant | Easily fatigued |
| **Function** | Posture, endurance, sustained movement | Rapid, powerful, burst movements |
| **Motor Neuron Size** | Small alpha motor neurons | Large alpha motor neurons |

#### Motor Unit Recruitment (The Size Principle)
According to the **size principle**, the central nervous system recruits [[motor units]] in a specific order based on the amount of force required:
*   **Low Force Demand:** Small alpha motor neurons innervating **Type I slow-twitch fibers** are recruited first (e.g., maintaining posture, light walking).
*   **High Force Demand:** As required force increases, progressively larger alpha motor neurons innervating **Type II fast-twitch fibers** are recruited to provide burst power (e.g., sprinting, heavy lifting).

**Mnemonic for Muscle Fibers and Innervation:**
**A**lpha acts on **E**xtrafusal to **E**xecute **A**ction.
**G**amma acts on **I**ntrafusal to **I**nform **G**auge (length).
*(Remember: **A-E** vs **G-I**)*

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
