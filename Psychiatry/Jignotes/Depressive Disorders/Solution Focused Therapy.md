---
status: pending
tags: []
subject: Psychiatry
topic: Depressive Disorders
up: 40
---

# Solution Focused Therapy

# Solution-Focused Therapy (SFT) in Depressive Disorders

**Solution-Focused Therapy (SFT)**, often referred to as **Solution-Focused Brief Therapy (SFBT)**, is a goal-directed, time-limited psychological intervention. Unlike traditional exploratory therapies that delve deeply into the origins of depressive symptoms, SFT operates on a fundamental principle: **Shift the focus from negative thoughts and past problems to present actions and future solutions**. 

### Core Philosophy
In the context of depressive disorders, patients frequently experience overwhelming ruminations, hopelessness, and a sense of being stuck in their thoughts. SFT bypasses the prolonged analysis of *why* the patient is depressed and instead targets *how* the patient can move forward. It leverages the patient's existing strengths to foster recovery. SFT is utilized not only for unipolar depression but also as a psychological management strategy for bipolar disorder.

### Key Techniques and Core Skills
SFT employs a highly specialized set of conversational tools designed to bypass depressive paralysis and stimulate action:

*   **Goal Negotiation:** Collaboratively setting concrete, achievable, and positive goals for the future rather than focusing solely on symptom reduction.
*   **Resource Activation:** Identifying and utilizing the patient's inherent strengths, skills, and past successes to combat the current depressive episode.
*   **Coping Questions:** Asking how the patient manages to survive and keep going despite the heavy burden of depression (e.g., *How did you manage to get out of bed today despite feeling so low?*). This highlights their resilience.
*   **Scaling Questions:** Using a numerical scale (usually 0 to 10) to help the patient quantify their mood, motivation, or progress. This breaks down the all-or-nothing thinking typical of depression.
*   **Positive Differences (Exception Seeking):** Identifying moments when the depression was absent or less severe, and analyzing what the patient was doing differently during those times.
*   **Engagement Compliments:** Providing genuine validation and praise for the patient's efforts, no matter how small, to rebuild the eroded self-esteem typical of depressive disorders.
*   **The Yes-Set:** Formulating statements and questions that elicit a yes response from the patient, fostering a collaborative and agreeable therapeutic alliance.

### 🧠 Memory Mnemonic for SFBT Core Skills
Remember the mnemonic **S.C.O.R.E.S.** to recall the key components of Solution-Focused Therapy for your exams:
*   **S** - **S**caling questions (quantifying progress)
*   **C** - **C**oping questions (highlighting resilience)
*   **O** - **O**bjective goal negotiation (future-focused targets)
*   **R** - **R**esource activation (utilizing patient strengths)
*   **E** - **E**xceptions to the problem (finding positive differences)
*   **S** - **S**hift focus (from depressive thoughts to actionable steps)

### Comparison Table: Traditional Therapy vs. Solution-Focused Therapy

| Feature | Traditional / Exploratory Therapies | Solution-Focused Therapy (SFT) |
| --- | --- | --- |
| **Primary Focus** | The past and the historical origins of the depression. | The present, the future, and actionable solutions. |
| **Therapeutic Target** | Uncovering deep-rooted conflicts or cognitive distortions. | **Shifting focus from thoughts to actions**.<br>• Discovering what already works for the patient and doing more of it. |
| **Approach to Symptoms** | Detailed analysis of depressive symptoms, deficits, and failures. | **Resource Activation**:<br>• Identifying existing strengths and resilience to overcome current symptoms. |
| **Timeframe** | Often long-term and open-ended. | Time-limited and brief. |
| **Key Interventions** | Interpretations, confronting defenses, free association. | **Scaling questions**, **Coping questions**, and identifying **Positive differences**. |

### Clinical Application in Psychiatry
For a patient presenting with Major Depressive Disorder or the depressive phase of Bipolar Disorder, SFT offers a highly pragmatic approach:
1.  **Immediate Engagement:** SFT's use of *engagement compliments* and the *yes-set* helps quickly establish a therapeutic alliance with a withdrawn, apathetic, or psychomotor-retarded depressed patient.
2.  **Overcoming Hopelessness:** Depressed patients often feel their condition is permanent and inescapable. By asking about *positive differences* (exceptions), the therapist proves to the patient that their mood *does* fluctuate and that relief is possible.
3.  **Encouraging Autonomy:** By focusing on *resource activation*, the therapist empowers the patient to see themselves as capable of initiating change, fostering the self-efficacy needed to sustain long-term recovery.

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
