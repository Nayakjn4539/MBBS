---
status: pending
tags: []
subject: Physiology
topic: Electroencephalogram And Sleep
up: 1361
---

# Grandmal Seizures

### Grand Mal Seizures (Generalized Tonic-Clonic Seizures)

Grand mal seizures, currently referred to as generalized tonic-clonic seizures, are characterized by an abrupt loss of consciousness and extreme, uncontrolled neuronal discharges across all areas of the brain. This widespread electrical activity involves the cerebral cortex, deeper parts of the cerebrum, and the brain stem. 

#### Clinical Phases and Manifestations
The classic presentation of a generalized tonic-clonic seizure typically lasts from a few seconds to 3 to 4 minutes and is divided into distinct phases:

1. **Tonic Phase** 
   * **Muscle Activity:** Begins with immediate loss of consciousness followed by generalized, sustained contraction of skeletal muscles (rigidity) across the entire body.
   * **Respiratory and Oral Signs:** The intense muscle spasm can cause the patient to bite or "swallow" their tongue. Breathing may be impaired or completely halted, frequently leading to [[Cyanosis in newborn|cyanosis]].
   * **Autonomic Discharge:** Extreme signals transmitted to the viscera frequently cause involuntary urination and defecation.

2. **Clonic Phase**
   * **Muscle Activity:** The sustained contractions transition into alternating tonic contractions and spasmodic muscle relaxations. This produces rhythmic, jerky movements of the limbs.

3. **Postictal Phase** (Postseizure Depression)
   * **Neurological State:** Following the seizure, there is a profound depression of the entire [[central nervous system]].
   * **Symptoms:** The patient typically remains in a stupor for 1 to several minutes, followed by severe fatigue and deep sleep that can last for hours.

> [!warning] Diagram Alert
> Flowchart detailing the progression of a generalized tonic-clonic seizure from the tonic phase through the clonic phase to the postictal state

#### [[Electroencephalogram]] (EEG) Findings
The electroencephalogram is highly specific during the different phases of a grand mal seizure, reflecting the intense and widespread cortical involvement.

| Seizure Phase | EEG Characteristics |
| :--- | :--- |
| **Tonic phase** | Fast activities are recorded. High-voltage, high-frequency discharges appear over the entire cerebral cortex simultaneously, demonstrating massive synchronized activation. |
| **Clonic phase** | Slow activities emerge. Slow waves are observed, each characteristically preceded by a spike that corresponds perfectly in time with each clonic jerk of the muscles. |
| **Postictal phase** | Marked generalized slowing and decreased voltage, representing the severe exhaustion of neuronal circuits. |

> [!warning] Diagram Alert
> EEG tracing showing the transition from high-voltage fast activity in the tonic phase to spike-and-slow-wave complexes in the clonic phase

#### Pathophysiology and Termination of the Seizure
* **Mechanism of Spread:** The extreme neuronal discharges at the outset spread rapidly and simultaneously to both cerebral hemispheres through dense interconnections between the [[thalamus]] and the cortex. Discharges are also transmitted all the way down the spinal cord, causing the generalized motor symptoms.
* **Mechanism of Termination:** The spontaneous cessation of these massive seizures is primarily driven by the **fatigue of synaptic transmission**. When areas of the [[Examination of the Newborn#Nervous System|nervous system]] become highly overexcited, the rapid firing rate becomes progressively less due to the exhaustion of neurotransmitters in the synapses. This physiological fatigue acts as a crucial protective mechanism to subdue the excess excitability and terminate the epileptic seizure.

#### Mnemonic for Grand Mal Seizures
To remember the sequence and features, use the mnemonic **GRAND MAL**:
* **G**eneralized neuronal discharges (both hemispheres)
* **R**igidity (Tonic phase)
* **A**pnea and cyanosis
* **N**eurological loss of consciousness
* **D**efecation and urination (autonomic signs)
* **M**uscle jerks (Clonic phase)
* **A**ltered EEG (fast waves $\rightarrow$ spikes/slow waves)
* **L**ethargy and sleep (Postictal phase)

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
