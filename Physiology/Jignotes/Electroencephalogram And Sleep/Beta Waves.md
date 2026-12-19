---
status: pending
tags: []
subject: Physiology
topic: Electroencephalogram And Sleep
up: 1343
---

# Beta Waves

Beta waves (or beta rhythm) are a specific type of high-frequency, low-voltage waveforms recorded on an [[Electroencephalogram]] (EEG). They are the primary EEG pattern observed during active, alert states of consciousness and during specific phases of the sleep-wake cycle.

#### Characteristics of Beta Waves
*   **Frequency:** High frequency, ranging from **13 to 30 Hz** (cycles per second). 
*   **Amplitude:** Low voltage (generally lower amplitude than alpha or delta waves).
*   **Morphology:** Irregular and **desynchronized**. 

> [!warning] Diagram Alert
> EEG tracings demonstrating the transition from synchronized alpha waves to desynchronized, high-frequency, low-voltage beta waves during eye opening (alpha block)

#### Physiological Occurrence
Beta waves are predominantly observed in two distinct physiological states:

**1. Alert Wakefulness**
*   Beta waves dominate the EEG when a normal adult is awake, alert, and actively processing information.
*   **Alpha Block (Arousal Response):** When a relaxed individual with closed eyes (displaying a dominant alpha rhythm) opens their eyes or focuses their attention on a mental task, the synchronized 8–13 Hz alpha waves are immediately replaced by the irregular, 13–30 Hz low-voltage beta rhythm. This transition is referred to as **alpha block**, **arousal**, or the **alerting response**. 

**2. Rapid Eye Movement (REM) Sleep**
*   During REM sleep (also known as paradoxical sleep), the EEG pattern suddenly shifts from the slow, synchronized waves of deep sleep to a rapid, low-voltage activity that closely resembles the beta rhythm of an awake, alert state.
*   Despite the EEG exhibiting awake-like high-frequency beta waves, the individual is truly asleep, profoundly difficult to arouse, and completely lacks voluntary muscle tone. 
*   This intense cortical activity during sleep is why REM sleep is frequently termed **desynchronized sleep**.

#### Mechanism of Genesis (Desynchronization)
The voltage and morphology of brain waves are determined by the synchronization of neuronal firing in the cerebral cortex.
*   **Synchronous Firing:** When the brain is resting, neurons fire in unison, producing high-voltage, slow waves (e.g., alpha waves).
*   **Asynchronous Firing:** When the brain becomes highly active (such as opening the eyes or engaging in complex thought), neurons begin to fire independently to process different streams of information. 
*   **Signal Nullification:** Because these countless neurons are firing asynchronously, their electrical potentials often have opposing polarities that cancel each other out on the scalp recording. This results in the characteristic **low-voltage, high-frequency, irregular pattern** of beta waves.

#### Summary Profile of Beta Waves

| Feature | Description |
| :--- | :--- |
| **Frequency Range** | 13 - 30 Hz |
| **Voltage** | Low |
| **Synchronization** | Asynchronous / Desynchronized |
| **Associated States** | Alert wakefulness, active thought, REM sleep |
| **Triggering Events** | Opening eyes, focused attention, dreaming |
| **Replaces** | [[Alpha waves]] (during wakefulness), [[Delta waves]] (transitioning to REM) |

> **Mnemonic for EEG Waves (Frequency Order: Highest to Lowest):**
> **B**atman **A**nd **T**he **D**arkness
> **B**eta (>13 Hz) ➔ **A**lpha (8-13 Hz) ➔ **T**heta (4-7 Hz) ➔ **D**elta (<4 Hz)
> *(Remember: **B**eta is for a **B**usy **B**rain!)*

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
