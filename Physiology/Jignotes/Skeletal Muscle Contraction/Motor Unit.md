---
status: pending
tags: []
subject: Physiology
topic: Skeletal Muscle Contraction
up: 94
---

# Motor Unit

### Definition and Functional Anatomy
A motor unit is the fundamental functional unit of [[Mechanism of Skeletal Muscle Contraction|muscle contraction]]. It consists of a single alpha motor neuron and all the skeletal muscle fibers that are innervated by its axonal branches. 
* The cell bodies of these motor neurons are located in the ventral horn (or anterior horn) of the spinal cord, and their axons exit via the ventral roots to reach the muscle through peripheral nerves.
* When a motor neuron fires an [[action potential]], all the muscle fibers it innervates contract simultaneously.
* The muscle fibers comprising a single motor unit are not clumped together; instead, they are scattered and intermixed throughout the muscle. 

> [!warning] Diagram Alert
> A structural organization of a motor unit showing a single alpha motor neuron in the spinal cord extending its axon to branch and innervate multiple, scattered skeletal muscle fibers

### Motor Unit Size and Motor Control
The number of muscle fibers within a motor unit dictates the level of precision and force the muscle can generate:
* **Fine Motor Control:** Muscles requiring highly delicate, precise, and graded movements (e.g., [[extraocular muscles]], intrinsic muscles of the hand) possess small motor units, with as few as 2 to 6 muscle fibers innervated by a single motor neuron.
* **Gross Motor Control:** Large muscles responsible for posture and powerful, less precise movements (e.g., soleus muscle, gastrocnemius muscle) possess large motor units containing up to 600 muscle fibers per motor neuron. 
* **Average Size:** Across the entire human body, a typical motor unit contains approximately 80 to 100 muscle fibers.

### Classification of Motor Units
All muscle fibers within a single motor unit are of the exact same histochemical and functional type. [[Motor units]] are classified based on their contraction speed, metabolic profile, and fatigability:

| Property | Slow Motor Units (Type I) | Fast Oxidative Motor Units (Type IIa) | Fast Glycolytic Motor Units (Type IIb/IIx) |
| :--- | :--- | :--- | :--- |
| **Fiber Type** | Slow-twitch fibers | Fast-twitch fibers | Fast-twitch fibers |
| **Metabolic Profile** | Oxidative | Oxidative | Glycolytic |
| **Myosin Isoenzyme** | Type I myosin heavy chain | Type IIa myosin heavy chain | Type IIb/IIx myosin heavy chain |
| **Fiber Diameter** | Moderate | Moderate to Large | Large |
| **Force Generated** | Low | Moderate | High |
| **Fatigability** | Low (highly fatigue-resistant) | Moderate | High (rapidly fatiguing) |
| **Primary Function** | Sustained movement, weight-bearing, posture (e.g., standing) | Sustained locomotion (e.g., walking, jogging) | Burst power, rapid forceful movements (e.g., sprinting, jumping) |

### Motor Unit Recruitment and The Size Principle
To produce graded and smooth muscle tension, the [[central nervous system]] controls the activity of motor units through several mechanisms:

1. **The Size Principle:** As the requirement for muscle force gradually increases, the body recruits motor units in a strict, orderly sequence based on their size. 
   * Small motor units (innervated by small-diameter, slow-conducting motor neurons supplying slow-twitch fibers) are recruited first.
   * As greater strength is required, progressively larger motor units (innervated by large-diameter, fast-conducting motor neurons supplying fast-twitch fibers) are recruited.
   * *Mnemonic:* **S**mall **S**low units start the **S**how; **F**ast **F**atigable units finish with **F**orce.
2. **Multiple Fiber Summation (Spatial Summation):** Gradation of a muscle's response is achieved by increasing the total number of active motor units contracting simultaneously.
3. **Frequency Summation (Temporal Summation):** The force of contraction also increases when the discharge frequency of individual motor neurons increases, which can eventually lead to [[tetanization]] (fusion of twitches).
4. **Asynchronous Firing:** During submaximal voluntary contractions, different motor units fire asynchronously (out of phase with one another). This prevents early [[muscle fatigue]] and ensures the overall whole-muscle contraction remains smooth rather than jerky.

### Clinical Assessment and Pathology
* **Electromyography (EMG):** The activity of a motor unit can be clinically evaluated using an EMG. During a voluntary contraction, electrodes record the summed action potentials of the muscle fibers belonging to active motor units (motor unit potentials).
* **Denervation:** If the motor nerve supplying a motor unit is severed, the muscle fibers undergo denervation atrophy and become supersensitive to [[acetylcholine]]. This hypersensitivity results in **fibrillations** (spontaneous, repetitive, invisible contractions of individual muscle fibers). 
* **Fasciculations:** Pathologic spontaneous discharges of an entire lower motor neuron result in **fasciculations**, which are visible, jerky twitches of the group of muscle fibers comprising that motor unit.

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
