---
status: pending
tags: []
subject: Physiology
topic: Electroencephalogram And Sleep
up: 1358
---

# Generalized Seizures

### Pathophysiology of Generalized Seizures

Generalized seizures are characterized by diffuse, excessive, and uncontrolled neuronal discharges that rapidly and simultaneously spread to both hemispheres of the cerebral cortex. This widespread activation occurs through dense bilateral interconnections between the [[thalamus]] and the cortex. Because both hemispheres are involved at the onset, these seizures are characteristically associated with an abrupt loss of consciousness. 

Depending on the presence of motor manifestations, generalized seizures are broadly subdivided into **convulsive** and **non-convulsive** categories.

---

### Generalized Tonic-Clonic Seizures (Grand Mal)

[[Tonic-clonic seizures]] are the most common convulsive type of generalized seizure. They involve extreme electrical discharges across all areas of the brain, including the cerebral cortex, deeper parts of the cerebrum, and the brain stem. 

#### Clinical Presentation
The progression of a typical tonic-clonic seizure occurs in distinct phases:
1. **Tonic Phase:** Sudden loss of consciousness followed by continuous, generalized muscle contraction (stiffening). The patient typically falls to the ground. This phase usually lasts for about 30 seconds. 
2. **Clonic Phase:** Follows the tonic phase and involves symmetric, alternating contraction and relaxation of the muscles (jerking movements). This phase generally lasts for 1 to 2 minutes.
3. **Autonomic & Associated Signs:** Patients often experience excessive salivation, tongue biting, and cyanosis (due to impaired respiratory muscle function). Autonomic discharge frequently leads to urinary and fecal incontinence.
4. **Postictal state:** Following the physical convulsions, there is a profound depression of the [[central nervous system]]. The patient enters a stupor or deep sleep lasting from several minutes to hours and often awakens severely fatigued and confused.

**Mnemonic for Generalized Tonic-Clonic Seizures:**
Remember the word **BITE**:
*   **B**ladder & Bowel incontinence
*   **I**mpaired consciousness (sudden loss)
*   **T**onic-clonic muscle movements
*   **E**xhaustion (Postictal sleep/fatigue)

#### [[Electroencephalogram]] (EEG) Findings
*   **Tonic Phase:** The EEG displays fast, high-voltage, and high-frequency electrical discharges over the entire cortex simultaneously.
*   **Clonic Phase:** The EEG shifts to exhibit slow waves, where each slow wave is typically preceded by a spike that temporally correlates with each clonic muscle jerk. 

---

### Absence Seizures (Petit Mal)

[[Absence seizures]] are a primary form of non-convulsive generalized seizures. They most commonly emerge during childhood or adolescence and may spontaneously resolve by the age of 30, though occasionally they may evolve into generalized tonic-clonic attacks.

#### Clinical Presentation
*   Characterized by a brief, momentary loss of consciousness usually lasting less than 15 seconds.
*   Patients exhibit a "blank stare" or "blank spell" and stop their current activity. 
*   Mild motor manifestations, such as rapid eyelid blinking, may occur, but there is no loss of postural tone (the patient does not fall).
*   **Crucial distinction:** There is *no aura* prior to the attack and *no postictal period* following it; the patient resumes previous activity immediately.

#### Pathophysiology
Animal studies suggest that absence seizures arise from the abnormal rhythmic oscillation between inhibitory thalamic reticular neurons (which secrete [[gamma-aminobutyric acid]]) and excitatory thalamocortical neurons. The generation of these spikes is critically dependent on low-threshold T-type Ca2+ channels localized in the thalamic neurons.

#### Electroencephalogram (EEG) Findings
*   Produces a highly characteristic, highly synchronized **3 Hz (3/s) spike-and-wave pattern** (doublets consisting of a spike followed by a dome-shaped slow wave).
*   This pattern is recorded uniformly over most or all of the cerebral cortex.

> [!warning] Diagram Alert
> Electroencephalogram tracings comparing the 3 Hz spike-and-wave pattern of an absence seizure alongside the high-frequency high-voltage rapid discharge of the tonic phase in a generalized tonic-clonic seizure

---

### Comparison of Major Generalized Seizures

| Feature | Generalized Tonic-Clonic (Grand Mal) | Absence (Petit Mal) |
| :--- | :--- | :--- |
| **Motor Activity** | Violent, total body stiffening and jerking | Minimal (e.g., subtle eyelid blinking) |
| **Duration** | 1 to 4 minutes | < 15 seconds |
| **Postictal State** | Present (prolonged confusion, stupor, sleep) | Absent (immediate return to baseline) |
| **Typical Onset** | Any age | Childhood to adolescence |
| **Aura** | Usually absent (unless secondary generalization occurs) | Absent |
| **EEG Hallmark** | High-frequency fast spikes (tonic) $\rightarrow$ spike & slow wave matching jerks (clonic) | 3 Hz synchronous spike-and-wave complexes |

---

### Pharmacological Management 

The goal of administering antiepileptic drugs (AEDs) is to block the initiation or spread of abnormal electrical discharges. They primarily function by either enhancing inhibitory neurotransmission or reducing excitatory neurotransmission. 

*   **Ethosuximide:** Specifically targets and inhibits the low-threshold T-type Ca2+ channels in the thalamus. It is the first-line treatment for isolated absence seizures.
*   **Valproate & [[Topiramate]]:** Broad-spectrum agents that exert multiple mechanisms of action, including the blockade of voltage-dependent sodium channels and the enhancement of gamma-aminobutyric acid (GABA) levels. Useful for both absence and tonic-clonic seizures.
*   **Phenobarbital & [[Benzodiazepines]]:** Increase GABAergic inhibitory activity. 
*   **[[Phenytoin]] & [[Carbamazepine]]:** Act primarily by blocking voltage-dependent sodium channels, useful for tonic-clonic seizures.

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
