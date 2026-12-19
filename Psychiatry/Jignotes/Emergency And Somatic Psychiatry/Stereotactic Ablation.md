---
status: pending
tags: []
subject: Psychiatry
topic: Emergency And Somatic Psychiatry
up: 225
---

# Stereotactic Ablation

# Stereotactic Ablation in Psychiatry

Stereotactic ablation (historically falling under the umbrella of psychosurgery or neurosurgery for mental disorders) is a highly precise neurosurgical intervention. It involves severing the nerve fibers connecting one part of the brain to another or selectively destroying microscopic areas of brain tissue. The primary intent is to modify severe, intractable behaviors, thoughts, or mood disturbances for which there is no underlying organic pathology. 

In modern psychiatric practice, crude historical procedures like prefrontal lobotomies have been completely replaced by stereotactic methods to ensure pinpoint precision and to drastically minimize side effects. 

### Modalities of Lesioning
Modern stereotactic ablation relies on advanced imaging and neuro-navigation to create targeted lesions. The methods used to produce these microscopic lesions include:
*   **Electrocoagulation**
*   **Thermocoagulation**
*   **Cryosurgery** (Freezing)
*   **Ultrasonic methods**
*   **Radioactive implants** (e.g., Yttrium-90 seeds)
*   **Laser** ablation
*   **Gamma Knife Surgery** (Radiosurgery)

### Indications for Stereotactic Ablation
Neurosurgery for mental disorders is strictly reserved as a last-resort option. It is indicated only when a patient suffers from chronic, severe, and incapacitating illnesses that have failed to respond to all other available biological and psychological treatments. An intact, well-maintained premorbid personality is generally considered a good prognostic sign for postoperative recovery. The maximum clinical benefit is typically seen in the reduction of distress, tension, anxiety, and agitation.

*Mnemonic to remember the core indications:* **SAD COMA**
*   **S**chizophrenia (specifically with a severe depressive component)
*   **A**nxiety disorders (chronic and incapacitating)
*   **D**epression (chronic, severe, and treatment-refractory)
*   **C**ompulsions / **O**bsessions (Intractable OCD)
*   **M**orbid, pathological **A**ggression (uncontrolled violent behavior, often associated with neuropsychiatric illnesses like temporal lobe epilepsy)

### Major Stereotactic Procedures

Different psychiatric syndromes are mediated by specific dysfunctional brain circuits, requiring targeted interventions. The choice of the procedure depends heavily on the predominant symptomatology.

#### 1. Stereotactic Subcaudate Tractotomy
This procedure involves creating a large subcaudate lesion, effectively disrupting the fronto-limbic pathways.
*   *Indications:* Severe treatment-resistant depression, severe anxiety, severe obsessive-compulsive disorder (OCD), and schizoaffective disorder.

#### 2. Stereotactic Limbic Leucotomy
This is a dual-lesion procedure. It combines a small subcaudate lesion with a targeted lesion in the cingulate bundle to disrupt the emotional reverberating circuits.
*   *Indications:* Intractable obsessive-compulsive disorder (OCD) and severe schizophrenia.

#### 3. Amygdalotomy
The amygdala is a core center for fear, anger, and threat processing. Ablating portions of it drastically reduces impulsive and violent drives.
*   *Indications:* Severe, pathological, uncontrolled, and intractable aggression (especially when associated with neuropsychiatric/neurological disorders like temporal lobe epilepsy).

#### 4. Anterior Capsulotomy
This procedure targets the anterior limb of the internal capsule, a critical node in the orbito-fronto-striatal model of OCD.
*   *Technique:* Often performed non-invasively using Gamma Knife (Gamma ventral capsulotomy).
*   *Indications:* Intractable obsessive-compulsive disorder (OCD). The efficacy of this procedure is highly predicted by the dissociation of frontostriatal connectivity.

#### 5. Cingulumectomy (Anterior Cingulotomy)
Involves the severing of the cingulate bundle, breaking the circuit involved in the cognitive appraisal of emotional distress and pain.
*   *Indications:* Often utilized for chronic pain syndromes with heavy emotional overlays, severe depression, and intractable OCD. 

### Summary Table of Procedures

| Procedure Name | Target Lesion Site | Primary Psychiatric Indications |
|---|---|---|
| **Stereotactic Subcaudate Tractotomy** | Subcaudate tract | <ul><li>Severe Depression</li><li>Severe Anxiety</li><li>Severe OCD</li><li>Schizoaffective Disorder</li></ul> |
| **Stereotactic Limbic Leucotomy** | Small subcaudate area + Cingulate bundle | <ul><li>Intractable OCD</li><li>Schizophrenia</li></ul> |
| **Amygdalotomy** | Amygdala | <ul><li>Pathological, intractable Aggression</li><li>Epilepsy-associated violence</li></ul> |
| **Capsulotomy** (e.g., Gamma Ventral) | Anterior limb of the internal capsule | <ul><li>Intractable OCD</li></ul> |
| **Cingulumectomy** | Cingulate bundle | <ul><li>Treatment-resistant Depression</li><li>Intractable Anxiety</li></ul> |

### Ethical and Pre-Operative Considerations
Because stereotactic ablation produces an irreversible structural change in the brain, it is subjected to rigorous ethical and medical scrutiny. 
*   **Informed Consent:** Must be obtained comprehensively from the patient (or a legally authorized guardian/surrogate if the patient lacks capacity, alongside multi-professional agreement). 
*   **Exhaustion of Alternatives:** All pharmacological, psychotherapeutic, and reversible somatic treatments (such as Electroconvulsive Therapy [ECT], Transcranial Magnetic Stimulation [rTMS], or Deep Brain Stimulation [DBS]) must be documented as ineffective prior to considering ablation.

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
