---
status: pending
tags: []
subject: Physiology
topic: Excitation And Contraction Of Smooth Muscle
up: 129
---

# Membrane Potentials in Smooth Muscle

The electrical activity of `smooth muscle is distinctly different from that of `skeletal muscle and [[cardiac muscle]]. Because smooth muscle relies heavily on changes in cytosolic calcium for contraction, its membrane properties are uniquely adapted to allow for both rapid and sustained, graded responses.

#### Resting Membrane Potential (RMP)

- The [[Resting Membrane Potential]] (RMP) of smooth muscle is highly variable and unstable compared to skeletal muscle.
- It typically fluctuates between **-30 mV and -70 mV**, with an average normal resting state of **-50 to -60 mV** (which is about 30 mV less negative than skeletal muscle).
- The maintenance and periodic oscillations of the [[membrane potential]] are primarily driven by the electrogenic activity of the `Na+-K+ ATPase pump in the [[sarcolemma]].

#### Action Potentials in Unitary (Visceral) Smooth Muscle

In `unitary smooth muscle (found in the GI tract, uterus, and ureters), the cells act as a functional `syncytium via [[gap junctions]]. Action potentials here generally occur in two distinct forms:

1.  **Spike Potentials:**
    - Similar to those seen in skeletal muscle but last much longer (**10 to 50 milliseconds**).
    - Can be elicited by a variety of external and internal stimuli.
    - _Mnemonic for Spike Potential triggers:_ **SHES**
      - **S**tretch of the muscle
      - **H**ormones acting on `smooth muscle receptors
      - **E**lectrical stimulation
      - **S**pontaneous generation within the muscle fiber itself
2.  **Action Potentials with Plateaus:**
    - The onset is similar to a typical spike potential, but `repolarization is delayed by several hundred to up to 1000 milliseconds.
    - The prolonged `plateau phase accounts for the sustained, prolonged contraction seen in organs like the [[ureter]], [[uterus]] under certain conditions, and some types of `vascular smooth muscle.

> [!warning] Diagram Alert
> graphical representation of different types of smooth muscle action potentials including spike potentials, plateau potentials, and slow waves

#### The Central Role of Calcium Channels

Unlike nerve fibers and skeletal muscle, which rely almost entirely on fast `voltage-gated sodium channels, smooth muscle relies heavily on `voltage-gated calcium channels.

- **Abundance:** The smooth muscle cell membrane has far more `voltage-gated calcium channels` and very few `voltage-gated sodium channels`.
- **Speed:** [[Ion channels and pores|Calcium channels]] open much more slowly and remain open for a longer duration, directly accounting for the prolonged plateau action potentials.
- **Dual Function:** The influx of `calcium ions during the [[action potential]] not only depolarizes the membrane but also acts directly on the contractile mechanism to initiate [[Mechanism of Skeletal Muscle Contraction|muscle contraction]].

#### Slow Wave Potentials and Pacemaker Activity

Some `visceral smooth muscle is self-excitatory, generating spontaneous action potentials without an extrinsic stimulus. This is driven by \*\*Slow Wave Potentials\*\* (also called the [[Basal Electrical Rhythm]] or BER).

- **Nature of Slow Waves:** These are not true action potentials. They are localized, spontaneous sinusoidal fluctuations of the `membrane potential` (oscillations of a few millivolts).
- **Mechanism:** Arise from the shifting activity of the interstitial cells of Cajal, which act as the internal pacemakers for smooth muscle.
- **Triggering Spikes:** When the peak of a slow wave rises above the threshold potential (typically around **-35 mV**), it triggers one or more spike potentials.
- **Result:** The number of spikes generated at the peak of the slow wave directly dictates the strength of the subsequent `muscle contraction`.

#### Depolarization of Multi-Unit Smooth Muscle (Without Action Potentials)

Multi-unit smooth muscle (such as the `muscle of the iris or `piloerector muscles) behaves differently from unitary smooth muscle.

- **Neural Control:** These fibers normally contract in response to `autonomic nerve stimuli rather than spontaneous stretch or slow waves.
- **Junctional Potentials:** The neurotransmitters ([[acetylcholine]] or [[norepinephrine]]) cause local depolarization at the smooth muscle membrane known as a **junctional potential**.
- **Electrotonic Spread:** Because multi-unit fibers are extremely small, this local depolarization spreads electrotonically over the entire fiber, triggering `calcium influx and contraction _without_ generating a true, self-propagating action potential. Simultaneous depolarization of 30-40 fibers is usually required to elicit a true action potential, which multi-unit muscles rarely achieve.

#### Summary Table: Electrical Properties of Smooth Muscle Types

| Feature                      | Unitary (Visceral) Smooth Muscle                                                                                                          | Multi-Unit Smooth Muscle                                |
| :--------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------ |
| **Major Locations**          | [[Right-Sided Heart Failure#Gastrointestinal Tract\|Gastrointestinal tract]], `uterus`, [[ureters]]                                       | [[Iris]], [[ciliary body]], `piloerector muscles`       |
| **Action Potentials**        | Common (`spike potentials` and plateau potentials)                                                                                    | Rare (fibers are too small to propagate them)           |
| **Spontaneous Activity**     | Present (driven by `slow wave potentials`)                                                                                                | Absent                                                  |
| **Stimulus for Contraction** | [[Slow waves]], `stretch, [[Functional Organization Of The Human Body And Control Of Internal Environment\|hormones]], `neurotransmitters | Primarily `autonomic nerve stimuli`                     |
| **Depolarization Type**      | Propagated `action potential` via `gap junctions`                                                                                         | Local `junctional potential` spreading electrotonically |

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
