---
status: pending
tags: []
subject: Psychiatry
topic: Emergency And Somatic Psychiatry
up: 220
---

# Seasonal Affective Disorder 1

# Seasonal Affective Disorder (SAD)

**Seasonal Affective Disorder (SAD)** is a clinical specifier applied to recurrent mood disorders—such as **Major Depressive Disorder (MDD)** or **Bipolar Mood Disorder**—characterized by episodes that consistently emerge at a particular time of the year, followed by full remissions during other seasons. 

## Clinical Presentation
Winter depression is the most frequent manifestation of SAD, although summer episodes can occur. In patients with bipolar SAD, it is common to observe depression in the winter months and mania or hypomania in the summer months. 

The clinical picture of winter SAD is heavily dominated by **Atypical Depressive Symptoms**. Instead of classic insomnia and weight loss, these patients experience a unique constellation of vegetative symptoms.

*Mnemonic for Winter SAD Symptoms:* **C-A-R-B-S**
*   **C**arbohydrate craving (intense desire for sweets and starches)
*   **A**typical features (leaden paralysis, extreme fatigue, mood reactivity)
*   **R**ecurrent seasonally (typically occurring in fall/winter)
*   **B**ody weight increase (hyperphagia)
*   **S**leep increase (hypersomnia and decreased physical activity)

## Epidemiology and Risk Factors
*   **Latitude:** The prevalence of winter SAD increases with increasing distance from the equator (higher latitudes) due to shorter winter days.
*   **Gender:** The disorder is significantly more common in women, who are up to four times as likely to be affected as men.
*   **Age:** Younger adults are at a considerably higher risk for winter depressive episodes than older adults.
*   **Genetics:** Family history is a strong predictor, and twin studies suggest a 29% to 43% heritability for seasonality and SAD.

## Etiology and Pathophysiology
The etiology of SAD is primarily linked to changes in the length of daylight and its profound effects on the **hypothalamus** and endogenous circadian rhythms.
*   **Phase-Delayed Circadian Clock:** Patients with SAD often have a delayed biological clock compared to the environmental light-dark cycle. The aberrant phase angle between the clock and the environment triggers depressive symptoms.
*   **Altered Melatonin Secretion:** Shorter daylight hours in winter lead to an extended duration of elevated nocturnal melatonin secretion that spills over into the morning hours.
*   **Decreased Photic Sensitivity:** Some individuals naturally require a higher threshold of environmental light to maintain euthymia (normal mood); the profound light deprivation in late fall and winter falls below this threshold, precipitating a depressive episode.

## DSM-5 Diagnostic Criteria (Specifier "With Seasonal Pattern")
To apply the seasonal pattern specifier to MDD or Bipolar Disorder, the clinical course must rigorously meet the following criteria:
1.  **Temporal Relationship:** A regular, predictable temporal relationship between the onset of mood episodes and a specific time of the year (e.g., fall or winter).
2.  **Characteristic Remissions:** Full remissions (or a switch from depression to mania/hypomania) occur at a characteristic time of the year (e.g., spring).
3.  **Two-Year Pattern:** Two seasonal major depressive episodes have occurred in the past 2 years, with *no nonseasonal episodes* of that polarity occurring during that timeframe.
4.  **Lifetime Predominance:** Seasonal episodes substantially outnumber any nonseasonal episodes over the patient's entire lifetime.

*Important Exclusion:* The episodes cannot be attributed to obvious, recurring psychosocial stressors linked to a season (e.g., regular winter unemployment or the stress of a new school year).

## Management and Treatment Interventions
SAD responds robustly to a combination of somatic, pharmacological, and psychological interventions. The treatment plan is often tailored to the severity of the symptoms and the predictable nature of the recurrences.

| Treatment Modality | Key Details and Mechanisms |
| --- | --- |
| **Phototherapy (Light Therapy)** | • **1st-line treatment** for acute winter SAD.<br>• Utilizes artificial, full-spectrum, UV-filtered white light.<br>• **Intensity:** 2,500 to 10,000 lux.<br>• **Duration:** 15 to 90 minutes daily.<br>• **Timing:** Most effective when administered in the early morning to suppress the extended morning melatonin profiles.<br>• The patient's eyes must remain open to stimulate the retinohypothalamic tract. |
| **Pharmacotherapy** | • **Bupropion XL** (150-300 mg/day) is FDA-approved for the *preventive* treatment of SAD. It is proactively initiated in the autumn before symptoms begin and continued through the spring.<br>• **SSRIs** (Selective Serotonin Reuptake Inhibitors) are frequently utilized and highly effective for acute management once depressive symptoms develop. |
| **Psychotherapy** | • **Cognitive Behavioral Therapy (CBT)** helps correct negative depressive cognitions, incorporates sleep hygiene education, and has demonstrated equal efficacy to light therapy with potential prophylactic benefits against future recurrences. |
| **Alternative / Somatic Options** | • **High-Density Negative Ions:** Regular daily exposure to 2.7 x 10^6 ions/cm3 for 30 minutes shows antidepressant efficacy comparable to bright light therapy.<br>• **Vitamin D Supplementation:** Since Vitamin D deficiency is prevalent in winter, high-dose supplementation (e.g., up to 100,000 IU/day) has shown efficacy in treating seasonal depressed mood, sometimes surpassing bright light therapy. |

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
