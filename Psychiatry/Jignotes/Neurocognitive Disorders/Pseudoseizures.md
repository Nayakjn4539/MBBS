---
status: pending
tags: []
subject: Psychiatry
topic: Neurocognitive Disorders
up: 106
---

# Pseudoseizures

# Psychogenic Nonepileptic Seizures (Pseudoseizures)

### Definition and Terminology
Psychogenic nonepileptic seizures (PNES) are paroxysmal episodes that clinically resemble epileptic seizures but completely lack the abnormal, synchronous electrical brain discharges associated with true epilepsy. Historically referred to as pseudoseizures, psychoseizures, hystero-epilepsy, or dissociative convulsions, these terms are now considered outdated and potentially stigmatizing. When evidence clearly shows incompatibility with a known neurologic disease and malingering has been definitively ruled out, the DSM-5 classifies PNES under *Functional Neurological Symptom Disorder* (Conversion Disorder). 

### Epidemiology and Risk Factors
PNES is a significant clinical entity in psychiatric and neurologic practice. 
*   **Prevalence:** The estimated incidence in the general population ranges from 2 to 33 per 100,000 individuals. However, the prevalence is strikingly high in specialized settings: representing 5 to 25 percent of patients in outpatient epilepsy clinics, and up to 25 to 40 percent of patients admitted to inpatient seizure monitoring units. 
*   **Demographics:** There is a strong female predominance, with the onset of symptoms most commonly occurring in the third decade of life.
*   **Precipitants:** Episodes are highly linked to extreme emotional stress, intrapsychic conflict, and severe psychological trauma. A history of childhood physical and sexual abuse, emotional neglect, or significant family and school-related stressors is profoundly common in these patients.

### Clinical Presentation & Diagnostic Clues
Differentiating PNES from true epileptic seizures based on clinical observation alone can be challenging, but highly distinctive patterns exist. 

***Mnemonic to remember the classic signs of PNES:*** 
Think of the acronym **P-N-E-S**!
*   **P**rolonged duration (often >10 minutes) & **P**elvic thrusting.
*   **N**o post-ictal confusion (and **N**o lab spikes in Prolactin/CPK).
*   **E**yes closed during the event (epileptic patients usually stare with eyes open).
*   **S**ide-to-side head movements & **S**uggestibility (attacks can be triggered or aborted by suggestion).

### Differentiating PNES from Epileptic Seizures
| Clinical Feature | Epileptic Seizures | Psychogenic Nonepileptic Seizures (PNES) |
|---|---|---|
| **Duration of Event** | <ul><li>Usually short, lasting 30-70 seconds</li></ul> | <ul><li>Prolonged, lasting 20-800 seconds or even >10 minutes</li></ul> |
| **Eye Gaze** | <ul><li>Staring, usually with eyes open</li></ul> | <ul><li>Avoidant gaze, eyes actively and tightly closed</li></ul> |
| **Motor Movements** | <ul><li>Stereotyped, synchronous tonic or clonic patterns</li></ul> | <ul><li>Nonstereotyped, asynchronous thrashing</li><br><li>Side-to-side head turning, pelvic thrusting, flailing</li><br><li>True tonic phase is absent</li></ul> |
| **Vocalizations** | <ul><li>Generally absent during the active seizure</li></ul> | <ul><li>Frequent crying, shouting, weeping, or verbalizations during the event</li></ul> |
| **Associated Injuries** | <ul><li>Severe injuries, tongue biting, and urinary incontinence are common</li></ul> | <ul><li>Severe self-injury and incontinence are very rare</li><br><li>If biting occurs, it involves the cheek or lip rather than the tongue</li></ul> |
| **Postictal State** | <ul><li>Present (confusion, drowsiness, headache)</li></ul> | <ul><li>Absent</li><br><li>Rapid return to baseline; memory recall within the event is often preserved</li></ul> |
| **Suggestibility** | <ul><li>Not affected by psychological suggestion</li></ul> | <ul><li>Episodes can often be induced or altered by the examiner's suggestion</li></ul> |

### Diagnostic Investigations
Objective medical testing is crucial for establishing a definitive diagnosis and ruling out organic brain lesions.
*   **Video-EEG (VEEG) Telemetry:** This is the *gold standard* for diagnosing PNES. During a PNES episode, the EEG will demonstrate a completely normal background rhythm without the characteristic epileptiform spike-and-wave electrical discharges of a true seizure. 
*   **Serum Prolactin Level:** In a true generalized tonic-clonic seizure, prolactin levels acutely elevate within 15 to 20 minutes post-seizure and return to normal in about an hour. In PNES, serum prolactin remains completely unchanged from baseline.
*   **Serum Creatine Phosphokinase (CPK):** A major rise in CPK levels 8 to 16 hours after a convulsive event strongly supports a true epileptic seizure. This elevation is absent in PNES.

### Comorbidities
It is imperative to recognize that a diagnosis of PNES does not make the patient immune to other severe conditions. 
*   **True Epilepsy Overlap:** Approximately 20 percent of patients with PNES suffer from a coexisting, genuine epileptic seizure disorder, which vastly complicates the clinical picture.
*   **Psychiatric Comorbidities:** Rates of psychiatric comorbidities are extremely high (ranging from 53% to 100%). The most common co-occurring disorders include Posttraumatic Stress Disorder (PTSD), major depressive disorder, anxiety disorders, and personality disorders (most notably borderline personality disorder).

### Prognosis and Complications
The clinical course of PNES can be incredibly challenging. 
*   Only a minority (roughly one-quarter to one-third) of patients achieve complete remission of their symptoms. 
*   Even if the seizures remit, patients often suffer from persistent somatic complaints (such as severe headaches, reported in up to 77% of patients), significantly decreased occupational status, and a chronically elevated risk of suicide.
*   *Good prognostic indicators* include: acute onset of symptoms, presence of clearly identifiable stressors at onset, a short time interval between the onset of symptoms and the initiation of treatment, and above-average intelligence.

### Management and Treatment
Treating PNES requires a delicate, multidisciplinary approach spanning neurology and psychiatry.
1.  **Delivery of the Diagnosis:** The cornerstone of treatment begins with how the diagnosis is presented by the physician. It must be communicated firmly but positively, reassuring the patient and family that they are not "faking" the seizures and that these involuntary events have a genuine biopsychosocial origin. Any implication of malingering is highly counterproductive and will likely rupture the therapeutic alliance.
2.  **Psychotherapy:** Multimodal psychological therapies are the treatment of choice. *Cognitive Behavioral Therapy (CBT)* is highly effective and aims to uncover underlying psychological conflicts, process trauma, and improve emotional expression and coping skills. 
3.  **Pharmacotherapy:** Antiepileptic drugs offer absolutely no therapeutic benefit for PNES. If the patient does not have a confirmed coexisting epileptic disorder, they should be safely and carefully weaned off seizure medications under neurologic supervision. Psychiatric medications (such as SSRIs) should instead be utilized to target the underlying mood, anxiety, or PTSD symptoms driving the functional impairment.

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
