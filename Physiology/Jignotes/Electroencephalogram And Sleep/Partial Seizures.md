---
status: pending
tags: []
subject: Physiology
topic: Electroencephalogram And Sleep
up: 1359
---

# Partial Seizures

### Partial Seizures (Focal Seizures)

Partial seizures (also referred to as focal seizures) are intermittent disorders of cerebral function characterized by abnormal, highly synchronous neuronal activity that begins in a small, localized region of the cerebral cortex or deeper brain structures. Unlike [[generalized seizures]], which involve diffuse regions of both hemispheres simultaneously, partial seizures reflect the functional disruptions of the specific affected brain area. 

#### Etiology and Pathogenesis
Focal seizures most often result from a localized organic lesion or functional abnormality that disrupts the normal balance between inhibitory and excitatory neurotransmission in the brain. 
Common causes include:
*   **Head trauma**
*   **Brain infection** (e.g., meningitis, [[Rabies|encephalitis]])
*   **[[Seizures|Ischemic stroke]]** or cerebral hemorrhage
*   **Brain tumors** (compressing adjacent neuronal tissue)
*   **Scar tissue** (which pulls on adjacent neuronal tissue)
*   **Congenitally deranged local circuitry**

*Mnemonic to remember common causes of focal seizures:* **HITS**
*   **H**ead trauma
*   **I**nfection
*   **T**umor
*   **S**troke / **S**car tissue

#### Classification of Partial Seizures

Partial seizures are primarily subdivided based on whether the patient's consciousness is preserved or impaired during the event. 

| Feature | Simple Partial Seizures | Complex Partial Seizures |
| :--- | :--- | :--- |
| **Consciousness** | Maintained (No loss of consciousness) | Impaired or altered consciousness |
| **Common Origin** | Motor cortex, somatosensory cortex | Temporal lobe, limbic structures |
| **Clinical Presentation** | Motor signs (rhythmic jerking, tonic stiffening), sensory illusions, or localized sensory changes. | Automatisms (strange repetitive movements like chewing, lip smacking), abnormal rage, sudden anxiety. |
| **Memory of Event** | Fully aware and remembers the attack. | Short period of amnesia; no memory of the attack after recovery, except for the aura. |

#### Key Clinical Concepts & Phenomena

*   **Aura**: An abnormal sensation (e.g., sudden fear, strange smell, visual scintillation) that immediately precedes the onset of a partial seizure. It serves as a warning sign and is often the only part of a complex partial seizure that the patient remembers.
*   **Jacksonian march**: A highly stereotypical progression of localized muscle contractions. It occurs when a focal seizure originates in the [[primary motor cortex]] and the wave of excitation spreads locally across the cortex, following the somatotopic sequence (e.g., beginning in the mouth region and progressively "marching" downward to the arms and legs).
*   **Psychomotor epilepsy**: Another term for complex partial seizures that originate in the limbic structures of the temporal lobe. These present with illusions, semi-purposeful motor activity (automatisms), and altered consciousness.
*   **Postictal period**: The recovery time immediately following the seizure until normal neurologic function is fully restored.
*   **Secondary Generalization**: A focal seizure can spread remotely to the contralateral cortex and subcortical areas via projections to the [[thalamus]]. This widespread propagation turns a partial seizure into a generalized tonic-clonic seizure.

> [!warning] Diagram Alert
> Flowchart illustrating the spread of a focal seizure remaining localized versus undergoing secondary generalization through thalamic projections to both cerebral hemispheres

#### Electroencephalogram (EEG) Findings
The [[Electroencephalogram]] (EEG) is a critical diagnostic tool for identifying the cortical site generating the abnormal discharge and confirming the type of epilepsy.
*   **Ictal (During the seizure)**: Scalp recordings reveal highly synchronous, high-voltage EEG spikes or focal discharges originating over the specific area of the cortex involved (e.g., the temporal lobe in complex partial seizures or the motor cortex in simple partial seizures).
*   **Interictal (Between attacks)**: The EEG may be completely normal, or it may reveal occasional localized interictal spikes.

#### Treatment and Management

The goal of treatment is to block the initiation or spread of seizures by attenuating excitation or facilitating inhibition.

**1. Pharmacological Therapy (Anticonvulsants):**
*   **Voltage-dependent sodium channel blockers**: Prevent the spread of abnormal action potentials (e.g., [[carbamazepine]], [[phenytoin]]).
*   **[[Gamma-Aminobutyric Acid|GABA]] enhancers**: Increase the activity of gamma-aminobutyric acid, the brain's primary inhibitory neurotransmitter (e.g., phenobarbital, [[benzodiazepines]]).
*   **[[Calcium channel blockers]]**: Alter calcium currents (e.g., ethosuximide).
*   **Broad-spectrum agents**: Utilize multiple mechanisms, such as blocking sodium channels and increasing GABA levels (e.g., valproate, [[topiramate]]).

**2. Non-Pharmacological & Surgical Interventions:**
*   **Surgical excision**: If the epilepsy is medically intractable (does not respond to drugs) and an EEG successfully localizes the exact origin of the abnormal spiking waves (the epileptogenic focus), surgical removal of that focal tissue can frequently prevent future attacks.
*   **Vagal nerve stimulation**: Often effective in patients with treatment-resistant partial seizures.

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
