---
status: pending
tags: []
subject: Physiology
topic: Electroencephalogram And Sleep
up: 1366
---

# Atonic Seizures

*(Please note: The specific details regarding atonic seizures rely on external medical knowledge and you may want to independently verify that information, as the provided texts focus primarily on tonic-clonic, absence, and focal seizures, as well as cataplexy.)*

### Overview of Atonic Seizures
Atonic seizures, frequently referred to as "drop attacks," are a subtype of [[generalized seizures]] characterized by an abrupt and spontaneous loss of [[muscle tone]]. Unlike [[tonic-clonic seizures]], which present with extreme neuronal discharges causing excessive muscle contraction and rigidity, atonic seizures result in sudden flaccidity and paralysis of the musculature.

### Pathophysiology
*   **Mechanism:** Arise from abnormal, highly synchronous neuronal activity diffusely involving both cerebral hemispheres simultaneously.
*   **Loss of Tone:** The sudden electrical discharge temporarily disrupts the regions of the brain and brain stem (such as the [[reticular activating system]] and motor cortex) responsible for maintaining normal postural tone.

### Clinical Presentation
*   **Sudden Collapse:** Patients suddenly lose strength; if standing, they may abruptly fall to the ground, creating a high risk for severe head trauma and facial injuries.
*   **Focal Loss of Tone:** If the seizure is less severe or very brief, it might only manifest as a sudden "head drop" or a sudden slackening of the jaw.
*   **Duration:** Typically very brief, lasting less than 15 seconds.
*   **Consciousness:** Briefly impaired during the event, though the extremely short duration often makes this difficult to assess clinically.
*   **Postictal State:** Characterized by a rapid recovery. Unlike grand mal seizures, there is usually no prolonged postictal depression or stupor.

> [!warning] Diagram Alert
> Flowchart comparing the motor manifestations, EEG findings, and loss of consciousness between Atonic Seizures, Absence Seizures, and Tonic-Clonic Seizures

### [[Electroencephalogram]] (EEG) Findings
While EEG patterns can vary based on the underlying syndrome, typical findings during an atonic seizure include:
*   **Spike-and-Wave Discharges:** Often generalized, slow spike-and-wave complexes (typically 1.5 to 2.5 Hz).
*   **Polyspike-and-Wave:** Multiple rapid spikes followed by a slow wave.
*   **Electrodecremental Response:** A sudden, diffuse attenuation (flattening) of EEG background activity, sometimes presenting as low-voltage fast activity.

### Differential Diagnosis: Atonic Seizures vs. Cataplexy
It is crucial to distinguish atonic seizures from cataplexy, a symptom of [[narcolepsy]] heavily discussed in the context of [[sleep disorders]].

| Feature | Atonic Seizures | Cataplexy |
| :--- | :--- | :--- |
| **Trigger** | Spontaneous, unprovoked | Strong emotional excitement (e.g., laughter, anger, surprise) |
| **Consciousness** | Briefly impaired | Fully maintained (patient is completely awake) |
| **Associated Condition** | Epilepsy syndromes (e.g., Lennox-Gastaut syndrome) | Narcolepsy |
| **EEG Findings** | Generalized spike-and-wave discharges | Normal awake EEG pattern or rapid entry into REM sleep |

### Management and Safety
*   **Pharmacotherapy:** Treated with broad-spectrum antiepileptic drugs (e.g., valproate, [[lamotrigine]], or clonazepam). As with other seizures, these [[anticonvulsants]] work by enhancing inhibitory neurotransmission (via [[Gamma-Aminobutyric Acid|GABA]]), altering calcium currents, or blocking voltage-dependent [[Ion channels and pores\|sodium channels]].
*   **Protective Gear:** Due to the severe risk of bodily injury from "drop attacks," patients frequently must wear a protective helmet.
*   **Surgical Options:** In medically intractable cases, surgical interventions such as corpus callosotomy (to prevent the spread of electrical discharges between hemispheres) or vagus nerve stimulation may be utilized.

**Mnemonic for Atonic Seizure Characteristics:**
**DROP**
*   **D** - **D**ownward fall (sudden loss of posture and muscle tone)
*   **R** - **R**apid recovery (minimal or absent postictal state)
*   **O** - **O**ut of nowhere (unprovoked, unlike cataplexy)
*   **P** - **P**rotective helmet required to prevent head trauma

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
