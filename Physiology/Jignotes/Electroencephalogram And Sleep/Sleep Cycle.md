---
status: pending
tags: []
subject: Physiology
topic: Electroencephalogram And Sleep
up: 1354
---

# Sleep Cycle

### Electroencephalogram (EEG) Waves in Sleep
The [[Electroencephalogram]] (EEG) records spontaneous electrical activity of the brain, reflecting the summated effects of synaptic potentials in cortical neurons. The patterns of EEG waves change characteristically across different stages of wakefulness and the Sleep Cycle. 

*   **[[Beta waves]] (13–30 Hz):** Low-voltage, high-frequency, desynchronized waves. Seen in alert, awake individuals with open eyes, and during REM sleep.
*   **[[Alpha waves]] (8–13 Hz):** Higher amplitude, synchronized waves. Prominent in the parieto-occipital region of an awake, relaxed adult with eyes closed. Disappear during deep sleep.
*   **[[Theta waves]] (4–7 Hz):** Slower frequency waves seen during the transition from wakefulness to sleep (Stage 1).
*   **[[Delta waves]] (0.5–4 Hz):** Very slow, high-amplitude waves characteristic of deep, slow-wave sleep (Stages 3 and 4).

> **Mnemonic for EEG Waves in Sleep Stages:**
> **BATS D**rink **B**lood
> **B**eta (Awake & Alert) → **A**lpha (Awake & Relaxed) → **T**heta (Stage 1) → **S**leep Spindles (Stage 2) → **D**elta (Stages 3 & 4) → **B**eta (REM Sleep)

### Architecture of the Sleep Cycle
The Sleep Cycle alternates between two major phases: Non-Rapid Eye Movement (NREM) Sleep and Rapid Eye Movement (REM) Sleep. 

#### Non-Rapid Eye Movement (NREM) Sleep
NREM sleep accounts for approximately 75% of total sleep time in young adults and is divided into four progressively deeper stages.
*   **Stage 1:** The transition from wakefulness to light sleep. The EEG shows a low-voltage, mixed-frequency pattern with predominant Theta waves.
*   **Stage 2:** Moderately light sleep characterized by the appearance of [[Sleep spindles]] (bursts of 12–14 Hz activity) and K complexes (large, slow biphasic potentials). Muscle tone is progressively reduced.
*   **Stage 3:** Deep sleep begins. The EEG shows a mixture of moderate frequency waves and slower Delta waves. Arousal becomes difficult.
*   **Stage 4:** The deepest stage of sleep, dominated almost entirely by high-amplitude Delta waves. Also called **slow-wave sleep**. Maximum slowing of heart rate, blood pressure, and respiration occurs here. It is highly restorative and very difficult to wake the subject.

#### Rapid Eye Movement (REM) Sleep
REM sleep, also known as Paradoxical Sleep, accounts for about 25% of sleep in adults (but up to 50% in neonates).
*   **EEG Pattern:** Reverts to a high-frequency, low-voltage desynchronized pattern resembling the awake state (mostly Beta waves) despite the individual being deeply asleep.
*   **Physiological Changes:** Triggered by PGO spikes (Ponto-geniculo-occipital potentials). Characterized by rapid, roving movements of the eyes and vivid, memorized dreams.
*   **Muscle Tone:** Profound muscle atonia (complete loss of muscle tone) occurs to prevent the acting out of dreams, though the diaphragm and extraocular muscles remain active.
*   **Autonomic State:** Sympathetic excitation leads to irregular heart rate, blood pressure, and respiration, alongside potential penile erection.

### Progression of the Normal Sleep Cycle
In a typical night, a young adult passes from wakefulness into NREM Stage 1, progresses through Stage 2, and spends 70–100 minutes in Stages 3 and 4. 
1.  After reaching Stage 4, sleep lightens, moving back through Stage 3 and Stage 2.
2.  The first episode of REM sleep then occurs.
3.  This cycle repeats at approximately **90-minute intervals** throughout the night.
4.  As morning approaches, the duration of deep NREM sleep (Stages 3 and 4) decreases, while the duration of REM sleep episodes increases.

> [!warning] Diagram Alert
> Graphical representation of a normal hypnogram showing the progression through NREM stages 1-4 and REM sleep over an 8-hour period, highlighting the 90-minute cycle and longer REM periods near morning

### Comparison of NREM vs. REM Sleep
| Feature | NREM Sleep | REM Sleep |
| :--- | :--- | :--- |
| **Timing in sleep-cycle** | Occurs first | Occurs after NREM sleep |
| **Duration in adults** | 75% of total sleep | 25% of total sleep |
| **EEG Waves** | Slow wave-high amplitude (Delta in deep stages) | High frequency-low voltage (Beta-like) |
| **Autonomic Symptoms** | Parasympathetic dominance (low HR, BP, RR) | Sympathetic excitation (high HR, BP, RR) |
| **Eye Movement** | No rapid eye movements | Rapid eye movements present |
| **Muscle Tone** | Inhibited but maintained | Profoundly depressed (muscle atonia) |
| **Dreams** | Generally not memorized | Vivid and well memorized |

### Neural & Chemical Regulation of Sleep
The transition between wakefulness, NREM, and REM is controlled by the alternating reciprocal activity of ascending pathways and specific neurotransmitters.
*   **Circadian Control:** The [[Suprachiasmatic nucleus]] (SCN) serves as the biological clock, influenced by the light-dark cycle via the retinohypothalamic tract. It regulates the [[Pineal gland]], which synthesizes and releases [[Melatonin]] during darkness to induce sleep.
*   **Wakefulness Promoters:** 
    *   The [[Reticular Activating System]] (RAS) in the brainstem is the main center for alertness.
    *   Orexin (Hypocretin) from the lateral hypothalamus promotes wakefulness. Deficiency leads to [[Narcolepsy]].
    *   [[Histamine]] from the tuberomammillary nuclei and [[Norepinephrine]] from the Locus coeruleus maintain the awake state.
*   **Sleep Promoters:** 
    *   [[Adenosine]] accumulates during wakefulness and induces sleep by inhibiting wake-promoting neurons (blocked by caffeine).
    *   [[Gamma-Aminobutyric Acid|GABA]] from the preoptic nucleus strongly inhibits the thalamus and cortex to promote NREM sleep.
    *   [[Serotonin]] from the Raphe nuclei is heavily involved in initiating and maintaining sleep.
    *   [[Acetylcholine]] from the cholinergic nuclei of the pons specifically drives the onset of REM sleep.

### Sleep Disorders (Parasomnias)
Abnormal events during specific sleep stages are known as parasomnias.
*   **During NREM Sleep (Stages 3 & 4):**
    *   [[Somnambulism]] (Sleepwalking): Most common in children. The individual can walk and avoid obstacles but has no memory of the event.
    *   Nocturnal enuresis (Bed-wetting).
    *   Night terrors (Pavor nocturnus): Sudden arousal with extreme fear, but without vivid dream recall.
*   **During REM Sleep:**
    *   Nightmares: Frightening, vivid dreams that are clearly remembered.
    *   REM sleep behavior disorder: Failure of muscle atonia during REM, leading patients to act out violent dreams.
    *   Bruxism (teeth grinding) typically occurs in REM but can overlap stages.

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
