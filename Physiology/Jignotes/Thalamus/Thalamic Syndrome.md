---
status: pending
tags: []
subject: Physiology
topic: Thalamus
up: 1198
---
# Thalamic Syndrome

*(Note: The comprehensive clinical presentation, pathophysiology, and management of Thalamic Syndrome outlined below are drawn from external medical expertise and should be independently verified, as the provided texts only list it as a viva examination topic.)*

### Overview of Thalamic Syndrome
Thalamic syndrome, classically known as Dejerine-Roussy syndrome, is a rare neurological disorder that primarily occurs after a thalamic stroke. The thalamus acts as the brain's major sensory relay station, specifically utilizing the [[ventral posterolateral nucleus]] (VPL) and the [[ventral posteromedial nucleus]] (VPM) to process bodily and facial sensations. When a vascular insult damages these nuclei, the patient initially experiences numbness, which eventually transitions into severe, intractable, and spontaneous central neuropathic pain.

> [!warning] Diagram Alert
> anatomical cross-section of the brain showing the thalamus and its blood supply, specifically highlighting an infarct in the posterolateral region supplied by the thalamogeniculate arteries

### Etiology and Pathophysiology

| Category | Details |
| :--- | :--- |
| **Primary Cause** | Ischemic stroke or hemorrhage affecting the posterior cerebral artery (PCA) or the thalamogeniculate arteries. |
| **Other Causes** | [[Multiple sclerosis]], brain tumors, or localized head trauma affecting the thalamic nuclei. |
| **Pathophysiology** | Ischemia damages the VPL nucleus and VPM nucleus ➔ loss of initial sensory input (contralateral numbness) ➔ maladaptive neuroplasticity and disruption of ascending sensory pathways (such as the spinothalamic tract and medial lemniscal pathway) ➔ hyperexcitability of third-order neurons ➔ perception of intense, spontaneous pain. |

### Clinical Features
The presentation of thalamic syndrome is biphasic, often evolving over weeks to months following the initial vascular insult.

1. **Initial Phase (Acute):**
   * **Contralateral hemianesthesia:** Complete or partial loss of sensation on the side of the body opposite to the thalamic lesion.
   * **Transient hemiparesis:** Mild, temporary weakness on the contralateral side, often due to adjacent internal capsule edema.
   * **Hemianopia:** Occasionally, visual field defects may occur depending on the extent of the posterior cerebral artery infarct.

2. **Delayed Phase (Chronic):**
   * **Thalamic Pain:** Severe, constant, burning, aching, or tearing pain on the previously numb side.
   * **[[Hyperalgesia]]:** Exaggerated pain response to a mildly painful stimulus (e.g., a pinprick feels excruciating).
   * **Allodynia:** Severe pain triggered by normally non-painful stimuli (e.g., light touch, wearing clothes, a cool breeze).
   * **Thalamic hand:** The fingers may be held in a flexed posture at the metacarpophalangeal joints and extended at the interphalangeal joints, sometimes accompanied by choreoathetosis or an intention tremor.

### Mnemonic for Thalamic Syndrome
Remember the acronym **THALAMUS**:
* **T**emperature changes easily trigger pain
* **H**emianesthesia initially 
* **A**llodynia and hyperalgesia
* **L**ocalized to the contralateral side
* **A**ching, burning neuropathic pain
* **M**otor weakness (usually mild and transient)
* **U**sually vascular in origin ([[Focal Cerebral Ischemia|ischemic stroke]])
* **S**ensory pathways disrupted

### Diagnosis
* **Clinical Evaluation:** Detailed neurological exam focusing on sensory deficits, pain characteristics, and reflex testing.
* **Neuroimaging:**
  * **[[Magnetic Resonance Imaging#Magnetic Resonance Imaging|Magnetic Resonance Imaging]] (MRI):** The gold standard for detecting small thalamic infarcts, microbleeds, or demyelinating plaques.
  * **[[Computed Tomographyscan|Computed Tomography]] (CT):** Useful in the acute setting to rule out hemorrhage, though less sensitive for small ischemic strokes.

### Management
Treatment is notoriously difficult because central pain syndromes are highly refractory to standard [[Teratology and prescribing in pregnancy#Analgesics|analgesics]] like NSAIDs.

#### Pharmacological Therapy
* **[[Anticonvulsants]]:** First-line agents like [[gabapentin]] and pregabalin are utilized to reduce nerve hyperexcitability by binding to [[Methods of Transport Across cell Membrane|calcium channels]].
* **Antidepressant Drugs (TCAs):** Drugs like amitriptyline or nortriptyline can help modulate central pain pathways by inhibiting the reuptake of [[serotonin]] and [[norepinephrine]].
* **Serotonin-Norepinephrine Reuptake Inhibitors (SNRIs):** [[Duloxetine]] is frequently used to manage chronic neuropathic pain.
* **Opioids:** Generally avoided due to poor efficacy in central neuropathic pain and a high risk of dependence.

#### Non-Pharmacological Therapy
* **Transcutaneous Electrical Nerve Stimulation (TENS):** Can provide symptomatic relief by modulating incoming sensory signals.
* **Deep Brain Stimulation (DBS):** Or motor cortex stimulation may be considered for severe, medically refractory cases.
* **Physical Therapy:** Crucial to maintain joint mobility, preserve muscle tone, and prevent contractures, especially if the thalamic hand develops.


---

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
