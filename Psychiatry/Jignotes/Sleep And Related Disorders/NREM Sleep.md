---
status: pending
tags: []
subject: Psychiatry
topic: Sleep And Related Disorders
up: 136
---

# NREM Sleep

# Non-Rapid Eye Movement (NREM) Sleep

## Introduction and Overview
Non-Rapid Eye Movement (NREM) sleep, also known as **orthodox sleep**, **quiet sleep**, or **synchronized sleep**, constitutes approximately 75% to 80% of total sleep time in a healthy adult. It is a foundational restorative state characterized by decreased brain activation, lowered metabolic rates, and an actively relaxed physical body. NREM sleep regularly alternates with REM (Rapid Eye Movement) sleep in 90- to 110-minute ultradian cycles, with NREM dominating the first one-third of the night.

## Stages of NREM Sleep and Electrophysiological (EEG) Criteria
Historically divided into four stages by Rechtschaffen and Kales, the American Academy of Sleep Medicine (AASM) modernized the classification into three distinct stages: **N1, N2, and N3** (combining the former stages 3 and 4 into a single deep-sleep stage).

*Mnemonic for Sleep Stages & Brain Waves:*
**BATS D**rink **B**lood
*   **B**eta (Awake, alert/active)
*   **A**lpha (Awake, eyes closed/relaxed)
*   **T**heta (N1 - Light sleep)
*   **S**pindles & K-complexes (N2)
*   **D**elta (N3 - Deepest sleep)
*   **B**eta/Sawtooth (REM - Paradoxical sleep)

| NREM Stage | EEG Waveforms | Key Clinical Characteristics |
| --- | --- | --- |
| **Stage N1** <br> *(Transitional / Light Sleep)* | **Theta waves** (4-7 Hz) <br> Vertex sharp waves | <ul><li>Loss of awake Alpha waves</li><li>Slow rolling eye movements</li><li>Presence of **Hypnic jerks** (sleep starts) or feelings of falling</li><li>Occupies ~5% of sleep</li></ul> |
| **Stage N2** <br> *(Intermediate Sleep)* | **Sleep Spindles** (11-16 Hz bursts) <br> **K-Complexes** (negative sharp wave followed by a positive slow wave) | <ul><li>Cessation of eye movements</li><li>Accounts for the largest percentage of sleep (~50%)</li><li>Arousal threshold increases</li><li>**Bruxism** (teeth grinding) commonly presents here</li></ul> |
| **Stage N3** <br> *(Slow-Wave Sleep / Deep Sleep)* | **Delta waves** (0.5-2 Hz, high amplitude >75 μV) | <ul><li>Previously known as Stages 3 and 4</li><li>Deepest, most **restorative sleep**</li><li>Maximum arousal threshold (hardest to wake up)</li><li>Predominates in the **first one-third of the night**</li><li>Stage where **NREM Parasomnias** occur (e.g., sleepwalking, night terrors)</li></ul> |

## Neurobiology and Regulation
The induction and maintenance of NREM sleep rely on a highly synchronized interplay of neurochemicals and brain nuclei that suppress the ascending reticular activating system (ARAS).

### Key Brain Centers
*   **Ventrolateral Preoptic Nucleus (VLPO):** Often termed the brain's "sleep switch," the VLPO in the anterior hypothalamus contains specialized sleep-promoting neurons. These neurons fire rapidly during sleep and are silent during wakefulness. 
*   **Parafacial Zone:** Located in the medulla, this area also contains sleep-promoting neurons that inhibit wake-promoting centers.

### Key Neurotransmitters
*   **GABA (Gamma-Aminobutyric Acid) & Galanin:** The primary inhibitory neurotransmitters secreted by the VLPO. They directly inhibit wake-promoting centers (e.g., the histaminergic tuberomammillary nucleus, noradrenergic locus coeruleus, and orexinergic lateral hypothalamus). Most hypnotic medications (benzodiazepines, Z-drugs) work by enhancing GABA transmission to induce NREM sleep.
*   **Adenosine:** A metabolic byproduct of ATP breakdown that accumulates in the basal forebrain and cortex the longer an individual stays awake (building the *homeostatic sleep drive*). Adenosine excites the VLPO while inhibiting wake-promoting neurons. *Note: Caffeine induces wakefulness by acting as an adenosine receptor antagonist.*

## Physiological Changes During NREM Sleep
NREM sleep represents a state of autonomic stability and physiological rest.

*   **Autonomic Nervous System:** There is a significant increase in parasympathetic tone and a decrease in sympathetic activity.
*   **Cardiovascular & Respiratory Systems:** Blood pressure, heart rate, cardiac output, and respiratory rate decrease to their lowest mean values and are highly stable (especially during Stage N3).
*   **Thermoregulation:** Brain and core body temperatures are downregulated due to an actively lowered hypothalamic temperature set-point.
*   **Endocrine System:** Stage N3 (Slow-Wave Sleep) is strongly associated with a surge in **Growth Hormone (GH)** secretion. Conversely, the HPA axis is at its least active, meaning cortisol release is strongly inhibited during early NREM sleep.

## NREM-Related Parasomnias (Disorders of Arousal)
NREM parasomnias are characterized by partial, incomplete awakenings from deep sleep (Stage N3). Because N3 sleep is concentrated early in the night, these disorders typically occur during the **first one-third of the major sleep episode**. 

*Key unifying features of NREM Parasomnias:*
*   Occur in deep (N3) sleep.
*   Patient has a high arousal threshold (very difficult to wake up).
*   **Amnesia** for the event (the patient will not remember the episode in the morning).
*   Dream recall is either absent or highly fragmentary (unlike nightmares in REM sleep).

### Specific NREM Parasomnias
1.  **Sleepwalking (Somnambulism):**
    *   *Features:* Repeated episodes of rising from bed and engaging in complex, semi-purposeful motor behaviors (e.g., walking, opening doors, eating). The patient has a blank, staring face and is unresponsive to communication.
    *   *Epidemiology:* Peak prevalence is in children aged 4 to 8 years and often resolves spontaneously after adolescence.
2.  **Sleep Terrors (Pavor Nocturnus):**
    *   *Features:* Precipitous, abrupt arousal beginning with a panicky scream or cry. Accompanied by extreme autonomic hyperarousal (tachycardia, diaphoresis, mydriasis, tachypnea).
    *   *Clinical Management:* Attempts to awaken or console the patient are usually unsuccessful and may paradoxically increase agitation.
3.  **Confusional Arousals:**
    *   *Features:* A milder variant where the individual partially awakens, sits up, appears highly confused and disoriented, and typically lies back down to resume sleep without ever leaving the bed.
4.  **Sleep-Related Eating Disorder (SRED):**
    *   *Features:* Recurrent episodes of involuntary eating during sleep, often consuming unusual or hazardous food combinations, leading to unwanted weight gain. Often associated with sedative-hypnotic medications (e.g., zolpidem).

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
