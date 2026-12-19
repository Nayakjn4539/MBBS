---
status: pending
tags: []
subject: Physiology
topic: Motor System
up: 1219
---

# Size Principle

### The Size Principle of Motor Unit Recruitment

The size principle (often referred to as Henneman's size principle) describes the orderly recruitment of motor units to generate graded muscle tension during a [[Mechanism of Skeletal Muscle Contraction|muscle contraction]]. It states that [[motor units]] are recruited in a specific, progressive sequence based on the physical size of their [[alpha motor neurons]], starting from the smallest to the largest.

A [[motor unit]] is defined as a single alpha motor neuron and all the skeletal muscle fibers it innervates. The process of activating an increasing number of these units to generate more force is known as motor unit recruitment.

> [!warning] Diagram Alert
> Flowchart illustrating the sequential recruitment of motor units from small, slow-twitch units to large, fast-twitch units as the demand for muscle force increases

#### Mechanism of the Size Principle
The recruitment order is determined by the intrinsic electrical properties of the alpha motor neurons located in the ventral horn of the spinal cord.

*   **Small Motor Neurons:** Have a smaller soma (cell body), which provides lower membrane capacitance and higher input resistance. According to Ohm’s law ($V = IR$), a given excitatory postsynaptic potential (EPSP) or synaptic current will produce a larger voltage change in a small neuron. Thus, they reach the threshold for an [[action potential]] much faster and with minimal stimulation.
*   **Large Motor Neurons:** Have a larger soma, higher membrane capacitance, and lower input resistance. They require a substantially larger synaptic current to depolarize the membrane to the firing threshold. Therefore, they are only activated when the [[central nervous system]] (CNS) sends a very strong excitatory drive.

#### Sequential Order of Recruitment

**1. Small Motor Units (Slow-Twitch)**
*   **Fiber Type:** Innervate Type I muscle fibers (slow-twitch fibers).
*   **Characteristics:** These fibers contract and relax slowly, generate low-force levels, and are highly resistant to [[muscle fatigue]].
*   **Function:** Recruited first for continuous, low-intensity activities such as maintaining posture or walking.

**2. Medium Motor Units (Fast Oxidative)**
*   **Fiber Type:** Innervate Type IIA muscle fibers (fast-twitch fibers).
*   **Characteristics:** Generate higher levels of force than Type I fibers and have a moderate resistance to muscle fatigue.
*   **Function:** Recruited next when moderate muscle tension is required, such as during light jogging or swimming.

**3. Large Motor Units (Fast Glycolytic)**
*   **Fiber Type:** Innervate Type IIB/IIx muscle fibers (fast-twitch fibers).
*   **Characteristics:** Contract and relax very rapidly, generate the highest levels of force, but fatigue very rapidly.
*   **Function:** Recruited last and only when the muscle requires short bursts of maximal force, such as during heavy weightlifting, sprinting, or jumping.

#### Comparison of Motor Unit Types 

| Motor Unit Size | Innervated Muscle Fiber Type | Force Production | Fatigue Resistance | Recruitment Threshold | Typical Activity |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Small** | Type I muscle fibers (Slow Oxidative) | Low | High | Low (Recruited 1st) | Posture, standing |
| **Medium** | Type IIA muscle fibers (Fast Oxidative) | Moderate | Moderate | Medium (Recruited 2nd) | Brisk walking, jogging |
| **Large** | Type IIB muscle fibers (Fast Glycolytic) | High | Low | High (Recruited 3rd) | Sprinting, jumping |

#### Physiological Significance of the Size Principle
*   **Energy Efficiency:** By recruiting fatigue-resistant Type I muscle fibers first, the body conserves energy and delays overall muscle fatigue during everyday activities.
*   **Smooth and Graded Muscle Contractions:** Ensures that muscle tension scales up in a smooth, graded fashion. As voluntary contraction force increases, the sequential addition of larger motor units prevents jerky, uncontrolled movements. 
*   **Simplified Motor Control:** The central nervous system does not need to compute exactly which motor neurons to fire for a specific task. It simply increases the overall excitatory drive to the [[motoneuron pool]], and the biophysical properties of the neurons inherently dictate the correct order of recruitment.

> **Mnemonic:** 
> **S**mall **S**low **S**tart, **L**arge **L**ast
> (*Small* neurons innervate *Slow* fibers and *Start* first; *Large* neurons innervate fast fibers and are recruited *Last*).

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
