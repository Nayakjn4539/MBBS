---
status: pending
tags: []
subject: Psychiatry
topic: Emergency And Somatic Psychiatry
up: 218
---

# Repetitive Transcranial Magnetic Stimulation

# Repetitive Transcranial Magnetic Stimulation (rTMS)

**Repetitive Transcranial Magnetic Stimulation (rTMS)** is a noninvasive neurostimulation technique that applies alternating magnetic currents to produce an electrical current in the underlying cortical areas of the brain. It is primarily utilized in psychiatry as an alternative somatic therapy, especially when a patient refuses Electroconvulsive Therapy (ECT) or suffers from specific treatment-resistant conditions.

### Mechanism of Action 

*   **The Coil and Current**: A specialized **8-shaped coil** is placed over the patient's scalp. Current is passed through this coil, generating alternating electromagnetic waves that penetrate the skull and stimulate the underlying brain tissue without the need for invasive procedures. 
*   **Target Area**: For depression, the primary target is the **Dorsolateral Prefrontal Cortex (DLPFC)**. 
*   **Frequency-Dependent Effects**: The strength and frequency of the rTMS dictate its physiological effect on the brain:
    *   **High-Frequency (>5 Hz)**: Acts as a **stimulatory** current, increasing cortical excitability.
    *   **Low-Frequency (<1 Hz)**: Acts as an **inhibitory** current, decreasing cortical excitability.

**The "5 cm Rule" for Localization**
To accurately locate the DLPFC without advanced neuroimaging, clinicians commonly use the 5 cm rule. The examiner first places the electrode over the motor cortex and stimulates it until they observe the patient's hand twitching. From that precise motor spot, the electrode is moved **5 cm anteriorly** to sit directly over the DLPFC.

### Indications and Clinical Use

*   **Major Depressive Disorder (MDD)**: FDA-approved (since 2008) for adult patients with unipolar major depressive disorder who have failed at least one antidepressant treatment. 
*   **Obsessive-Compulsive Disorder (OCD)**: rTMS is an approved and effective treatment for OCD, targeting the overactive circuits involved in compulsivity.
*   **Schizophrenia**: Used specifically for **resistant auditory hallucinations** by targeting and inhibiting specific hyperactive cortical areas. 
*   **Post-Traumatic Stress Disorder (PTSD)**: Meta-analyses show that rTMS is superior to sham treatments in reducing the severity of PTSD and associated depressive symptoms.
*   **Depersonalization/Derealization Disorder**: Used experimentally to stimulate the temporoparietal junction (TPJ) and ventrolateral prefrontal cortex (VLPFC), areas implicated in the generation of dissociative symptoms.

*Note on Adolescents*: While heavily utilized in adults, randomized controlled trials of rTMS in adolescents with treatment-resistant depression have not demonstrated superiority over sham treatments.

### Mnemonic for rTMS Features
To easily remember the core concepts of rTMS for exams, think of the word **MAGNETIC**:

*   **M**otor cortex + 5 cm *(How to find the DLPFC target)*
*   **A**wake patient *(No anesthesia required)*
*   **G**ood for Depression and OCD
*   **N**o memory loss *(Unlike ECT)*
*   **E**ight-shaped coil
*   **T**emporary headaches and scalp pain *(Main side effects)*
*   **I**ncreased frequency (>5Hz) = Stimulatory; Decreased (<1Hz) = Inhibitory
*   **C**ortical atrophy limits effectiveness

### Advantages vs. Disadvantages (Compared to ECT)

| Feature | rTMS | ECT (Electroconvulsive Therapy) |
| --- | --- | --- |
| **Anesthesia & Consciousness** | <ul><li>No anesthesia required</li><li>Patient remains fully conscious</li></ul> | <ul><li>Requires general anesthesia</li><li>Requires muscle relaxants (e.g., Succinylcholine)</li></ul> |
| **Cognitive Side Effects** | <ul><li>Cognitively benign</li><li>No anterograde or retrograde memory loss</li></ul> | <ul><li>High risk of temporary confusion</li><li>Retrograde and anterograde amnesia commonly occur</li></ul> |
| **Efficacy** | <ul><li>Generally **less effective** than ECT</li></ul> | <ul><li>Gold standard for severe, life-threatening, or highly resistant depression</li></ul> |
| **Adverse Effects** | <ul><li>Temporary headaches</li><li>Scalp pain at the stimulation site</li></ul> | <ul><li>Headache, body ache</li><li>Cardiovascular stress during seizure</li></ul> |

### Limitations and Newer Modifications

**Cortical Atrophy Limitation**
A significant limitation of using traditional rTMS, especially in geriatric populations, is the presence of cortical atrophy. Because the magnetic field has a limited depth of penetration, shrinkage of the prefrontal cortex increases the distance between the scalp coil and the target tissue. Consequently, cortical atrophy is inversely related to treatment outcome and strongly predicts nonresponse.

**Advanced Modalities**
*   **Deep TMS (dTMS)**: Utilizes specialized coil designs (like the H-coil) to achieve deeper cortical penetration, bypassing the limitations imposed by cortical atrophy in older adults. It has shown higher remission rates than sham therapies in older adults without causing cognitive deficits.
*   **Intermittent Theta-Burst Stimulation (iTBS)**: A novel form of rTMS that clusters magnetic pulses into high-frequency bursts (50-Hz bursts repeated every 200 milliseconds). The major advantage of iTBS is efficiency; a standard treatment session is reduced from 30 minutes down to just **3 minutes**, while maintaining equivalent efficacy to traditional rTMS for adults with depression.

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
