---
status: pending
tags: []
subject: Psychiatry
topic: Somatization Disorders
up: 84
---

# Astasia Abasia

**Definition and Overview**
Astasia abasia is a specific, highly dramatic functional gait and posture disturbance commonly observed in patients with **Conversion Disorder** (also known as Functional Neurological Symptom Disorder) and **Dissociative Motor Disorders**. The term literally translates to the inability to stand (*astasia*) and the inability to walk (*abasia*). Despite this severe presentation, there is an absolute absence of any underlying organic neurological, cerebellar, or anatomical lesion to explain the deficit. 

**Clinical Presentation & Key Characteristics**
*   **The Gait Pattern**: The patient typically presents with a wildly ataxic, wide-based, jerky, and staggering gait. It is highly irregular and is often described clinically as crosswalking or a waddling gait.
*   **Exaggerated Movements**: The walking attempt is usually accompanied by gross, irregular truncal movements, as well as dramatic thrashing and waving of the arms.
*   **The "Safe" Fall Phenomenon**: Despite the wild and unsteady appearance, patients with astasia abasia *rarely fall*. If they do happen to fall, they almost never sustain injuries, demonstrating a subconscious protective mechanism that breaks their fall.
*   **La Belle Indifférence**: The patient may display an inappropriate lack of concern or anxiety regarding their severe level of physical impairment, a classic psychiatric phenomenon known as *La belle indifférence*.

**Physical Examination & Diagnostic Clues**
*   **Incompatibility with Anatomy**: The ataxia and inability to stand cannot be explained by cerebellar involvement, pyramidal tract lesions, or any other known neurological pathway. Tone, reflexes, and imaging will all be completely normal.
*   **The Role of Suggestion**: The symptoms are highly susceptible to suggestion. A classic examination finding is that a patient who exhibits severe astasia abasia and claims a total inability to walk may still be perfectly capable of dancing when suggested or prompted to do so by the examining physician.
*   **Distraction**: The abnormal movements and the inability to walk may temporarily improve or completely disappear when the patient is unobserved or distracted.

**Mnemonic to Remember Astasia Abasia**

Remember the word **DANCE** to recall the classic features and the peculiar response to suggestion:

*   **D** - **D**ramatic, staggering, and wide-based gait.
*   **A** - **A**bsence of actual cerebellar or organic neurological lesions.
*   **N** - **N**o injuries upon falling (patients have safe, subconsciously protected falls).
*   **C** - **C**onversion disorder (Functional Neurological Symptom Disorder) is the underlying diagnosis.
*   **E** - **E**xamination alters with suggestion (e.g., the patient cannot walk but can suddenly **dance**).

**Differential Diagnosis: Functional vs. Organic Ataxia**

| Feature | Astasia Abasia (Conversion/Dissociative Disorder) | True Neurological Ataxia (e.g., Cerebellar Lesion) |
| --- | --- | --- |
| **Gait Pattern** | Bizarre, wild, thrashing, highly dramatic, crosswalking | Broad-based, unsteady, consistent lack of coordination |
| **Falls & Injuries** | Rarely falls; if falls, avoids injury (subconsciously protected) | Frequent falls; high risk of bruises and serious injuries |
| **Response to Suggestion or Distraction** | Symptoms often alter or improve with suggestion (e.g., can dance) or distraction | Completely unaffected by suggestion or distraction |
| **Neurological Signs** | Normal reflexes, normal tone, and normal imaging; incompatible with known pathways | Abnormal reflexes, nystagmus, dysmetria, positive imaging |
| **Patient Attitude** | May display *La belle indifférence* (indifference to symptoms) | Usually highly distressed, frustrated, and anxious about the deficit |

**Management Highlights**
*   **Avoid Unnecessary Interventions**: Prevent iatrogenic harm by recognizing the functional nature of the gait early and avoiding unneeded invasive tests or surgeries.
*   **Therapeutic Communication**: Reassure the patient that critical tests are normal and that the symptoms are expected to improve. Avoid confrontational statements implying the patient is "faking it" or malingering, as the symptoms in conversion disorder are not intentionally produced.
*   **Physical Therapy**: Often the most direct intervention for astasia abasia. It involves slowly progressive exercises and activities to help restore normal functioning, balance, and confidence in motor abilities without directly challenging the patient's psyche.
*   **Psychotherapy**: Cognitive-behavioral and supportive psychotherapies are utilized to address underlying conflicts or stressors, improve self-esteem, and enhance emotional expression once the patient is ready.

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
