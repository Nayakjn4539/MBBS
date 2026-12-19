---
status: pending
tags: []
subject: Psychiatry
topic: Emergency And Somatic Psychiatry
up: 222
---

# Transcranial Direct Current Stimulation

# Transcranial Direct Current Stimulation (tDCS)

## Overview and Mechanism of Action
Transcranial Direct Current Stimulation (tDCS) is a non-invasive, portable, battery-operated brain stimulation technique utilized in both psychiatric and neurologic settings. It delivers a very weak, continuous direct electrical current—typically ranging from 1 to 2 mA (up to 3 mA)—through electrodes placed directly on the patient's scalp. 

The mechanism by which tDCS alters brain function depends significantly on the polarity of the electrical stimulation being applied:
* **Anodal Stimulation:** This type of stimulation depolarizes the neuronal resting membrane potential, thereby **increasing cortical excitability**.
* **Cathodal Stimulation:** This type of stimulation hyperpolarizes the resting membrane potential, leading to **increased cortical inhibition**.

*Mnemonic to remember electrode effects:* **AC/DC**
* **A**nodal = **A**ctivates (Increases excitability)
* **C**athodal = **C**alms down (Increases inhibition)
* **DC** = **D**irect **C**urrent

By modulating neuronal resting membrane potentials, tDCS heavily influences synaptic neuroplasticity. Specifically, it exerts variable and lasting effects on **long-term potentiation (LTP)** and **long-term depression (LTD)**. These physiological changes allow tDCS to alter cortical activity well beyond the actual duration of the stimulation session itself, promoting enduring neuroplastic changes.

## Clinical Indications and Investigational Uses
While tDCS is often considered an experimental or adjunctive intervention compared to heavier-hitting somatic therapies like Electroconvulsive Therapy (ECT), it has been actively researched across a wide array of psychiatric and neurological conditions.

| Category | Specific Disorders | Clinical Pearls & Explanations |
| :--- | :--- | :--- |
| **Mood Disorders** | Major Depression | <br> • Used as a neuromodulatory intervention to target altered cortical excitability and connectivity in depression. <br> • Often coupled with antidepressants or cognitive remediation to enhance overall clinical outcomes. |
| **Psychotic Disorders** | Auditory Hallucinations | <br> • Explored as an intervention to quiet down hyperactive auditory cortices (often utilizing inhibitory cathodal stimulation). |
| **Neurocognitive & Geriatric** | Dementia <br> • Mild Cognitive Impairment (MCI) <br> • Delirium | <br> • In late life, studies focus heavily on using tDCS to enhance cognition and prevent cognitive decline in at-risk patients. <br> • Has also been trialed in acute confusional states like delirium to stabilize disorganized networks. |
| **Substance Use Disorders** | Stimulant Use Disorders | <br> • Investigated as a tool to reduce drug cravings and improve impulse inhibition. <br> • Aims to restore executive functioning pathways disrupted by chronic stimulant abuse. |
| **Neurological & Motor** | Catatonia <br> • Stroke Rehabilitation | <br> • May help restore top-down cortical modulation and reverse the motoric deficits seen in catatonic states. <br> • Applied in post-stroke patients to facilitate neuroplasticity and motor/speech recovery. |

## Advantages and Disadvantages

**Advantages:**
* **Excellent Tolerability:** tDCS is generally very well tolerated by patients, lacking the severe cognitive side effects (like profound retrograde amnesia) or general anesthetic requirements associated with ECT.
* **Portability:** Because the device is battery-operated and highly portable, it is accessible and less resource-intensive to administer.
* **Synergistic Potential:** Contemporary research strongly suggests that tDCS provides the best clinical outcomes when coupled concurrently with active treatments like cognitive remediation therapy, psychiatric medications, or psychotherapy.

**Disadvantages:**
* **Efficacy Limitations:** The primary drawback of tDCS is that it is fundamentally *less effective* than more robust neurostimulation methods (such as ECT or repetitive Transcranial Magnetic Stimulation) for treating severe, acute psychiatric illnesses.

## Summary for Clinical Practice
When considering somatic treatments for a patient, tDCS offers a safe, low-current modulatory option that shines best as an augmentative tool rather than a standalone cure. By driving neurons closer to or further from their firing thresholds, it essentially primes the brain to learn, adapt, and heal, making it a valuable adjunct for cognitive rehabilitation and treatment-resistant mood or substance use disorders.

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
