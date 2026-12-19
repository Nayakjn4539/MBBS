---
status: pending
tags: []
subject: Physiology
topic: Excitation And Contraction Of Smooth Muscle
up: 130
---

# Action Potentials in Smooth Muscle

#### Resting Membrane Potential (RMP)
* The quantitative voltage of the [[resting membrane potential]] in smooth muscle is highly variable and depends on the momentary condition of the muscle.
* In the normal resting state, the intracellular potential averages between **-50 to -60 mV**, which is about 30 mV less negative than the resting potential of skeletal muscle.
* In unitary smooth muscle (visceral smooth muscle), the membrane potential is unstable and frequently oscillates.

#### The Central Role of Calcium Ions
Unlike nerve fibers and skeletal muscle fibers, which rely almost exclusively on voltage-gated sodium channels for their action potentials, smooth muscle cell membranes contain far more **voltage-gated calcium channels** and very few sodium channels.
* **Generation of the Action Potential:** The inward flow of calcium ions is primarily responsible for generating the [[action potential]] in smooth muscle. 
* **Slow Channel Kinetics:** [[Ion channels and pores|Calcium channels]] open many times more slowly than sodium channels and remain open for a much longer period. This slow gating accounts for the prolonged plateau action potentials seen in some smooth muscle fibers.
* **Dual Task:** The entry of calcium during the action potential is not only responsible for the electrical depolarization but also directly acts on the contractile mechanism to initiate [[smooth muscle contraction]].

#### Types of Action Potentials in Unitary Smooth Muscle
Action potentials occur in unitary smooth muscle in the same self-regenerative way as they do in skeletal muscle. They generally manifest in three distinct forms:

**1. Spike Potentials**
* **Characteristics:** Typical spike potentials have a short duration of **10 to 50 milliseconds** and a relatively low amplitude.
* **Triggers:** They can be elicited by:
  * Electrical stimulation
  * The action of Functional Organization Of The Human Body And Control Of Internal Environment or neurotransmitters
  * Mechanical muscle stretch
  * Spontaneous generation within the muscle fiber itself

**2. Action Potentials with Plateaus**
* **Characteristics:** The onset is similar to a typical spike potential with rapid depolarization, but the repolarization phase is delayed for hundreds of milliseconds up to 1000 milliseconds (1 second).
* **Significance:** The prolonged depolarization accounts for the sustained, prolonged periods of contraction required by certain organs.
* **Locations:** Typically seen in the [[ureter]], the [[uterus]], and certain types of vascular smooth muscle.

**3. Slow Wave Potentials and Pacemaker Activity**
* **Characteristics:** Smooth muscle is often self-excitatory, generating spontaneous slow wave potentials (also known as the [[basal electrical rhythm]] or BER).
* **Mechanism:** These are *not* action potentials; they are spontaneous, sinusoidal fluctuations of the membrane potential that act as a local property of the smooth muscle mass. 
* **Spike Superimposition:** When the peak of a slow wave rises above the threshold level (approximately **-35 mV**), an action potential is triggered. Spike potentials can occur on the rising or falling phase of these sine wave oscillations.
* **Function:** Because these slow waves drive the generation of action potentials, they are known as [[pacemaker waves]]. This mechanism controls the rhythmical contractions of the gut (e.g., [[peristalsis]]).

> [!warning] Diagram Alert
> Graph plotting Membrane Potential vs. Time showing the three types of smooth muscle electrical activity: A typical spike potential, an action potential with a plateau, and spike potentials superimposed over a slow wave potential

#### Depolarization in Multi-Unit Smooth Muscle
Action potentials typically do *not* occur in [[Neuromuscular Junctions of Smooth Muscle#Multi-Unit Smooth Muscle|multi-unit smooth muscle]] (such as the [[Uveal Tract#Ciliary Muscle|ciliary muscle]] of the eye, iris muscle, or piloerector muscles).
* **Size Limitation:** Action potentials usually do not develop because the individual fibers are too small to generate a self-propagating action potential (which normally requires 30 to 40 smooth muscle fibers to depolarize simultaneously).
* **Junctional Potentials:** Instead of an action potential, the autonomic nerve endings secrete neurotransmitters (e.g., [[acetylcholine]] or [[norepinephrine]]) that cause a local depolarization called a **junctional potential**.
* **Electrotonic Spread:** This local depolarization spreads "electrotonically" over the entire fiber, providing all the necessary electrical change to open calcium channels and elicit a muscle contraction.

#### Summary of Smooth Muscle Electrical Activity

| Feature | Spike Potentials | Action Potentials with Plateaus | Slow Waves with Spikes | Multi-Unit Depolarization |
| :--- | :--- | :--- | :--- | :--- |
| **Duration** | 10 - 50 ms | 100 - 1000 ms | Continual sinusoidal waves | Variable, localized |
| **Primary Ions** | Influx of Ca2+ | Prolonged influx of Ca2+ | Fluctuating membrane pumps / Ca2+ | Local Ca2+ influx |
| **Function** | Rapid contraction | Sustained, prolonged contraction | Rhythmical pacing contractions | Localized contraction |
| **Typical Location**| Most visceral smooth muscle | Uterus, ureter, some vascular smooth muscle | Gastrointestinal tract | Iris, piloerector muscles |

*Mnemonic to remember the triggers for smooth muscle spike potentials:* **S H E S**
* **S**pontaneous generation
* **H**ormones
* **E**lectrical stimulation
* **S**tretch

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
