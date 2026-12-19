---
status: pending
tags: []
subject: Psychiatry
topic: Sleep And Related Disorders
up: 135
---

# REM Sleep

# REM (Rapid Eye Movement) Sleep

Rapid Eye Movement (REM) sleep is a highly active brain state occurring within the sleep cycle, characterized by intense physiological activity and vivid dreaming. It is also referred to as **D-sleep** (desynchronized or dreaming sleep), **active sleep**, or **paradoxical sleep**. It is called "paradoxical" because the electroencephalogram (EEG) resembles an awake, alert state, while the individual remains behaviorally unresponsive and paralyzed.

### Physiology and Clinical Characteristics

REM sleep is not a uniform state; it consists of both continuous (tonic) and episodic (phasic) components. 

| Component | Characteristics |
| :--- | :--- |
| **Tonic Features** <br>*(Persistent throughout REM)* | <ul><li>**EEG Activation:** Low-voltage, mixed-frequency activity with saw-tooth waves and theta activity.</li><li>**Muscle Atonia:** Generalized paralysis of skeletal muscles, preventing the acting out of dreams. The only exceptions are the extraocular muscles and the diaphragm.</li></ul> |
| **Phasic Features** <br>*(Episodic bursts)* | <ul><li>**Eye Movements:** Rapid, conjugate eye movements.</li><li>**Muscle Twitches:** Brief, irregular twitches in small muscle groups.</li><li>**Autonomic Instability:** Brief surges in sympathetic and parasympathetic activity, leading to fluctuations in heart rate, blood pressure, and respiratory rate.</li><li>**Sexual Arousal:** Penile erections and clitoral engorgement occur, regardless of dream content.</li></ul> |

### Timing and Architecture of REM Sleep

*   **Onset (REM Latency):** In a healthy adult, the first REM period typically occurs **90 to 100 minutes** after sleep onset. 
*   **Duration:** The first REM period is short (often less than 10 minutes), but REM periods progressively lengthen as the night advances.
*   **Distribution:** REM sleep is heavily concentrated in the **last one-third of the night**. 
*   **Total Volume:** In an average 8-hour sleep period, an adult spends approximately 1.5 to 2 hours in REM sleep, which accounts for **20% to 25%** of total sleep time.

### Neurobiology of REM Sleep

The induction and maintenance of REM sleep depend on an intricate balance of neurotransmitters in the brainstem (specifically the mesopontine tegmentum). 

*   **REM-On Cells:** **Cholinergic neurons** in the laterodorsal tegmental (LDT) and pedunculopontine tegmental (PPT) nuclei drive the transition into REM sleep.
*   **REM-Off Cells:** **Serotonergic neurons** (dorsal raphe nucleus) and **Noradrenergic neurons** (locus coeruleus) suppress REM sleep. They fall completely silent during REM.
*   **Muscle Atonia Pathway:** Muscle paralysis is mediated by a glutamatergic projection from the subcoeruleus area to the medullary reticular formation. This sends GABAergic and glycinergic inhibitory inputs to the spinal motor neurons, effectively paralyzing the body.
*   **PGO Waves:** Ponto-Geniculo-Occipital (PGO) waves originate in the pons, travel to the lateral geniculate nucleus of the thalamus, and end in the occipital cortex. These waves precede REM sleep and are tightly linked to the generation of rapid eye movements.

*Mnemonic to remember neurotransmitter roles in REM:*
**C**holinergic = **C**reates REM (REM-ON)
**S**erotonin & **N**orepinephrine = **S**tops **N**ightmares/REM (REM-OFF)

### Dreaming and Cognitive Function

*   **Dreaming:** While some mentation occurs in Non-REM (NREM) sleep, REM sleep is the primary stage for complex, temporally unfolding, hallucinatory, and highly emotional dreams. 
*   **Memory Consolidation:** REM sleep is essential for optimal cognitive functioning, specifically playing a critical role in the consolidation of affective and emotional memories.

### Pathologies and Clinical Correlates of REM Sleep

Several psychiatric and neurological disorders feature distinct alterations in REM sleep physiology.

**1. Major Depressive Disorder (MDD)**
Depression is classically associated with specific REM architecture abnormalities, suggesting an underlying cholinergic-aminergic imbalance.
*   **Decreased REM Latency:** REM sleep begins abnormally early.
*   **Increased REM Density:** A higher frequency of rapid eye movements during REM periods.
*   **Increased REM Volume:** A greater proportion of total sleep time is spent in REM, primarily shifted to the first third of the night.
*   *Note:* Selective REM sleep deprivation or general sleep deprivation can produce a rapid, albeit transient, antidepressant effect.

**2. Narcolepsy**
Narcolepsy represents an extreme dysfunction of REM sleep gating mechanisms, largely due to a loss of wake-stabilizing **orexin (hypocretin)** neurons in the lateral hypothalamus.
*   **Sleep-Onset REM Periods (SOREMPs):** REM latency is abnormally short (≤ 15 minutes), meaning patients jump almost directly from wakefulness into REM sleep.
*   **REM Intrusions into Wakefulness:** The classic tetrad of narcolepsy symptoms reflects REM features intruding into waking life:
    *   *Cataplexy:* Sudden loss of muscle tone triggered by emotion (intrusion of REM atonia).
    *   *Sleep Paralysis:* Persistence of REM atonia upon awakening or falling asleep.
    *   *Hypnagogic/Hypnopompic Hallucinations:* Intrusion of REM dreaming into the awake state.

**3. REM Sleep Behavior Disorder (RBD)**
RBD is a parasomnia characterized by the failure of the normal muscle atonia pathway during REM sleep. 
*   Patients actively "act out" their dreams, which are often violent or action-filled, leading to injuries to the patient or their bed partner.
*   **Prognostic Value:** RBD is a massive red flag in neurology/psychiatry. Over 50% of patients with "idiopathic" RBD will eventually develop an alpha-synucleinopathy (e.g., **Parkinson’s disease**, **Lewy Body Dementia**, or **Multiple System Atrophy**), often predating motor or cognitive symptoms by more than a decade.

**4. Nightmare Disorder**
*   Characterized by recurrent, lengthy, highly dysphoric dreams (usually involving threats to survival or security) that lead to abrupt awakenings.
*   Because they occur during REM sleep, nightmares generally happen in the **second half of the night** (when REM periods are longest). Upon waking, the patient is rapidly alert and oriented, with vivid recall of the dream.

### Pharmacological Considerations

*   **REM Suppression:** Most standard antidepressants (SSRIs, TCAs, SNRIs, and MAOIs) strongly suppress REM sleep.
*   **REM Rebound:** Abrupt discontinuation of REM-suppressing medications, or withdrawal from alcohol and CNS depressants, leads to a massive "REM rebound." This presents clinically with intense, vivid dreaming, nightmares, and sleep disruption.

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
