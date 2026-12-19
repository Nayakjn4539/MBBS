---
status: pending
tags: []
subject: Psychiatry
topic: Substance Use
up: 185
---

# Alcoholic Hallucinosis

**Definition and Overview**
Alcoholic hallucinosis is a specific, substance-induced psychotic disorder that emerges as a complication of chronic alcohol dependence, typically manifesting during periods of partial or complete abstinence. 
* **Incidence:** It is a relatively rare condition, occurring in approximately 2% to 3% of patients suffering from alcohol dependence.
* **Sensorium:** The single most important defining characteristic of this condition is that it occurs in a **clear sensorium**. Unlike other severe withdrawal states, the patient remains fully alert, oriented, and conscious.

**Clinical Features**
* **Type of Hallucinations:** Auditory hallucinations are by far the most prominent and frequent sensory disturbance. 
* **Content:** The hallucinatory voices are often unstructured. When they do take form, they are characteristically reproachful, maligning, or threatening, though occasionally patients may report hearing pleasant voices. 
* **Insight:** During the active episode, reality testing may be temporarily impaired, but following the resolution of the episode, patients almost always regain insight and realize the hallucinatory nature of their symptoms.
* **Duration:** The hallucinations typically resolve rapidly, usually within a week. Complete recovery is expected within one month, and the symptoms very rarely persist for more than six months. 

**Pathophysiology and Timeline of Alcohol Withdrawal**
To properly diagnose alcoholic hallucinosis, it is essential to understand where it falls within the standard timeline of alcohol withdrawal syndromes following the last drink or a significant reduction in intake:
1. **6 to 12 hours (Simple Withdrawal):** Mild tremors (the "shakes" or "jitters"), sweating, autonomic arousal, insomnia, and nausea.
2. **12 to 24 hours (Alcoholic Hallucinosis):** Perceptual disturbances, predominantly auditory hallucinations, presenting in a completely clear sensorium.
3. **12 to 48 hours (Alcoholic Seizures):** Generalized tonic-clonic seizures, historically referred to as "rum fits".
4. **48 to 72 hours (Delirium Tremens):** An acute medical emergency featuring severe autonomic hyperactivity, cardiovascular collapse risk, clouded sensorium, and primarily visual (Lilliputian) or tactile (formication) hallucinations.

**Mnemonic for Alcoholic Hallucinosis: CLEAR**
* **C** - **C**lear sensorium (fully oriented, the key differentiator from DTs)
* **L** - **L**asts usually less than 1 week to 1 month
* **E** - **E**ars (Auditory hallucinations are the hallmark)
* **A** - **A**bstinence or reduction in heavy drinking triggers it
* **R** - **R**ealizes it was an illusion/hallucination post-episode (insight returns)

**Differential Diagnosis**
The most critical clinical task is separating alcoholic hallucinosis from Delirium Tremens (DTs) and primary psychotic disorders such as Schizophrenia.

| Feature | Alcoholic Hallucinosis | Delirium Tremens (DTs) | Paranoid Schizophrenia |
| :--- | :--- | :--- | :--- |
| **Consciousness / Sensorium** | Clear and alert | Clouded, global confusion, severe disorientation | Clear and alert |
| **Predominant Hallucinations** | Auditory <br> • *Threatening or maligning voices* | Visual and Tactile <br> • *Lilliputian visions, formication (insects crawling)* | Auditory <br> • *First rank symptoms, third-person commentary* |
| **Autonomic Hyperactivity** | Mild or absent | Severe <br> • *Fever, tachycardia, hypertension, profuse sweating* | Absent |
| **Timeline / Onset** | 12 to 24 hours after last drink | 48 to 72 hours after last drink (can take up to 1 week) | Insidious onset <br> • *Unrelated to alcohol cessation* |
| **Insight** | Patient usually realizes it was a hallucination after the episode ends | Absent during episode <br> • *Amnesia or spotty recall afterward* | Chronically lacking insight into the illness |
| **Duration** | Usually less than 1 week <br> • *Rarely more than 1 month* | 3 to 7 days <br> • *Requires emergency medical care* | Chronic <br> • *Requires greater than 6 months for diagnosis* |

**Treatment and Management**
Before initiating specific psychiatric treatment, the clinician must rule out or manage any severe physical disorders or co-morbid substance use complications.
* **Supportive Care:** The foundation of treatment includes reassurance, a quiet environment, adequate hydration, and nutritional support. Intravenous or oral Thiamine (Vitamin B1) supplementation is critical to prevent the development of Wernicke-Korsakoff Syndrome.
* **Benzodiazepines:** The first-line pharmacological treatment for alcohol withdrawal symptoms, including alcoholic hallucinosis, is cross-tolerant CNS depressants, specifically benzodiazepines (e.g., chlordiazepoxide, lorazepam, diazepam). These agents effectively manage emergent withdrawal symptoms and prevent the progression into life-threatening states like seizures or delirium tremens.
* **Antipsychotics:** In cases where the hallucinations are refractory to benzodiazepines and supportive care, or if the symptoms are severely distressing and prolonged, a short course of low-dose antipsychotic medication (e.g., Haloperidol, Risperidone) can be utilized. However, antipsychotics must be used with extreme caution during alcohol withdrawal, as they can lower the seizure threshold in patients who are already highly vulnerable to withdrawal seizures.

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
