---
status: pending
tags: []
subject: Psychiatry
topic: Sleep And Related Disorders
up: 137
---

# Hypnogram

# Hypnogram and Sleep Architecture

A **hypnogram** is a graphical representation of the various stages of sleep as a function of time. Normal human sleep follows a highly structured, cyclical architecture that alternates between **Non-Rapid Eye Movement (NREM)** sleep and **Rapid Eye Movement (REM)** sleep. 

A typical sleep cycle lasts approximately **90 to 110 minutes**, and a healthy adult typically experiences **4 to 5 cycles** per night. Sleep begins with NREM stages (progressing from N1 to N2 to N3) and is followed by the first REM period.

***

### 🧠 Mnemonic for Sleep EEG Waves

**B**ats **A**re **T**ruly **D**ark & **B**izarre
*(Memorize the dominant EEG waves from Wakefulness through Deep Sleep and REM)*
*   **B**eta: Awake and mentally active
*   **A**lpha: Awake but relaxed (eyes closed)
*   **T**heta: N1 (lightest sleep)
*   **D**elta: N3 (deepest sleep)
*   **B**eta (with saw-tooth): REM (paradoxical sleep)

***

### 🛏️ Stages of Sleep 

#### 1. Wakefulness (Stage W)
*   **EEG Patterns:** Characterized by low-voltage, fast **Beta waves** (>14 Hz) across all areas except the occipital lobe when the person is actively awake. When the person is resting with eyes closed (meditative state), **Alpha waves** (8–13 Hz) become prominent, particularly in the occipital leads.
*   **Physiological Signs:** High tonic muscle activity (EMG) and voluntary eye blinks/movements (EOG).

#### 2. NREM Stage 1 (N1)
*   **Overview:** The first and lightest phase of sleep. Subjectively, individuals may not even realize they are asleep during this stage. In sleep-deprived individuals, brief 5-10 second intrusions of N1 into wakefulness are called *microsleeps*.
*   **EEG Patterns:** Disappearance of alpha waves, replaced by low-voltage, mixed-frequency **Theta waves** (4–7 Hz) and occasional vertex sharp waves.
*   **Key Features:** Slow, rolling eye movements. This stage is classically associated with **hypnic jerks** (sleep starts) or myoclonic jerks, often accompanied by a sensation of falling. 

#### 3. NREM Stage 2 (N2)
*   **Overview:** Constitutes the maximum duration of the sleep cycle, making up about 50% of total sleep time in adults.
*   **EEG Patterns:** Characterized by two hallmark waveforms:
    *   *Sleep Spindles:* Brief bursts of high-frequency (11–16 Hz), low-amplitude waves with a waxing and waning pattern.
    *   *K-Complexes:* High-voltage, biphasic spikes (a negative sharp wave followed immediately by a positive slow wave).
*   **Key Features:** Eye movements cease. **Bruxism** (teeth grinding) is most frequently observed during this stage of sleep.

#### 4. NREM Stage 3 (N3) / Slow-Wave Sleep (SWS)
*   **Overview:** The deepest, most restorative stage of sleep. It has the maximum arousal threshold, making it very difficult to wake a person. SWS is highly prominent in the *first one-third of the night* and progressively diminishes as the night goes on.
*   **EEG Patterns:** Predominant **Delta waves** (<=2 Hz) which are very high-voltage (>75 μV) and slow.
*   **Key Features:** Essential for physiological rest. Notably, **NREM parasomnias** occur strictly in this deep sleep stage. These include:
    *   *Somnambulism* (Sleepwalking)
    *   *Pavor Nocturnus* (Sleep Terrors)
    *   *Nocturnal Enuresis* (Bedwetting)

#### 5. REM Sleep (Stage R / Paradoxical Sleep)
*   **Overview:** Also known as *active sleep* or *desynchronized sleep*. Normal REM latency (time from sleep onset to the first REM phase) is **90 to 100 minutes**. REM sleep maximizes in the *last one-third of the night*, with successive REM periods becoming progressively longer.
*   **EEG Patterns:** Highly active brain showing **Beta waves** with characteristic **saw-tooth waves**, mixed with theta and slow alpha activity. Because the EEG mimics an awake state while the patient is deeply asleep, it is termed *paradoxical sleep*.
*   **Key Features:**
    *   *Muscle Atony:* Profound, generalized paralysis of skeletal muscles (except diaphragm and extraocular muscles) to prevent the acting out of dreams. 
    *   *Phasic Twitches & Eye Movements:* Rapid conjugate eye movements occur in bursts.
    *   *Autonomic Hyperactivity:* Extreme fluctuations in heart rate, respiratory rate, and blood pressure, alongside penile/clitoral tumescence.
    *   *Pathology:* **Nightmares** occur exclusively in REM sleep. **Narcolepsy** is marked by pathological Sleep-Onset REM Periods (SOREMPs)—where REM latency is severely reduced to <15 minutes.

***

### 📊 Summary of Sleep Architecture 

| Sleep Stage | Dominant EEG Waves | Muscle Tone (EMG) & Eye Movements (EOG) | Clinical Highlights & Pathologies |
| :--- | :--- | :--- | :--- |
| **Awake (Eyes Open)** | **Beta** (>14 Hz) | High tonic muscle activity <br> Voluntary eye movements | Normal baseline arousal. |
| **Awake (Eyes Closed)** | **Alpha** (8-13 Hz) | High tonic muscle activity <br> Voluntary eye movements | Meditative state; prominent in occipital leads. |
| **NREM 1 (N1)** | **Theta** (4-7 Hz) | Slightly decreased tone <br> Slow, rolling eye movements | Lightest sleep. <br> **Hypnic jerks** / microsleeps. |
| **NREM 2 (N2)** | **Sleep Spindles** & <br> **K-Complexes** | Low tonic activity <br> Eye movements cease | Makes up ~50% of sleep. <br> **Bruxism** commonly occurs. |
| **NREM 3 (N3)** | **Delta** (<=2 Hz) | Low tonic activity <br> No eye movements | Deepest, restorative sleep. <br> Max in the 1st third of night. <br> **Sleep terrors, sleepwalking, enuresis**. |
| **REM Sleep** | **Beta** + <br> **Saw-tooth waves** | **Profound Atony** (paralysis) <br> Rapid, conjugate eye movements | "Paradoxical sleep." <br> Max in the last third of night. <br> Vivid dreams, autonomic storms, **Nightmares**. <br> Short latency (<15 mins) = **Narcolepsy**. |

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
