---
status: pending
tags: []
subject: Physiology
topic: Cerebellum
up: 1299
---
# Dysmetria

### **Dysmetria in the Context of Cerebellar Disease**

**Dysmetria** is a prominent clinical sign of a cerebellar lesion defined as the inability to accurately judge the distance, speed, and force required to perform a smooth, targeted voluntary movement. It typically manifests as an inability to stop a movement at the desired endpoint. 

*   **Hypermetria**: Overshooting the intended target (most common).
*   **Hypometria**: Undershooting the intended target.

#### **Pathophysiology and Mechanisms**
Normally, the cerebellum receives a copy of the "motor plan" from the motor cortex and proprioceptive feedback from the body. It compares the plan with the actual performance to coordinate and smooth out ongoing movements. 

*   **Loss of Predictive Motor Control**: In the absence of a fully functioning cerebellum, the subconscious motor control system cannot accurately predict how far movements will go. 
*   **Loss of Damping Function**: All motor control systems that regulate pendular elements (like limbs) have inertia and require built-in "damping" circuits to stop smoothly. The cerebellum normally provides this damping function. Without it, the limb swings past the target.
*   **Conscious Overcompensation**: When the limb overshoots, the conscious portion of the brain (the cerebral cortex) recognizes the error and attempts to overcompensate in the opposite direction. This initiates a gross corrective action that overshoots the other side, causing the limb to oscillate back and forth. 
*   **Anatomical Correlates**: Dysmetria typically results from lesions involving the [[deep cerebellar nuclei]] (such as the [[dentate nucleus]], [[interposed nucleus]], or [[fastigial nucleus]]) or damage to the [[spinocerebellar tracts]] which carry essential feedback information from moving body parts.

> [!warning] Diagram Alert
> A flowchart showing the loss of the damping function in the cerebellar feedback loop resulting in overshoot and conscious cortical overcompensation

#### **Clinical Manifestations and Examination**
Dysmetria is a major contributor to generalized [[cerebellar ataxia]] (uncoordinated movements). It is most apparent during voluntary, goal-directed tasks.

*   **Finger-to-Nose Test**: The patient is asked to alternately touch their own nose and the examiner's extended finger. A patient with dysmetria will miss the target, usually overshooting the examiner's finger.
*   **Heel-to-Shin Test**: The patient is asked to run their heel smoothly down the opposite shin. In cerebellar disease, the heel will wobble from side to side and overshoot the knee or ankle.
*   **[[Intention Tremor]]**: Directly secondary to dysmetria. As the patient's finger approaches the target, the oscillating, overcompensating corrective movements manifest as a noticeable tremor that worsens as the target gets closer. 
*   **Past Pointing**: A related phenomenon where the patient, lacking cerebellar predictive mechanisms, consistently points past the target.

#### **Associated Cerebellar Signs**
Dysmetria rarely occurs in isolation. It is typically accompanied by a constellation of other cerebellar signs resulting from the loss of motor coordination.

| Cerebellar Sign | Description / Mechanism |
| :--- | :--- |
| **Ataxia** | The overarching term for uncoordinated, clumsy movements, including a wide-based, staggering, "drunken" gait (**gait ataxia**). |
| **[[Dysdiadochokinesia]]** | Inability to perform rapid, alternating movements (e.g., rapid supination and pronation of the hands) due to improper timing of antagonistic muscle groups. |
| **[[Decomposition of movement]]** | Dissecting a complex movement involving multiple joints into a series of robotic, discrete steps. |
| **Hypotonia** | Diminished muscle tone due to loss of excitatory output from the deep cerebellar nuclei to the brainstem and motor cortex. Results in a **pendular knee jerk**. |
| **[[Nystagmus]]** | Involuntary, rhythmical, oscillatory movement of the eyeballs; often due to lesions in the [[vestibulocerebellum]]. |
| **Scanning speech** | Slurred, slow, and disjointed speech due to incoordination of the bulbar muscles. |

---
**💡 Mnemonic for Cerebellar Lesions:**
To remember the classic signs of cerebellar damage, use the mnemonic **DANISH**:
*   **D** = **Dysdiadochokinesia** / **Dysmetria**
*   **A** = **Ataxia**
*   **N** = **Nystagmus**
*   **I** = **Intention tremor**
*   **S** = **Scanning speech**
*   **H** = **Hypotonia**

*Note: Look out for **Charcot's Triad** of cerebellar disease in exams: **Nystagmus**, **Intention Tremor**, and **Scanning Speech**.*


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
