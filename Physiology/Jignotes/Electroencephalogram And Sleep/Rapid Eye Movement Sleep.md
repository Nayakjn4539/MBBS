---
status: pending
tags: []
subject: Physiology
topic: Electroencephalogram And Sleep
up: 1347
---

# Rapid Eye Movement Sleep

### Rapid Eye Movement Sleep (REM Sleep)

Rapid Eye Movement Sleep (often referred to as REM sleep, paradoxical sleep, or desynchronized sleep) is a highly active state of the brain characterized by distinct electrical, physiological, and autonomic changes. Despite the presence of marked brain activity that closely resembles an awake and alert state, the individual remains deeply asleep and presents a high threshold to arousal by external sensory stimuli.

#### Timing and Distribution in the [[Sleep Cycle]]
*   **Sequence:** A typical night of sleep begins with non-REM sleep (stages 1 through 4), after which the sleep lightens and is followed by the first period of REM sleep.
*   **Duration and Frequency:** The sleep cycle repeats at intervals of approximately 90 minutes throughout the night, with each REM sleep episode lasting for about 10 to 15 minutes. 
*   **Age-related Variations:** The proportion of time spent in REM sleep is highly age-dependent. In neonates and infants, REM sleep occupies about 50% of the total 18–20 hours of daily sleep. This proportion rapidly declines, plateauing at roughly 20% to 25% of total sleep time in young adults, and continues to fall progressively in the elderly.

> [!warning] Diagram Alert
> Line graph demonstrating the distribution of NREM stages 1-4 and REM sleep over a typical 8-hour night in a young adult, highlighting the 90-minute cyclical intervals

#### Electroencephalographic (EEG) Characteristics
*   **EEG Pattern:** The [[electroencephalogram]] during REM sleep demonstrates rapid, low-voltage (low-amplitude), high-frequency activity. This desynchronized nervous activity is remarkably similar to the beta rhythm seen in a fully awake, alert individual.
*   **PGO Spikes:** A hallmark finding in the EEG of REM sleep is the appearance of ponto-geniculo-occipital spikes (PGO spikes). These are phasic, multi-peaked potentials that occur in bursts of three to five. They originate in the pons, travel through the [[lateral geniculate body]] of the [[thalamus]], and terminate in the occipital cortex.

#### Physiological and Autonomic Manifestations
*   **[[Muscle Tone]] (Atonia):** Skeletal muscle tone is profoundly depressed, leading to widespread [[Lower Motor Neurons|hypotonia]] (flaccid paralysis). This occurs due to active inhibition of spinal motor neurons by a group of neurons located near the locus ceruleus in the brainstem. 
*   **Exceptions to Atonia:** The only skeletal muscles spared from this widespread hypotonia are the [[extraocular muscles]] (which cause the characteristic rapid, roving movements of the eyes) and the muscles of the middle ear ossicles (which protect the [[inner ear]]).
*   **Autonomic Excitation:** Unlike the parasympathetic dominance of NREM sleep, REM sleep is associated with strong [[Autonomic Nervous System|sympathetic nervous system]] excitation. This results in an increased heart rate, elevated [[blood pressure]], and rapid, irregular respiration.
*   **[[Thermoregulation]]:** The body loses its ability to regulate core body temperature during this phase.
*   **Genital Changes:** Spontaneous penile erection occurs during REM sleep in males. This physiological feature is clinically utilized in sleep studies to differentiate psychogenic from organic causes of impotence (in organic impotence, REM erections do not occur).
*   **Brain Metabolism:** The brain is highly active, with overall cerebral metabolism and oxygen consumption increasing by as much as 20% compared to the awake state. 

#### Dreams and Memory
Dreaming predominantly occurs during REM sleep. If an individual is awakened directly from this phase, they can easily recall detailed and vivid dreams. Unlike the night terrors associated with deep NREM sleep, the dreams of REM sleep are typically not frightful.

#### Neural and Chemical Mechanisms of REM Sleep
*   **Pontine Reticular Formation:** The physiological mechanisms generating REM sleep are primarily located within the pontine reticular formation. Positron emission tomography (PET) scans reveal increased neuronal activity in the pons, [[amygdala]], and cingulate gyrus during this stage.
*   **[[Acetylcholine]] Mediation:** REM sleep is primarily mediated by the neurotransmitter acetylcholine. Administration of physostigmine (which promotes cholinergic activity) increases the duration of REM sleep, whereas the muscarinic antagonist [[atropine]] suppresses it.
*   **Monoaminergic Interaction:** Transitions between sleep and wakefulness rely on the alternating reciprocal activity of the [[ascending arousal system]]. When the activity of [[norepinephrine]]- and [[serotonin]]-secreting neurons (from the locus ceruleus and raphe nuclei, respectively) decreases, the activity of acetylcholine-containing pontine neurons dominates, triggering the onset of REM sleep. 

#### Differences Between NREM Sleep and REM Sleep
The contrast between non-REM and REM parameters is striking and fundamentally divides the sleep cycle.

| Parameter | NREM Sleep | REM Sleep |
| :--- | :--- | :--- |
| **Timing in sleep-cycle** | Occurs first | Occurs after NREM sleep |
| **Duration (Young Adults)** | ~75% of total sleep | ~25% of total sleep |
| **Autonomic Symptoms** | Sympathetic inhibition (low HR, BP, steady respiration) | Sympathetic excitation (high HR, BP, irregular respiration) |
| **Eye Movements** | Absent | Rapid, roving eye movements occur |
| **Muscle Tone** | Intact (but reduced) | Profoundly depressed (active atonia) |
| **EEG Waves** | Slow-wave, high-amplitude (delta waves in deep stages) | High-frequency, low-voltage (desynchronized) |
| **Dreams** | Poorly remembered, often vague | Vivid, highly memorable |
| **Primary Mechanism** | Inhibition of [[reticular activating system]] | Activation of pontine reticular formation |

*[Table based on data comparing NREM and REM sleep features]*

> **💡 Funny/Easy Mnemonic for REM Sleep Features:**
> Remember the acronym **DREAM**!
> **D** - **D**esynchronized EEG (high frequency, low voltage)
> **R** - **R**apid eye movements & **R**espiration (irregular)
> **E** - **E**rections (penile)
> **A** - **A**tonia of skeletal muscles (except eyes and ears)
> **M** - **M**etabolism increases & **M**emory of vivid dreams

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
