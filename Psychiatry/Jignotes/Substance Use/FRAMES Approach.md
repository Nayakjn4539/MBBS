---
status: pending
tags: []
subject: Psychiatry
topic: Substance Use
up: 188
---

# FRAMES Approach

# FRAMES Approach in Substance Use Disorders

The **FRAMES** approach is a widely recognized, cost-effective brief intervention model utilized by clinicians, often in office settings, to address substance use, particularly alcohol use disorders. Rooted in the principles of motivational interviewing, this framework provides a structured way to enhance a patient's motivation to change their drinking or drug-use behaviors.

### Core Philosophy
The primary goal of the FRAMES approach is to establish a collaborative therapeutic alliance with the patient. It achieves this by demonstrating a deep understanding of the patient's perspective while gently encouraging them to evaluate the negative consequences of their substance use and the potential benefits of changing their behavior. 

### The Mnemonic Breakdown

To remember the components easily, just think of how a clinician **FRAMES** the conversation to empower the patient toward recovery. 

| Letter | Component | Clinical Explanation & Action |
|---|---|---|
| **F** | **Feedback** | <ul><li>Explain the patient's current medical and psychological condition.</li><li>Provide objective, personalized feedback regarding the risks associated with their alcohol or substance use.</li><li>*Example:* Sharing abnormal liver enzyme results or expressing concern over interpersonal issues linked to drinking.</li></ul> |
| **R** | **Responsibility** | <ul><li>Emphasize that the ultimate choice and responsibility for recovery and change rests squarely on the patient.</li><li>This empowers the patient and heavily reduces clinical defensiveness.</li></ul> |
| **A** | **Advice** | <ul><li>Offer clear, objective, and necessary medical advice to the patient regarding the need to alter their substance use.</li><li>Must be delivered in a non-judgmental, supportive manner.</li></ul> |
| **M** | **Menu** | <ul><li>Provide a "menu" of alternative options for the patient to consider for their recovery journey.</li><li>Options can include pharmacological treatments (drugs), individual counseling, or self-help groups.</li></ul> |
| **E** | **Empathy** | <ul><li>Employ an empathetic, warm, and reflective listening style.</li><li>Show genuine empathy towards the client to build a strong doctor-patient rapport and demonstrate that their viewpoint is understood.</li></ul> |
| **S** | **Self-efficacy** | <ul><li>Emphasize and foster the patient's self-efficacy—their inherent ability to successfully make a change.</li><li>Instill hope and build confidence that behavioral modification and recovery are completely achievable.</li></ul> |

### Clinical Implementation and Goals

*   **Handling Resistance:** During the FRAMES intervention, clinicians must carefully monitor the patient's ambivalence and readiness to change. Resistance from the patient should *never* be met with direct confrontation. Instead, it should be managed through empathetic discussion and collaborative problem-solving.
*   **Encouraging Reflection:** The clinician acts as a guide, helping the patient think through the tangible consequences of their substance use and realize the benefits that modifying their behavior might yield. 
*   **Iterative Process:** Brief interventions like FRAMES are often not a one-time fix. If the patient does not respond initially, the clinician should persistently, yet non-judgmentally, re-apply the approach whenever substance-related issues arise in future clinical visits.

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
