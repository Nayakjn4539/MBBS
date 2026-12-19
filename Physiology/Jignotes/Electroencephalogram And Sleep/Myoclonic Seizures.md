---
status: pending
tags: []
subject: Physiology
topic: Electroencephalogram And Sleep
up: 1365
---

# Myoclonic Seizures

*Note: The provided sources do not contain specific information regarding the distinct classification of myoclonic seizures. The following medical notes provide comprehensive details on the related seizure classifications (including the clonic phase of major convulsions), general [[epilepsy]], and their [[Electroencephalogram]] (EEG) features based on the available source material.*

### Overview of Seizures and Epilepsy
*   **[[Seizures]]**: Temporary disruptions of brain function caused by uncontrolled, excessive, and highly synchronous neuronal activity. Depending on the distribution of the neuronal discharges, manifestations range from barely noticeable experiential phenomena to dramatic convulsions.
*   **Epilepsy**: A chronic clinical condition characterized by recurrent, unprovoked seizures. It is not a single disease but rather a syndrome reflecting multiple underlying pathophysiological mechanisms (e.g., trauma, stroke, tumors, infection, genetic predisposition) that cause an imbalance between inhibitory and excitatory neural transmission.

### Classification of Seizures
Seizures are broadly classified into two major categories based on their origin and spread:

#### 1. Focal Seizures (Partial Seizures)
These seizures originate in a small, localized region of the cerebral cortex or deeper structures. They are often caused by scar tissue, tumors, or congenital circuitry derangements. 
*   **Simple Partial Seizures**: Consciousness is *not* impaired. They may begin with an aura and present with localized motor signs (e.g., rhythmic jerking) that can progressively spread across the opposite side of the body, a phenomenon known as a **Jacksonian march**.
*   **Complex Partial Seizures**: Consciousness *is* impaired. These may begin with an aura and are characterized by strange, repetitive movements known as automatisms (e.g., lip smacking, chewing).

#### 2. [[Generalized Seizures]]
These are characterized by diffuse, excessive neuronal discharges that spread rapidly and simultaneously to both cerebral hemispheres via interconnections between the [[thalamus]] and the cerebral cortex.

### [[Tonic-Clonic Seizures]] (Grand Mal)
This is the most common convulsive generalized seizure and prominently features a highly active **clonic phase**.
*   **Tonic Phase**: Characterized by an abrupt loss of consciousness and a sudden, sustained contraction of limb muscles. 
*   **Clonic Phase**: Follows the tonic phase and manifests as symmetric, rhythmic jerking of the limbs due to alternating muscle contraction and relaxation. 
*   **Postictal Period**: Following the seizure, the patient experiences profound central nervous system depression, remaining in a stupor or deep sleep for minutes to hours, accompanied by severe fatigue.
*   **Termination**: The massive simultaneous activation of reverberating neuronal pathways is eventually subdued by the **fatigue of synaptic transmission** and active inhibition by inhibitory neurons.

### [[Absence Seizures]] (Petit Mal)
A nonconvulsive form of generalized seizures that primarily affects children and adolescents.
*   **Clinical Presentation**: A momentary loss of consciousness (a "blank spell" lasting around 10 seconds) with mild or no motor activity. It is not accompanied by an aura or a postictal period.

### The Role of the Electroencephalogram (EEG) in Seizure Diagnosis
An Electroencephalogram is the primary diagnostic tool for assessing abnormalities in the electrical activities of the brain. It records the summation of dendritic postsynaptic potentials from the cerebral cortex.

*   **During Tonic-Clonic Seizures**: 
    *   *Tonic phase*: The EEG shows fast, high-voltage, high-frequency discharges widely distributed over the entire cortex.
    *   *Clonic phase*: The EEG records slow waves, each preceded by a spike, occurring synchronously with each clonic muscle jerk.
*   **During Absence Seizures**: The EEG displays a highly characteristic **spike-and-dome pattern** (or spike-and-wave pattern) at a frequency of 3 doublets per second (3 Hz). 
*   **Between Attacks (Interictal)**: The EEG may appear normal or display occasional high-voltage waves or spikes that help clinicians localize the specific **epileptogenic focus** responsible for initiating focal attacks.

> [!warning] Diagram Alert
> EEG patterns of various seizure types including the 3 Hz spike-and-dome pattern of absence seizures and the high-frequency discharges of tonic-clonic seizures

### Pharmacological Management (Anticonvulsants)
Treatments are designed to block the initiation or spread of seizures by attenuating excitation or facilitating neural inhibition.

| Mechanism of Action | Examples of Therapeutics |
| :--- | :--- |
| Blockade of voltage-dependent **[[Ion channels and pores\|sodium channels]]** | Phenytoin, Carbamazepine, Topiramate |
| Alteration of **calcium currents** (e.g., T-type Ca2+ channels) | Ethosuximide |
| Enhancement of **[[gamma-aminobutyric acid]]** (GABA) transmission | Phenobarbital, Benzodiazepines (e.g., Diazepam), Valproate |
| Inhibition of excitatory **glutamate receptors** | Perampanel |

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
