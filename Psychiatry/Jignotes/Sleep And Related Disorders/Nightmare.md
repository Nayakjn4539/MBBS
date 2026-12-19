---
status: pending
tags: []
subject: Psychiatry
topic: Sleep And Related Disorders
up: 143
---

# Nightmare

# Nightmare Disorder

## Overview and Clinical Features
Nightmare Disorder is classified under **Rapid Eye Movement (REM)-related parasomnias**. It is characterized by recurrent, highly dysphoric, and extremely vivid dream experiences that generally involve threats to survival, security, physical integrity, or self-esteem. 

*   **Timing:** Nightmares primarily occur during the *second half* of the major sleep episode, corresponding to the period when REM sleep is longest and most prominent.
*   **Arousal and Orientation:** Upon awakening from the nightmare, the individual rapidly becomes alert and fully oriented. 
*   **Recall:** The patient retains a highly detailed and vivid memory of the dream content.
*   **Motor & Autonomic Activity:** Because healthy REM sleep is accompanied by skeletal muscle atonia (sleep paralysis), there is typically *no appreciable vocalization, thrashing, or body motility* during the episode. Mild autonomic arousal (e.g., sweating, tachypnea, tachycardia) may be present. 

## Diagnostic Criteria (DSM-5)
A formal diagnosis requires the following parameters to be met:
1. Repeated occurrences of extended, extremely dysphoric, and well-remembered dreams.
2. The individual becomes rapidly oriented and alert upon waking.
3. The sleep disturbance causes clinically significant distress or impairment in social, occupational, or other important areas of functioning.
4. The symptoms are not attributable to the physiological effects of a substance (e.g., drug of abuse, medication).
5. Coexisting mental and medical disorders do not adequately explain the predominant complaint of dysphoric dreams.

### Specifiers
*   **Duration:**
    *   *Acute:* 1 month or less.
    *   *Subacute:* Greater than 1 month but less than 6 months.
    *   *Persistent:* 6 months or greater.
*   **Severity:**
    *   *Mild:* Less than one episode per week.
    *   *Moderate:* One or more episodes per week, but less than nightly.
    *   *Severe:* Episodes occur nightly.

## Etiology and Precipitating Factors
While occasional nightmares are a normal part of childhood development (affecting 60-75% of children), frequent nightmares in adults warrant a psychiatric and pharmacological workup. 

*   **Trauma and Stress:** Nightmares are a hallmark intrusion symptom of **Posttraumatic Stress Disorder (PTSD)**. In trauma-related conditions, nightmares may replicate the traumatic event exactly ("replicative nightmares") or feature generalized themes of physical aggression and danger.
*   **Medications:** Nightmares can be provoked by pharmacological agents that alter neurotransmitter balances, particularly dopamine and norepinephrine. Common culprits include levodopa (L-DOPA) and $\beta$-adrenergic blockers.
*   **Withdrawal States:** Rebound nightmares are frequently seen during withdrawal from REM-suppressing medications (e.g., SSRIs, MAOIs, and tricyclic antidepressants) as well as during withdrawal from alcohol and CNS depressants.

## Complications
Nightmares are far more than "bad dreams"—they carry severe functional consequences. Individuals often develop a **"fear of sleeping"** resulting in sleep avoidance, chronic sleep deprivation, excessive daytime sleepiness, and irritability. Notably, frequent nightmares are a strong, independent predictor of **suicidal ideation and suicide attempts**.

## Differential Diagnosis: Nightmares vs. Sleep Terrors
It is a common clinical pitfall to confuse Nightmare Disorder with Sleep Terror Disorder (Night Terrors). Using the distinct neurophysiological differences between REM and NREM sleep is the key to differentiating them.

| Feature | Nightmare Disorder | Sleep Terror (Night Terror) |
| :--- | :--- | :--- |
| **Sleep Stage** | REM sleep | NREM sleep (Stages 3 & 4 / Slow-Wave Sleep) |
| **Time of Night** | Second half / last one-third of the night | First one-third of the night |
| **Arousal & Motor** | Minimal motility or vocalization (due to REM atonia) | Intense panicky screams, thrashing, extreme autonomic discharge |
| **Awakening State**| Rapidly becomes alert and fully oriented | Confused, disoriented, highly difficult to arouse |
| **Dream Recall** | Vivid, highly detailed memory of the dream | Complete amnesia or only vague, fragmentary images |

**Helpful Mnemonic to distinguish the two!**
*   **REM** (Nightmares): **R**emember the dream, **E**asily oriented, **M**otor atonia.
*   **NREM** (Night Terrors): **N**o **R**ecall, **E**xtreme **M**otility.

## Management and Treatment
Treatment targets both the frequency of the nightmares and the conditioned fear of going to sleep. 

### Psychotherapy and Behavioral Interventions
*   **Imagery Rehearsal Therapy (IRT):** The gold standard cognitive-behavioral technique for nightmares. The patient is instructed to recall the nightmare, mentally rewrite or "rescript" the ending into a more pleasant, neutral, or triumphant scenario, and visually rehearse this new script during wakefulness.
*   **Exposure, Relaxation, and Rescripting Therapy (ERRT):** This modality combines IRT with targeted exposure and relaxation techniques. It is highly efficacious for nightmares related to trauma.
*   **Other Modalities:** Lucid dreaming therapy (teaching the patient to become aware they are dreaming and actively change the dream narrative), Eye Movement Desensitization and Reprocessing (EMDR), and hypnosis. 

### Pharmacotherapy
*   **Prazosin:** A centrally acting $\alpha$-1 adrenergic antagonist. By blocking excessive noradrenergic tone in the brain during sleep, prazosin is highly effective at eliminating nightmares and nocturnal hyperarousal, particularly in PTSD. <br> *Clinical Pearl:* Always start at a low dose (e.g., 1 mg) and titrate slowly due to the risk of first-dose orthostatic hypotension and dizziness.
*   **Benzodiazepines:** Medications like nitrazepam, triazolam, or clonazepam may suppress nightmare frequency. However, their use requires extreme caution due to the risks of morning somnolence, tolerance, and dependence.
*   **REM-Suppressing Agents:** In refractory cases, low-dose medications that suppress REM sleep (such as tricyclic antidepressants like imipramine or SSRIs) can be utilized, though they must be monitored closely for QT prolongation and anticholinergic side effects. Discontinuation must be done with a slow taper to avoid severe REM-rebound nightmares.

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
