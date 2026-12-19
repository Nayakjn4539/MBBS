---
status: pending
tags: []
subject: Physiology
topic: Skeletal Muscle Contraction
up: 96
---

# Tetanization

### Definition of Tetanization
Tetanization (or tetanic contraction) is a physiological phenomenon where a skeletal muscle remains in a state of continuous, smooth, and sustained contraction without any intermittent relaxation. This occurs when the muscle is stimulated repeatedly at a high frequency, causing individual muscle twitches to fuse together.

### Mechanism: Frequency Summation
The core physiological basis of tetanization is frequency summation (also known as [[temporal summation]]). 

1. **Repetitive Stimulation:** When a motor neuron fires a train of high-frequency [[Action Potential|action potentials]], the subsequent stimuli arrive at the neuromuscular junction before the muscle fiber has had time to relax from the previous twitch.
2. **Intracellular Calcium Accumulation:** Each action potential triggers the release of calcium ions ($Ca^{2+}$) from the [[Release of Calcium Ions by Sarcoplasmic Reticulum|sarcoplasmic reticulum]] into the sarcoplasm. 
3. **Continuous Cross-Bridge Cycling:** Because the frequency of stimulation outpaces the ability of the SERCA pump to re-sequester calcium, cytosolic $Ca^{2+}$ levels remain persistently elevated. 
4. **Sustained Contraction:** High $Ca^{2+}$ continuously binds to troponin C, keeping the [[tropomyosin]] shifted away from the myosin-binding sites on the actin filaments. This allows uninterrupted cross-bridge cycling and maximal tension development.

> [!warning] Diagram Alert
> Graph plotting muscle tension over time, demonstrating individual twitches progressing to frequency summation, then incomplete tetanus, and finally fusing into a smooth plateau representing complete tetanus

### Types of Tetanus
As the frequency of stimulation increases, the muscle progresses through different stages of summation until it reaches maximum tension.

| Feature | Incomplete Tetanus | Complete Tetanus |
| :--- | :--- | :--- |
| **Definition** | Summated muscle contraction with short periods of partial relaxation between stimuli. | A smooth, sustained contraction with absolutely no relaxation between stimuli. |
| **Stimulation Frequency** | Moderate | High (exceeds the critical frequency) |
| **Intracellular Calcium** | Fluctuates slightly but remains above baseline. | Remains consistently high; no drop between stimuli. |
| **Tension Developed** | Submaximal, exhibiting a wavy or rippling tension curve. | Maximal; generates about 4 times the tension of a single muscle twitch. |

### Critical Frequency for Tetanization
The minimum frequency of stimulation required to produce a complete tetanus is called the critical frequency (CF). It is inversely proportional to the twitch duration of the specific muscle fiber.

*   **Formula:** **$CF = 1 / Twitch\ Duration\ (in\ seconds)$**
*   **Fast-twitch muscle fibers:** Have a short twitch duration (e.g., 7.5 to 10 ms). Therefore, they require a *much higher* critical frequency (e.g., ~100 stimuli/second) to achieve tetanization.
*   **Slow-twitch muscle fibers:** Have a longer twitch duration (e.g., up to 100 ms). Therefore, they reach tetanization at a *lower* critical frequency (e.g., ~10 to 30 stimuli/second).

### Skeletal vs. Cardiac Muscle
A vital physiological distinction exists between skeletal muscle and [[cardiac muscle]] regarding their ability to be tetanized. 

| Muscle Type | Can it be Tetanized? | Underlying Reason |
| :--- | :--- | :--- |
| **Skeletal Muscle** | **Yes** | The action potential is very brief (~1–5 ms) compared to the mechanical response (up to 100 ms). The [[Refractory Period\|absolute refractory period]] ends long before the contraction finishes, allowing subsequent stimuli to trigger more calcium release. |
| **Cardiac Muscle** | **No** | Has a prolonged action potential with a distinct plateau phase (~200–300 ms). The absolute refractory period covers almost the entire contraction phase. By the time the muscle is excitable again, relaxation has already begun. |

> **Physiological Significance:** The inability of cardiac muscle to undergo tetanization is a critical evolutionary safeguard. If the heart were to enter complete tetanus, it would remain locked in systole and be unable to undergo ventricular filling during diastole, immediately halting [[cardiac output]] and causing death.

### Clinical Correlate: Pathological Tetanization
While controlled tetanic contraction is a normal part of voluntary movement (like lifting a heavy weight), uncontrolled tetanization is pathological. 
*   **Tetanus toxin (Tetanospasmin):** Produced by *[[Clostridium tetani]]*, this toxin prevents the release of inhibitory neurotransmitters ([[glycine]] and [[Gamma-Aminobutyric Acid|GABA]]) from Renshaw cells in the spinal cord.
*   **Result:** [[Alpha motor neurons]] become hyperactive, firing continuous, high-frequency signals that lead to intense, involuntary tetanic contractions (e.g., lockjaw/trismus, generalized spastic paralysis).

### Mnemonic for Tetanization Mechanism
Remember the word **FUSE** to recall why twitches turn into tetanization:
*   **F**requency of stimulation increases.
*   **U**ninterrupted calcium release from the sarcoplasmic reticulum.
*   **S**ummation of individual muscle twitches.
*   **E**xtra tension generated (up to 4x a single twitch).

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
