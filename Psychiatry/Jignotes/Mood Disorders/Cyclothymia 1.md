---
status: pending
tags: []
subject: Psychiatry
topic: Mood Disorders
up: 48
---

# Cyclothymia 1

# Cyclothymia (Cyclothymic Disorder)

**Cyclothymia** is a persistent, chronic mood (affective) disorder characterized by a prolonged instability of mood. It involves numerous periods of mild depression (depressive symptoms) and mild elation (hypomanic symptoms) that are distinct from each other but are not severe or prolonged enough to meet the full diagnostic criteria for a Major Depressive Episode or a Hypomanic Episode. 

### Mnemonic for Cyclothymia: **CYCLE**
To easily remember the core diagnostic criteria of Cyclothymia, use the **CYCLE** mnemonic:
*   **C**hronic and continuous: Lasts at least 2 years in adults (1 year in children/adolescents).
*   **Y**o-yoing moods: Alternating periods of hypomanic and depressive symptoms.
*   **C**learly never meets criteria: Full criteria for Major Depressive, Manic, or Hypomanic episodes are never met.
*   **L**ess than 2 months of symptom-free intervals.
*   **E**xcludes other causes: Not due to a medical condition, substance, or psychotic disorder.

### Epidemiology and Demographics
*   **Prevalence:** The lifetime prevalence in the general population is estimated to be between 0.4% and 1%. In mood disorder clinics, the prevalence ranges from 3% to 5%.
*   **Gender:** It is equally common in males and females in the general population, although females are more likely to seek treatment in clinical settings.
*   **Age of Onset:** The disorder usually has an insidious onset, typically developing in late adolescence or early adult life (twenties). In children who present with cyclothymia, the mean age of symptom onset is around 6.5 years.

### Etiology and Risk Factors
*   **Genetic Factors:** There is a strong familial and genetic component. Cyclothymic disorder is highly prevalent in the relatives of patients with Bipolar Disorder. 
*   **Family History:** Major Depressive Disorder, Bipolar I disorder, and Bipolar II disorder are significantly more common among first-degree biological relatives of individuals with cyclothymia compared to the general population.
*   **Associated Risks:** There is an increased familial risk of substance-related disorders.

### Clinical Features & Diagnostic Criteria
Individuals with cyclothymia typically experience mood swings that they perceive as being unrelated to life events. During hypomanic periods, they may display increased energy, mild euphoria, and decreased need for sleep; during depressive periods, they feel tired, inadequate, and brood, yet usually manage to cope with basic daily demands.

| Diagnostic Feature | Clinical Details (DSM-5 & ICD-10) |
| ------------------ | --------------------------------- |
| **Duration of Illness** | • **Adults:** Persistent symptoms for at least 2 years.<br>• **Children and Adolescents:** Persistent symptoms for at least 1 year. |
| **Symptom Presence** | • Hypomanic and depressive periods have been present for at least half the time during the required duration.<br>• The individual has **not** been without symptoms for more than 2 consecutive months. |
| **Threshold Exclusion** | • The criteria for a full Major Depressive Episode, Manic Episode, or Hypomanic Episode have **never** been met. |
| **Other Exclusions** | • Symptoms are not better explained by Schizoaffective Disorder, Schizophrenia, Delusional Disorder, or other psychotic spectrum disorders.<br>• Symptoms are not attributable to the physiological effects of a substance (e.g., drug of abuse, medication) or another medical condition (e.g., hyperthyroidism). |
| **Functional Impact** | • The mood disturbance causes clinically significant distress or impairment in social, occupational, or other important areas of functioning. The unpredictability of the mood swings often leads to the individual being perceived as temperamental, inconsistent, or unreliable. |

### Differential Diagnosis
Distinguishing cyclothymia from other psychiatric conditions requires a careful longitudinal history.

*   **Bipolar I and Bipolar II Disorder with Rapid Cycling:** In cyclothymic disorder, the full criteria for manic, hypomanic, or major depressive episodes are *never* met. Rapid-cycling bipolar disorders require the presence of full mood episodes.
*   **Borderline Personality Disorder (BPD):** BPD is associated with marked, rapid shifts in mood that may mimic cyclothymia. However, BPD includes other core features such as fear of abandonment, unstable self-image, and self-destructive behaviors. If criteria for both are met, both diagnoses can be assigned.
*   **Substance/Medication-Induced Mood Disorder:** Frequent mood swings caused by substance use (especially stimulants) usually resolve upon cessation of the substance.
*   **Medical Conditions:** Conditions like hyperthyroidism or multiple sclerosis can cause mood lability. If the mood swings are a direct pathophysiological consequence of the disease, it is classified as a mood disorder due to another medical condition.

### Course, Prognosis, and Complications
*   **Clinical Course:** Cyclothymia typically pursues a chronic, fluctuating course throughout adult life. The balance between phases of mild depression and mild elation is highly variable.
*   **Progression to Bipolar Disorder:** There is a significant risk (**15% to 50%**) that an individual with cyclothymic disorder will subsequently develop Bipolar I or Bipolar II disorder. If the patient eventually experiences a full manic, hypomanic, or major depressive episode, the cyclothymia diagnosis is dropped and changed to the appropriate bipolar or depressive diagnosis.
*   **Complications:** Individuals with cyclothymia are at an increased risk of developing comorbid conditions, particularly alcohol and substance abuse, as well as sleep disorders.

### Management and Treatment
Treatment aims to stabilize the mood fluctuations, prevent progression to full-blown bipolar disorder, and improve psychosocial functioning.

**1. Pharmacotherapy (Mood Stabilizers)**
*   **Valproate (Divalproex):** Frequently considered a primary drug of choice for managing rapid mood fluctuations and cyclothymia. Note that valproate is absolutely contraindicated in pregnancy due to the risk of neural tube defects.
*   **Lithium:** Highly effective for severe cyclothymic disorder and prevents broad mood swings. Caution is required in females of childbearing age due to the risk of Ebstein's anomaly if taken during pregnancy.
*   **Lamotrigine:** Often utilized, especially when depressive symptoms are the most bothersome feature. It is considered one of the safest mood stabilizers during pregnancy.
*   *Caution regarding Antidepressants:* The use of antidepressants without a concurrent mood stabilizer is strongly discouraged, as they can trigger rapid cycling, worsen mood instability, or induce a switch to mania/hypomania.

**2. Psychological Therapies**
*   **Interpersonal and Social Rhythm Therapy (IPSRT):** Highly effective in stabilizing the patient's daily routines. It involves building a structured daily routine, maintaining strict sleep hygiene, and managing interpersonal relationships to prevent circadian rhythm disruptions that often trigger mood shifts.
*   **Cognitive Behavioral Therapy (CBT):** Helps the patient identify negative cognitive patterns during depressive swings, manage the consequences of impulsive behaviors during hypomanic swings, and develop healthier coping mechanisms for stress.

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
