---
status: pending
tags: []
subject: Psychiatry
topic: Depressive Disorders
up: 31
---

# Persistent Mood Disorder

# Persistent Mood Disorders

Persistent mood disorders represent a group of chronic, enduring, and usually fluctuating mood disturbances. In these conditions, individual mood episodes are typically not severe enough to be classified as full-blown manic or severe major depressive episodes, but they last for years—sometimes for the greater part of an individual's adult life—and cause significant subjective distress and functional disability.

In the International Classification of Diseases (ICD-10), these are categorized under **F34 Persistent mood [affective] disorders**, which primarily includes **Dysthymia** and **Cyclothymia**.

***

## Persistent Depressive Disorder (Dysthymia)

Historically known as neurotic depression or dysthymia, the DSM-5 consolidated the diagnoses of *chronic major depressive disorder* and *dysthymic disorder* into a single entity called **Persistent Depressive Disorder (PDD)**. 

### Epidemiology and Onset
*   **Prevalence:** The 12-month prevalence in the United States is approximately 0.5% for persistent depressive disorder. 
*   **Demographics:** It is more common in females than in males.
*   **Onset:** Typically begins insidiously early in adult life (late third decade) and lasts for several years, sometimes indefinitely. 

### Clinical Features and Diagnostic Criteria
To diagnose Persistent Depressive Disorder, the following criteria must be met:
1.  **Core Symptom:** A depressed mood (or irritable mood in children and adolescents) for most of the day, for more days than not, lasting for **at least 2 years** in adults, or **at least 1 year** in children and adolescents.
2.  **Associated Symptoms:** While depressed, the patient must exhibit **two or more** of the following symptoms:

> **Mnemonic to remember PDD Symptoms: HE SLAP**
> *   **H**opelessness (pessimistic views of the future)
> *   **E**nergy low or chronic fatigue
> *   **S**leep disturbances (insomnia or hypersomnia)
> *   **L**ow self-esteem (feelings of inadequacy)
> *   **A**ppetite changes (poor appetite or overeating)
> *   **P**oor concentration or difficulty making decisions

3.  **Continuity:** During the 2-year period (1 year for youth), the individual has *never* been without the above symptoms for more than **2 months** at a time.
4.  **Rule Outs:** There has never been a manic or hypomanic episode, and criteria for cyclothymic disorder have never been met. The symptoms are not due to a psychotic disorder, substance use, or a general medical condition (e.g., hypothyroidism).

### The Concept of "Double Depression"
A highly tested and clinically significant concept is **Double Depression**. 
*   **Definition:** This occurs when a patient with underlying chronic dysthymia develops a superimposed acute Major Depressive Episode (MDE).
*   **Significance:** Double depression is associated with a much poorer prognosis and is often highly refractory to standard treatment compared to a single major depressive episode. 

### Management of Persistent Depressive Disorder
The treatment of PDD typically requires a combined approach, as chronic symptoms are deeply ingrained into the patient's cognitive and behavioral baseline.
*   **Pharmacotherapy:** Selective Serotonin Reuptake Inhibitors (SSRIs) are widely considered the first-line treatment. Tricyclic Antidepressants (TCAs) and Monoamine Oxidase Inhibitors (MAOIs) are also effective but are generally reserved for non-responders due to their side-effect profiles. 
*   **Psychotherapy:** Cognitive Behavioral Therapy (CBT) and Interpersonal Therapy (IPT) are highly recommended. Therapy helps address the chronic negative self-appraisal and learned helplessness that often accompany years of low-grade depression. 

***

## Cyclothymia (Cyclothymic Disorder)

Cyclothymia represents a chronic, persistent instability of mood on the bipolar spectrum. It is characterized by cyclical shifts between mild elation and mild depression that do not meet the threshold for full acute episodes.

### Clinical Features and Diagnostic Criteria
1.  **Core Symptom:** Numerous periods of hypomanic symptoms and numerous periods of depressive symptoms that are distinct from each other.
2.  **Threshold:** The hypomanic symptoms are not severe enough to meet full criteria for a Hypomanic or Manic Episode, and the depressive symptoms do not meet the criteria for a Major Depressive Episode.
3.  **Duration:** The symptoms must be present for at least **2 years** in adults (or **1 year** in children and adolescents). 
4.  **Continuity:** The mood swings are present for at least half the time, and the patient has not been symptom-free for more than **2 months** at a time.

### Clinical Presentation & Complications
*   **Ego-Syntonic Hypomania:** Patients often do not seek medical attention during their "up" phases because the mild mood elevation, increased energy, and decreased need for sleep can be highly enjoyable and productive. 
*   **Unpredictability:** The mood swings are often perceived by the patient as entirely unrelated to external life events, leading to a reputation of being moody, temperamental, or unreliable.
*   **Progression Risk:** There is a significant risk (approximately 15% to 50%) that an individual with cyclothymic disorder will eventually develop full Bipolar I or Bipolar II disorder later in life. 
*   **Substance Abuse:** Patients have a high tendency for self-medication, making comorbid alcohol or substance use disorders extremely common.

### Management of Cyclothymia
*   **Pharmacotherapy:** Mood stabilizers are the cornerstone of treatment to dampen the constant oscillation of mood. Drugs of choice include **Valproate** (Divalproex), **Lithium**, and **Lamotrigine**. 
*   **Caution with Antidepressants:** Using antidepressants without a mood stabilizer cover in cyclothymia is notoriously risky, as it can precipitate rapid cycling or fully induce a manic episode. 

***

## Comparative Summary: Dysthymia vs. Cyclothymia

| Feature | Persistent Depressive Disorder (Dysthymia) | Cyclothymic Disorder |
| :--- | :--- | :--- |
| **Primary Mood State** | <ul><li>Chronic, low-grade depressed mood</li></ul> | <ul><li>Alternating periods of mild depression and mild elation (hypomanic symptoms)</li></ul> |
| **Duration Required** | <ul><li>> 2 years in adults</li><li>> 1 year in youth</li></ul> | <ul><li>> 2 years in adults</li><li>> 1 year in youth</li></ul> |
| **Symptom-Free Interval** | <ul><li>Never > 2 months</li></ul> | <ul><li>Never > 2 months</li></ul> |
| **Exclusions** | <ul><li>Must *never* have had a manic or hypomanic episode</li></ul> | <ul><li>Must *never* have met full criteria for Mania, Hypomania, or Major Depressive Episode</li></ul> |
| **Key Complication** | <ul><li>"Double Depression" (superimposed Major Depressive Episode)</li></ul> | <ul><li>Progression to Bipolar I or Bipolar II Disorder</li></ul> |
| **Primary Pharmacotherapy** | <ul><li>Antidepressants (SSRIs first-line)</li></ul> | <ul><li>Mood Stabilizers (Valproate, Lithium)</li></ul> |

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
