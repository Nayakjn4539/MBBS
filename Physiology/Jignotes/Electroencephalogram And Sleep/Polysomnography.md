---
status: pending
tags: []
subject: Physiology
topic: Electroencephalogram And Sleep
up: 1356
---

# Polysomnography

### Polysomnography (PSG)

Polysomnography is a comprehensive, multi-parametric recording of biophysiological changes that occur during sleep. It is the gold standard diagnostic tool for evaluating a variety of [[sleep disorders]] and understanding normal sleep architecture. 

#### Core Components of Polysomnography
A standard sleep study relies on a triad of primary electrophysiological recordings to accurately stage sleep:
*   **[[Electroencephalogram]] (EEG):** Records the spontaneous electrical activity of the brain, specifically reflecting the summation of dendritic postsynaptic potentials of cortical neurons. It is crucial for identifying distinct sleep stages.
*   **Electrooculogram (EOG):** Records eye movements. The cornea is electrically positive relative to the retina, creating a dipole that can be measured during rapid eye movements and slow rolling eye movements.
*   **Electromyogram (EMG):** Records skeletal muscle activity and muscle tone, typically measured from the submental (chin) muscles. 

> [!warning] Diagram Alert
> A polysomnographic tracing comparing EEG, EOG, and EMG waveforms across awake state, NREM stages 1-4, and REM sleep.

---

### Sleep Stages on Polysomnography

Normal sleep is broadly divided into two states: Non-REM sleep (NREM) and REM sleep. A young adult typically enters NREM sleep first, passes through its stages, and then enters REM sleep. This cycle repeats at approximately 90-minute intervals throughout the night. 

#### 1. Awake State
*   **Awake (Alert/Eyes Open):** EEG shows a Beta rhythm (13–30 Hz), characterized by asynchronous, low-voltage, high-frequency activity.
*   **Awake (Relaxed/Eyes Closed):** EEG shows an Alpha rhythm (8–13 Hz) prominently in the parieto-occipital regions.

#### 2. Non-REM sleep (NREM)
NREM sleep accounts for about 75% of total sleep time in normal adults and is divided into distinct stages based on EEG features.

| Sleep Stage | EEG Characteristics | EOG & EMG Findings |
| :--- | :--- | :--- |
| **Stage 1 (N1)** | Low-voltage, mixed-frequency. Emergence of **[[Theta waves]]** (4–7 Hz). | **EOG:** Slow, rolling eye movements.<br>**EMG:** Muscle tone is slightly reduced compared to wakefulness. |
| **Stage 2 (N2)** | Characterized by the sudden appearance of **[[Sleep spindles]]** (12–14 Hz bursts) and high-amplitude **K-complexes**. | **EOG:** Eye movements generally cease.<br>**EMG:** Muscle tone further decreases. |
| **Stage 3 & 4 (N3)** | Often grouped as Slow-wave sleep (SWS). Dominated by slow, high-amplitude **[[Delta waves]]** (0.5–2 Hz or < 4 Hz). | **EOG:** No eye movements.<br>**EMG:** Muscle tone is low. |

#### 3. REM sleep (Paradoxical Sleep)
REM sleep constitutes about 25% of total sleep in adults. It is called "paradoxical sleep" because the EEG pattern mimics an awake, active brain, yet the individual is deeply asleep and difficult to arouse.

*   **EEG:** Desynchronized, rapid, low-voltage, high-frequency activity (similar to [[Beta waves]] or "sawtooth" waves). 
*   **EOG:** Bursts of rapid eye movements.
*   **EMG:** Profound depression of muscle tone (flat EMG / muscle atonia), barring the diaphragm and [[extraocular muscles]].

> **Mnemonic for EEG Waves in Sleep:**
> **B**ats **A**lways **T**hink **S**leep **D**rives **B**rainwaves
> *   **B**eta (Awake, alert)
> *   **A**lpha (Awake, relaxed/eyes closed)
> *   **T**heta (NREM Stage 1)
> *   **S**pindles & K-complexes (NREM Stage 2)
> *   **D**elta (NREM Stage 3/4 - Slow Wave Sleep)
> *   **B**eta-like/Sawtooth (REM sleep)

---

### Differences Between NREM and REM Sleep

| Parameter | Non-REM sleep | REM sleep |
| :--- | :--- | :--- |
| **Timing in sleep cycle** | Occurs first | Occurs after NREM sleep |
| **Duration in adults** | ~75% of total sleep | ~25% of sleep |
| **Autonomic symptoms** | Sympathetic inhibition (Lower HR, BP, respiration) | Sympathetic excitation (Higher/irregular HR, BP, respiration) |
| **Eyeball movement** | No rapid eye movements (slow rolling in N1) | Rapid eye movements occur |
| **Muscle tone** | Inhibited but maintained | Profoundly depressed (muscle atonia) |
| **Dreams** | Dreams are rarely memorized | Dreams are vivid and well-memorized |

---

### Clinical Applications: Diagnosis of Sleep Disorders

Polysomnography is vital for diagnosing a wide range of sleep pathologies, often categorized by the specific sleep stage they disrupt:

*   **[[Narcolepsy]]:** A chronic neurologic disorder of sleep-wake regulation. PSG often reveals a sudden onset of REM sleep (sleep-onset REM) and disrupted sleep architecture, explaining daytime cataplexy (loss of voluntary muscle tone).
*   **Obstructive Sleep Apnea (OSA):** Frequent episodes of upper airway collapse. PSG combined with airflow and respiratory effort sensors will show cessation of breathing > 10 seconds. Patients often have prolonged Stage 1 sleep and markedly reduced Slow-wave sleep (Stages 3 & 4) due to frequent micro-arousals.
*   **[[Parasomnias]] (NREM):** Disorders involving abnormal movements or behaviors during sleep. [[Somnambulism]] (sleepwalking), nocturnal enuresis (bed-wetting), and night terrors typically emerge from deep NREM Slow-wave sleep (Stages 3 and 4).
*   **REM Sleep Behavior Disorder:** Characterized by the loss of the normal muscle atonia seen on the EMG during REM sleep, causing patients to physically act out their dreams. 
*   **Periodic Limb Movement Disorder (PLMD):** Characterized by stereotypical rhythmic extensions of the big toe and dorsiflexion of the ankle and knee. Detected largely via EMG leads placed on the legs.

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
