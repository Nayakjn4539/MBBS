---
status: pending
tags: []
subject: Psychiatry
topic: Introduction To Psychiatry
up: 17
---

# Types of Hallucinations

# Types of Hallucinations: Special Perceptual Disturbances

A hallucination is a false perception experienced in the absence of an external stimulus, which has the full force and impact of a normal perception and is not under voluntary control. While auditory and visual hallucinations are common in clinical practice, there are several special types of hallucinations that students must easily recognize for exams and clinical evaluations.

## 1. Hypnagogic Hallucinations
**Definition:** Perceptual experiences (often visual or auditory) that occur while a person is falling asleep or at the transition from wakefulness to sleep. 

**Clinical Significance:**
*   **Normal Variant:** These are frequently experienced by healthy individuals and are widely considered a normal part of the human experience. They do not automatically indicate a psychotic disorder like Schizophrenia. 
*   **Pathological Context:** When they occur vividly and frequently, they are a hallmark symptom of **Narcolepsy**, forming part of its classic symptom tetrad (excessive daytime sleepiness, cataplexy, sleep paralysis, and hypnagogic hallucinations).
*   **Explanation:** The patient might hear their name being called or see a frightening shadow figure just as they are drifting off to sleep. Because the brain is entering the sleep cycle, elements of dream imagery bleed into conscious awareness.

*Mnemonic:* Hypna**GO**gic hallucinations occur when you are **GO**ing to sleep. 

## 2. Hypnopompic Hallucinations
**Definition:** Perceptual experiences that occur while a person is waking up from sleep.

**Clinical Significance:**
*   **Normal Variant:** Similar to hypnagogic hallucinations, these happen in a clear sensorium boundary and can occur without any underlying mental disorder.
*   **Pathological Context:** Also strongly associated with **Narcolepsy**. These hallucinations can be highly distressing because the patient is waking up, sometimes experiencing sleep paralysis simultaneously, and sees or hears terrifying things in their room before full alertness is achieved.

*Mnemonic:* Hypno**POMP**ic hallucinations occur when you **POP** out of bed in the morning.

## 3. Extracampine Hallucinations
**Definition:** A hallucination wherein the perception is experienced *outside* the normal physiological limits of the sensory field.

**Clinical Significance:**
*   **Explanation:** The human sensory apparatus has strict physical limits (e.g., you can only see what is in front of your eyes; you can only hear with your ears). In an extracampine hallucination, the patient perceives a stimulus completely outside of these boundaries.
*   **Examples:** 
    *   *Visual:* A patient claims they can clearly see someone standing right behind them, without turning their head to look.
    *   *Auditory/Somatic:* Eugen Bleuler historically described patients who experienced sounds as entering through their knees or other body parts rather than their ears. 

*Mnemonic:* **Extra** (Outside) + **Campine** (Camp/Field). The hallucination happens *outside the field* of normal human sensation.

## 4. Reflex Hallucinations
**Definition:** A hallucination where a real, objective stimulus in one sensory modality triggers a false perception (hallucination) in a completely *different* sensory modality.

**Clinical Significance:**
*   **Explanation:** This is essentially a pathological form of synesthesia. The sensory input is crossed or miswired in the perceptual processing centers of the brain.
*   **Example:** A patient hears a distinct hallucinatory voice speaking to them *only* when they turn on a light switch (a visual stimulus triggering an auditory hallucination). 

*Mnemonic:* Think of a neurological **Reflex arc**; you tap a knee (one stimulus) and the leg kicks (a totally different output). In a reflex hallucination, a visual stimulus makes the brain "kick out" an auditory hallucination.

### *Note for Exams: Differentiating Reflex vs. Functional Hallucinations*
Students frequently confuse Reflex Hallucinations with Functional Hallucinations. 
*   **Reflex Hallucination:** Stimulus and hallucination are in **different** modalities (Light turns on -> Patient hears a voice).
*   **Functional Hallucination:** Stimulus and hallucination are in the **same** modality (Dog barks -> Patient hears a voice alongside the bark. The hallucination functions only in the presence of the real sound).

---

# Summary Comparison Table

| Term | Definition | Modality / Timing | Clinical Context |
| --- | --- | --- | --- |
| **Hypnagogic** | Hallucinations occurring while falling asleep. | Transition to sleep | <br><ul><li>Often normal</li><li>Narcolepsy</li></ul><br> |
| **Hypnopompic** | Hallucinations occurring while waking up. | Transition to wakefulness | <br><ul><li>Often normal</li><li>Narcolepsy</li></ul><br> |
| **Extracampine** | Hallucinations experienced beyond the normal sensory field. | Any sensory modality (e.g., seeing behind the head) | <br><ul><li>Schizophrenia</li><li>Psychosis</li></ul><br> |
| **Reflex** | A real stimulus in one sensory field triggers a hallucination in another. | Cross-modality (e.g., visual stimulus -> auditory hallucination) | <br><ul><li>Psychotic disorders</li><li>Pathological synesthesia</li></ul><br> |
| **Functional** | A real stimulus triggers a hallucination in the *same* sensory field. | Same modality (e.g., auditory stimulus -> auditory hallucination) | <br><ul><li>Schizophrenia</li><li>Psychosis</li></ul><br> |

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
