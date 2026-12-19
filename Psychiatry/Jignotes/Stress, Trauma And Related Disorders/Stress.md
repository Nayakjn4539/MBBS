---
status: pending
tags: []
subject: Psychiatry
topic: Stress, Trauma And Related Disorders
up: 52
---

# Stress

# Stress, Trauma, and Related Disorders: Focus on STRESS

Stress arises from any demanding situation and acts as a psychological or physical trigger. While commonly viewed negatively, stress lies on a spectrum and dictates an individual's level of arousal and functionality.

### Types of Stress
According to the Yerkes-Dodson curve, a healthy amount of stress improves performance, but extremes lead to dysfunction.
*   **Eustress (Positive Stress):** The beneficial form of stress that optimally increases arousal. It motivates the individual, leading to maximum functionality and improved performance.
*   **Distress (Negative Stress):** The detrimental form of stress resulting from excessive and prolonged demands. It causes a significant drop in functionality, severe fatigue, and potential psychological/physical harm.

### Burnout Syndrome
Recognized by the World Health Organization (WHO) as an *occupational phenomenon*, burnout results from chronic workplace stress that has not been successfully managed. 

*Easy-to-Remember Mnemonic for Burnout Features:* **D.I.E.**
*   **D - Detached:** Feeling detached or disconnected from work, often accompanied by cynical or negative feelings toward one's job.
*   **I - Ineffectiveness:** A noticeable reduction in professional efficacy and productivity.
*   **E - Exhaustion:** Profound physical and psychological depletion.

### Medical and Neurological Effects of Chronic Stress
Chronic stress profoundly affects the biopsychosocial axis and can manifest as severe medical and psychiatric morbidities. 
*   **Psychoneuroimmunological Diseases:** Chronic stress triggers and exacerbates autoimmune disorders by altering immune-brain interactions.
*   **Systemic Medical Ailments:** Persistent stress increases the risk of essential hypertension, cardiovascular disease, hyperlipidemia, diabetes mellitus, asthma, and irritable bowel syndrome.
*   **Neurological Consequences:** Prolonged stress can lead to cognitive decline and increases the risk of dementia.

### Life Events and Stress-Related Psychiatric Disorders
A *life event* is any major occurrence carrying a positive or negative psychological impact. These events can act as predisposing or precipitating factors for a spectrum of psychiatric illnesses. When an individual's coping capacity is overwhelmed by severe or continued stress, maladaptive responses occur, directly causing specific trauma- and stressor-related disorders.

*Overview of Stress and Trauma-Related Psychiatric Disorders*

| Disorder | Stressor Type & Onset | Duration | Key Clinical Features & Explanations |
| :--- | :--- | :--- | :--- |
| **Acute Stress Reaction** | Exceptional physical/mental stressor (e.g., natural catastrophe, accident).<br>Onset is immediate or within minutes. | Resolves rapidly, usually within 2 to 3 days (often within hours). | Initial "daze" with narrowing of attention and disorientation.<br>Followed by withdrawal (dissociative stupor) or agitation/over-activity (flight reaction).<br>Accompanied by autonomic panic signs (tachycardia, sweating, flushing). |
| **Acute Stress Disorder (DSM-5)** | Exposure to actual or threatened death, serious injury, or sexual violence. | 3 days to less than 1 month following exposure to the trauma. | Must include a minimum of nine symptoms from domains of intrusion (flashbacks), negative mood, dissociation (amnesia), avoidance, and hyperarousal.<br>If symptoms persist beyond 1 month, the diagnosis changes to PTSD. |
| **Post-Traumatic Stress Disorder (PTSD)** | Exceptionally threatening or catastrophic event that would cause pervasive distress in almost anyone. | Greater than 1 month.<br>Can be delayed onset (emerging months or years after the trauma). | **Re-experiencing:** Intrusive flashbacks, traumatic nightmares.<br>**Avoidance:** Evading thoughts, feelings, or external trauma reminders.<br>**Negative Cognitions:** Emotional numbing, anhedonia, estrangement from others.<br>**Hyperarousal:** Exaggerated startle, hypervigilance, insomnia, irritability. |
| **Adjustment Disorder** | Significant life change or identifiable stressor (e.g., divorce, loss of job, severe medical illness like HIV or cancer). | Onset within 1 to 3 months of the stressor.<br>Usually resolves within 6 months of stressor removal. | Maladaptive response leading to marked, disproportionate distress.<br>Can present with depressed mood, anxiety, or disturbance of conduct.<br>Unlike PTSD, the stressor does not have to be life-threatening. |

### Coping Mechanisms and Clinical Management
Coping represents the cognitive and behavioral efforts used to manage internal or external demands that exceed a person's resources.

**Maladaptive Coping:**
Includes cognitive or behavioral avoidance, and utilizing substance use (alcohol, drugs) to blunt emotional responses.

**Therapeutic Management of Stress:**
*   **Psychological Therapies (First-Line):** 
    *   *Acceptance and Commitment Therapy (ACT) & Mindfulness:* Proven highly effective in managing general stress, exhaustion, and burnout.
    *   *Cognitive Behavioral Therapy (CBT):* Helps the patient identify negative automatic thoughts and catastrophic thinking associated with stressors.
    *   *Crisis Intervention & Supportive Psychotherapy:* Focuses on building coping skills, stress management training, and environmental manipulation to quickly resolve the stressful life situation.
*   **Pharmacotherapy:** 
    *   Psychopharmacologic interventions are *not* recommended for the management of general stress, exhaustion, or burnout in the absence of a diagnosable psychiatric condition. 
    *   However, if the stress progresses into a full Adjustment Disorder, Acute Stress Disorder, or PTSD, targeted use of anxiolytics (like short-term benzodiazepines) or antidepressants (SSRIs) may be indicated to manage severe anxiety and depressive symptoms.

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
