---
status: pending
tags: []
subject: Physiology
topic: Skeletal Muscle Contraction
up: 95
---


# Summation in Skeletal Muscle Contraction

Summation refers to the adding together of individual muscle twitches to increase the overall intensity and force of a [[Mechanism of Skeletal Muscle Contraction|muscle contraction]]. This mechanism allows skeletal muscles to produce graded, finely controlled forces rather than just "all-or-none" twitches. 

In skeletal muscle, summation occurs via two primary mechanisms:
1. **Multiple Fiber Summation** (increasing the number of motor units contracting simultaneously).
2. **Frequency Summation** (increasing the frequency of contraction, which can lead to [[tetanization]]).

---

## Multiple Fiber Summation (Spatial Summation)

Multiple fiber summation occurs when the [[central nervous system]] increases the strength of a muscle contraction by progressively activating more [[motor units]] simultaneously. 

* **Definition of a Motor Unit:** A [[motor unit]] consists of a single alpha motor neuron and all the individual muscle fibers it innervates. 
* **Mechanism:** When a weak signal is sent by the central nervous system to contract a muscle, the smaller motor units of the muscle are stimulated first. As the strength of the signal increases, larger and larger motor units are brought into play.

### The Size Principle
The progressive recruitment of motor units from smallest to largest is known as the **[[Size Principle]]**.
* **Small Motor Units:** Innervated by smaller, highly excitable nerve fibers. They generate less force but are highly resistant to [[muscle fatigue]] (composed mainly of slow-twitch, oxidative fibers).
* **Large Motor Units:** Innervated by larger, less excitable nerve fibers. They are recruited only when a large amount of force is required. They generate more force but fatigue quickly (composed mainly of fast-twitch, glycolytic fibers).
* **Significance:** This principle allows the gradations of muscle force during weak contractions to occur in small, fine steps, whereas the gradations become progressively larger when high amounts of force are needed.

### Asynchronous Firing
During a sustained submaximal contraction, the various motor units fire asynchronously (out of phase with one another). 
* As one motor unit relaxes, another is contracting.
* This **asynchronous firing** causes the individual muscle fiber responses to merge, resulting in a smooth, continuous contraction of the whole muscle rather than a jerky, uncoordinated movement.

---

## Frequency Summation (Temporal Summation)

Frequency summation occurs when the frequency of action potentials sent to a skeletal muscle increases. Because the duration of a mechanical muscle twitch is significantly longer than the duration of the electrical [[action potential]], a second action potential can arrive before the muscle has fully relaxed from the first.

* **Mechanism:** When successive stimuli are delivered at a rapid rate, a new muscle contraction occurs before the preceding one is over. As a result, the second contraction is added partially to the first, increasing the total strength of the contraction.
* **Intracellular Calcium Accumulation:** With each successive action potential, more calcium ions are released from the [[Release of Calcium Ions by Sarcoplasmic Reticulum|sarcoplasmic reticulum]] into the sarcoplasm. Because there is insufficient time for the SERCA pump to re-sequester all the calcium, the cytosolic calcium concentration progressively rises. This facilitates continuous cross-bridge cycling between [[actin]] and [[myosin]].

> [!warning] Diagram Alert
> Graph showing muscle tension over time illustrating single twitches, frequency summation as stimuli get closer together, incomplete tetanus, and finally smooth fused complete tetanus

### Tetanization (Tetany)
As the frequency of stimulation increases further, the individual contractions eventually fuse together completely.
* **Complete Tetanus:** The frequency of stimulation becomes so rapid that the individual twitches are indistinguishable. The contraction appears smooth and continuous, and it reaches its maximum possible tension.
* At this state, enough calcium ions are maintained in the muscle sarcoplasm, even between action potentials, to maintain the full contractile state without any relaxation occurring between the action potentials.

---

## Contrast with Cardiac Muscle

It is extremely important to note that unlike skeletal muscle, **[[cardiac muscle]]** *cannot* undergo summation or tetanization.
* **Physiological Basis:** Cardiac muscle has an extremely long Refractory Period that lasts almost as long as the mechanical contraction itself (about 200-250 milliseconds).
* **Significance:** Because the muscle membrane cannot be re-excited until it has sufficiently relaxed, premature stimuli cannot trigger another contraction that sums with the previous one. This evolutionary adaptation ensures that the heart always relaxes between beats to fill with blood (diastole), preventing a fatal, sustained tetanic contraction of the heart muscle.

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
