---
status: pending
tags: []
subject: Physiology
topic: Cerebellum
up: 1300
---
# Intention Tremor

### **Definition**
An intention tremor is a highly specific neurological sign characterized by an involuntary, rhythmic, oscillatory movement that manifests and increases in amplitude as a voluntary movement approaches its intended target. It is a hallmark feature of cerebellar disease and indicates a failure of the brain's fine-tuning and motor damping systems. 

### **Pathophysiology and Mechanism**
The cerebellum constantly compares the "motor plan" sent from the motor cortex with actual performance feedback from the periphery (via [[spinocerebellar tracts]]). It acts as a **damping system** to predict when a movement should stop and halts the action smoothly.

*   **Loss of Damping Function:** In the absence of an intact cerebellum, the subconscious motor control system cannot accurately predict or stop a movement at the precise intended point.
*   **Overshooting ([[Dysmetria]]):** Because the movement is not arrested properly, the limb overshoots the intended mark.
*   **Conscious Overcompensation:** As the limb overshoots, the conscious portion of the cerebral cortex recognizes the error and initiates a gross corrective action in the opposite direction.
*   **Oscillation:** This corrective action also overshoots the target. The alternating, back-and-forth overcompensations create the characteristic oscillation recognized as an intention tremor.

### **Clinical Manifestations and Assessment**
An intention tremor is absent at rest but becomes glaringly apparent during targeted, goal-directed actions. 

*   **Finger-to-Nose Test:** The clinician asks the patient to touch the clinician's finger and then their own nose. As the patient's finger nears the target (the nose), the tremor begins and progressively widens in a sweeping arc.
*   **Heel-to-Shin Test:** The patient is asked to run their heel down the contralateral shin. Oscillations and side-to-side jerky movements demonstrate the tremor in the lower extremities.

> [!warning] Diagram Alert
> schematic representation of a patient performing the finger to nose test showing the trajectory of the finger with progressively widening oscillatory waves as it nears the target

### **Associated Cerebellar Motor Deficits**
Intention tremor rarely occurs in isolation and is typically accompanied by other classic signs of cerebellar damage resulting from lesions to the [[deep cerebellar nuclei]] (such as the [[dentate nucleus]], [[interposed nucleus]], or [[fastigial nucleus]]) or their corresponding tracts.

| Cerebellar Sign | Description / Mechanism |
| :--- | :--- |
| **Ataxia** | Severe incoordination of movement characterized by errors in the rate, range, force, and direction of the action. Leads to a wide-based, unsteady, "drunken" gait. |
| **Dysmetria** | The inability to control the distance of a movement, resulting in overshooting (hypermetria) or undershooting the target mark. |
| **Past pointing** | A manifestation of dysmetria where a limb moves beyond the intended physical mark due to a failure to stop the movement promptly. |
| **[[Decomposition of movement]]** | The inability to perform actions involving multiple joints simultaneously. The patient dissects the action into slow, separate, discrete steps. |
| **Hypotonia** | Diminished [[muscle tone]] due to a lack of cerebellar facilitation of the motor cortex and brainstem motor nuclei. Often presents with a pendular knee jerk reflex. |

### **Charcot's Neurologic Triad**
In the context of cerebellar dysfunction or disseminated sclerosis (such as [[multiple sclerosis]]), intention tremor forms one-third of a classic diagnostic triad:
1.  **Intention tremor**
2.  **[[Nystagmus]]** (involuntary, rhythmical, oscillatory movement of the eyeballs)
3.  **Scanning speech** (slurred, slow speech broken into syllables, much like a baby's lalling speech, due to incoordination of the vocal muscles)

***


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
