---
status: pending
tags: []
subject: Psychiatry
topic: Depressive Disorders
up: 34
---

# Cyclothymia

# Cyclothymic Disorder (Cyclothymia)

**Cyclothymic disorder**, often referred to as cyclothymia, is a persistent and chronic mood disorder characterized by profound, long-term instability of mood. Patients experience numerous periods of mild depression and mild elation (hypomanic symptoms) that color their entire psychic life. It occupies the milder end of the bipolar spectrum, representing a highly fluctuating but sub-threshold pattern of mood elevation and depression.

Because the mood swings are relatively mild, and the periods of mild elation may actually be highly enjoyable and productive, many individuals with cyclothymia do not seek medical attention. Instead, they are often perceived by others as simply being temperamental, unpredictable, inconsistent, or "moody".

### Diagnostic Criteria (DSM-5 & ICD-10)

To formalize a diagnosis of cyclothymic disorder, strict chronological and symptomatic thresholds must be met to separate it from normal mood fluctuations and major bipolar disorders. 

*   **Duration Requirement:** The fluctuating mood symptoms must persist for at least **2 years** in adults, or at least **1 year** in children and adolescents.
*   **Frequency of Symptoms:** During this required period, the hypomanic and depressive periods must be present for at least half the time.
*   **Symptom-Free Intervals:** The individual has not been without the mood symptoms for more than **2 consecutive months** at a time.
*   **Severity Constraint:** The diagnostic criteria for a Major Depressive Episode, Manic Episode, or full Hypomanic Episode have *never* been met. If a patient ever meets the full criteria for one of these major episodes, the diagnosis must be upgraded to Bipolar I, Bipolar II, or Major Depressive Disorder, and the cyclothymia diagnosis is dropped.
*   **Functional Impairment:** The unpredictable and cyclical mood changes must cause clinically significant personal distress or impairment in social, occupational, or family functioning.
*   **Exclusions:** The symptoms cannot be better explained by a psychotic disorder (e.g., schizophrenia, schizoaffective disorder), and must not be attributable to the physiological effects of a substance of abuse, medication, or a general medical condition (like hyperthyroidism).

### Mnemonic for Cyclothymia: *CYCLES*

To easily recall the core features of Cyclothymia for exams, remember the word **CYCLES**:

*   **C** — **C**hronic mood instability (Lasts at least 2 years in adults, 1 year in children)
*   **Y** — **Y**o-yo moods (Fluctuating sub-threshold hypomanic and depressive symptoms)
*   **C** — **C**riteria for full Major Depressive or Manic episodes are *never* met
*   **L** — **L**oss of mood symptoms for more than 2 months does *not* occur
*   **E** — **E**arly onset (Typically begins in adolescence or early adult life)
*   **S** — **S**ubstances, schizophrenia, and somatic medical conditions are ruled out

### Epidemiology & Demographics

*   **Prevalence:** The lifetime prevalence of cyclothymic disorder is approximately 0.4% to 1% in the general population. In mood disorder clinics, the prevalence ranges from 3% to 5%.
*   **Gender:** The disorder is equally common in males and females in the general population. However, females are more likely to present for clinical treatment than males.
*   **Age of Onset:** Cyclothymia typically has an insidious onset early in life, most commonly in late adolescence or early adulthood. When it occurs in children, the mean age of onset is around 6.5 years.

### Course, Prognosis, & Genetics

Cyclothymia follows a chronic and persistent course. Because it presents early in life, it is sometimes considered a temperamental predisposition to more severe mood disorders. 

*   **Progression Risk:** There is a highly significant **15% to 50% risk** that an individual diagnosed with cyclothymic disorder will subsequently develop Bipolar I or Bipolar II disorder later in life.
*   **Genetic Factors:** Cyclothymia has a strong genetic component and is common in the relatives of patients with bipolar affective disorder. Furthermore, Major Depressive Disorder, Bipolar I, and Bipolar II disorders are more prevalent among the first-degree biological relatives of individuals with cyclothymia than in the general population. There is also an increased familial risk for substance-related disorders.

### Differential Diagnosis

Because mood instability can stem from various psychiatric and organic causes, differentiating cyclothymia requires careful clinical history taking. 

| Differential Diagnosis | Distinguishing Clinical Features |
|---|---|
| **Bipolar I & Bipolar II (with Rapid Cycling)** | <ul><li>Rapid cycling bipolar disorders feature frequent, marked shifts in mood that can superficially resemble cyclothymia.</li><br><li>*Key Difference:* Rapid cycling requires the presence of *full* mood episodes (Major Depressive, Manic, or Hypomanic). Cyclothymia requires that full episodes have *never* occurred.</li></ul> |
| **Borderline Personality Disorder (BPD)** | <ul><li>BPD is characterized by profound, marked shifts in mood that may strongly suggest cyclothymia.</li><br><li>*Key Difference:* BPD is heavily driven by interpersonal triggers (fear of abandonment) and is associated with identity disturbance and deliberate self-harm.</li><br><li>*Note:* If criteria for both are met, both disorders can be diagnosed simultaneously as comorbidities.</li></ul> |
| **Substance/Medication-Induced Mood Disorder** | <ul><li>Frequent mood swings mimicking cyclothymia can be caused by substances, particularly stimulants (e.g., cocaine, amphetamines).</li><br><li>*Key Difference:* Mood swings resolve following the cessation of the offending substance or medication.</li></ul> |
| **Medical Conditions (e.g., Hyperthyroidism)** | <ul><li>Late-onset fluctuating mood symptoms should always raise suspicion for a medical etiology rather than cyclothymia.</li><br><li>*Key Difference:* Symptoms are the direct physiological consequence of a specific, usually chronic, medical condition (identified via labs/physical exam).</li></ul> |

### Treatment & Management

Management of cyclothymia aims to stabilize the mood swings, prevent the progression into full-blown Bipolar I or II disorder, and address the interpersonal and occupational chaos caused by the patient's unpredictability. 

**Pharmacological Interventions**
Treatment heavily relies on mood stabilizers, utilizing a prophylactic approach similar to bipolar disorder management:
*   **Valproate / Divalproate:** Often considered the drug of choice (DOC) for stabilizing the rapid, sub-threshold cycling seen in cyclothymia. *Caution: Highly teratogenic in women of childbearing age.*
*   **Lithium:** Effective for mood stabilization, but requires cautious use and monitoring. *Caution: Avoid or monitor heavily during pregnancy due to the risk of Ebstein's anomaly.*
*   **Lamotrigine:** A very effective mood stabilizer for preventing depressive slumps, noted as being one of the safest options to use during pregnancy.

**Psychological Interventions**
*   **Psychoeducation & Psychotherapy:** Essential for helping the patient recognize that their "moodiness" is a treatable condition. Therapy focuses on repairing interpersonal relationships damaged by unpredictable behavior, teaching coping skills, and monitoring for any escalation of symptoms that could herald a full manic or depressive episode.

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
