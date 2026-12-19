---
status: pending
tags: []
subject: Psychiatry
topic: Emergency And Somatic Psychiatry
up: 229
---

# Anterior Cingulotomy

**Anterior Cingulotomy** is a specific type of stereotactic psychosurgery (a neurosurgical intervention aimed at treating psychiatric disorders) that involves the targeted ablation or disconnection of the anterior cingulate gyrus. Due to the invasive nature of psychosurgery, this procedure is extraordinarily rare in modern psychiatric practice and is strictly reserved as a last-resort intervention for the most severe, incapacitating, and treatment-refractory psychiatric conditions. 

### Anatomical & Pathophysiological Basis
To understand why destroying a part of the brain can alleviate psychiatric symptoms, one must understand the underlying neurocircuitry:
*   **The Papez Circuit and the Limbic System:** The cingulum (cingulate gyrus and cingulate bundle) is a core component of the limbic system, which also includes the hippocampus, fornix, amygdala, and hypothalamus. The limbic system is the primary center for processing both normal and abnormal emotional reactions.
*   **Cortico-Striatal-Thalamic-Cortical (CSTC) Tracts:** Obsessive-Compulsive Disorder (OCD) and severe anxiety are largely driven by hyperactive, reverberating feedback loops within the CSTC circuitry. The anterior cingulate cortex is a major relay node within this loop.
*   **Emotional Valence and Pain:** The anterior cingulate gyrus links memory to emotional valence, receiving rich dopaminergic innervation that helps direct approach and avoidance behaviors. It also plays a vital role in processing the affective-motivational (unpleasantness) aspects of physical and emotional pain. 
*   **Mechanism of Action:** By creating a precise lesion in the anterior cingulate, the surgeon effectively severs the hyperactive connective fibers between the prefrontal cortex and the limbic system. This disruption "breaks the loop" of constant intrusive thoughts, tension, and affective distress.

### Clinical Indications
Anterior cingulotomy is never a first-line treatment. It is considered only after exhaustive, adequate trials of multiple psychopharmacological agents, cognitive-behavioral therapies (CBT), and often Electroconvulsive Therapy (ECT) have failed. 

1.  **Treatment-Refractory Obsessive-Compulsive Disorder (OCD):** This is the most common indication. Targeted lesions in the CSTC tracts have proven efficacious for a proportion of highly treatment-refractory OCD patients.
2.  **Severe Major Depressive Disorder:** Indicated for chronic, severe, and incapacitating depression that has not responded to all other available biologic and psychosocial treatments.
3.  **Chronic Refractory Anxiety Disorders:** Used for severe, incapacitating anxiety that produces profound disability.

*Note: The maximum clinical benefit of psychosurgery is generally observed in the dramatic reduction of subjective distress, tension, anxiety, and agitation, rather than the complete elimination of primary psychotic or depressive ideations.*

### Procedure & Technique
Historically, psychosurgery (like the prefrontal lobotomy) was crude and associated with devastating personality changes. Modern anterior cingulotomy is vastly different:
*   **Stereotactic Precision:** The procedure uses advanced stereotactic neuroimaging to map the brain in 3D, ensuring that the lesion made is microscopic, highly precise, and associated with very few side effects.
*   **Lesioning Methods:** The target tissue is destroyed using tightly controlled modalities. These can include electrocoagulation, thermocoagulation, freezing, ultrasound, laser interstitial thermotherapy, or targeted radiosurgery (such as the Gamma Knife).
*   **Informed Consent:** Given the irreversibility of the procedure, a rigorous informed consent process is legally and ethically mandated, often requiring approval from specialized independent boards or committees.

### Prognosis and Side Effects
*   **Prognostic Factors:** An intact and well-maintained premorbid personality is a strong indicator of a good postoperative prognosis. 
*   **Adverse Effects:** Thanks to modern stereotactic precision, severe adverse effects are remarkably rare. However, because the procedure involves brain surgery, general neurosurgical risks apply (e.g., transient confusion, seizures, infection, or minor cognitive blunting). 

---

### Mnemonic for Anterior Cingulotomy

To remember the core concepts of Anterior Cingulotomy, remember the acronym **C-I-N-G**:

*   **C** - **C**hronic, **C**ompulsive, and in**C**apacitating conditions (OCD, severe depression, severe anxiety).
*   **I** - **I**ntractable (strictly reserved for treatment-refractory illnesses).
*   **N** - **N**etwork disconnection (disrupts the CSTC loops and the Papez circuit).
*   **G** - **G**yrus targeted is the anterior cingulate, using highly precise stereotactic methods.

---

### Comparison of Modern Psychosurgical Lesion Procedures

Modern psychosurgery utilizes several different targets depending on the specific psychiatric presentation. The table below summarizes the key stereotactic procedures utilized in severe somatic and emergency psychiatry.

| Procedure Name | Target Brain Region | Primary Indications & Clinical Notes |
| :--- | :--- | :--- |
| **Anterior Cingulotomy** | Anterior Cingulate Gyrus | <ul><li>Severe, refractory OCD</li><li>Incapacitating major depression</li><li>Disrupts the affective/motivational processing of distress</li></ul> |
| **Anterior Capsulotomy** | Anterior limb of the Internal Capsule | <ul><li>Refractory OCD</li><li>Interrupts cortico-striatal-thalamic-cortical (CSTC) tracts</li></ul> |
| **Stereotactic Subcaudate Tractotomy** | Subcaudate tract (beneath the caudate nucleus) | <ul><li>Severe depression</li><li>Severe anxiety and OCD</li><li>Schizoaffective disorder</li></ul> |
| **Stereotactic Limbic Leucotomy** | Cingulate bundle + Subcaudate region | <ul><li>Essentially a combination of cingulotomy and subcaudate tractotomy</li><li>Used for intractable OCD and severe schizophrenia</li></ul> |
| **Amygdalotomy** | Amygdala | <ul><li>Used exclusively for severe, pathological, and intractable aggressive/violent behavior</li><li>Often associated with severe underlying neuropsychiatric disorders (e.g., temporal lobe epilepsy)</li></ul> |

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
