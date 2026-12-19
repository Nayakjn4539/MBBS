---
status: pending
tags: []
subject: Physiology
topic: Spinal And Supraspinal Reflexes
up: 1243
---

# Clonus

### **Definition of Clonus**
Clonus is a neurological sign characterized by regular, repetitive, rhythmic contractions of a muscle that is subjected to a sudden and maintained stretch. It is an exaggerated form of the [[stretch reflex]] and serves as a classic clinical indicator of an upper motor neuron lesion. 

### **Mechanism and Pathophysiology**
The physiological basis of clonus relies on the hyper-excitability of the spinal reflex arc, which is primarily driven by the loss of descending inhibition from the brain and brainstem.

*   **Increased Gamma Motor Neuron Activity:** Lesions in the upper motor neurons remove inhibitory signals to the spinal cord, leading to increased baseline firing of γ-motor neurons.
*   **Hyperactive Muscle Spindles:** The heightened γ-motor neuron activity makes the muscle spindles (the sensory stretch receptors within the muscle) excessively tight and overly sensitive to stretch.
*   **The Cyclical Reflex Mechanism:**
    1. A sudden, maintained stretch is applied to the muscle by an examiner.
    2. The sudden stretch strongly stimulates the hyperactive muscle spindles.
    3. A synchronous burst of afferent impulses is sent to the spinal cord, simultaneously activating the α-motor neurons that supply the stretched muscle.
    4. The muscle powerfully contracts. This contraction momentarily relieves the stretch on the muscle spindles, causing them to stop firing.
    5. As the spindle discharge stops, the muscle begins to relax. Because the examiner is still applying the external stretching force, the relaxing muscle is immediately stretched again.
    6. The muscle spindles are restimulated, triggering another reflex contraction. The cycle repeats in a rhythmic fashion as long as the stretch is maintained.
*   **Role of Renshaw Cells:** Clonus can also be triggered by a spinal cord injury that disrupts descending cortical input to the Renshaw cell. The Renshaw cell is a glycinergic inhibitory interneuron that normally receives excitatory input from α-motor neuron collaterals and provides recurrent inhibition back to the same α-motor neuron. Loss of this specific inhibition permits repetitive, uncontrolled firing.

> [!warning] Diagram Alert
> Flowchart demonstrating the cyclical physiological mechanism of clonus, from the sudden maintained stretch to the repeated firing of hyperactive muscle spindles and subsequent rhythmic muscle contractions

### **Clinical Assessment and Grading**
The most common site to elicit this sign is the ankle, though it can be seen in other joints such as the patella, wrist, or jaw. 
*   **Ankle Clonus:** Initiated by brisk, maintained dorsiflexion of the foot. The response is rhythmic, repetitive plantar flexion at the ankle.
*   **Physiological vs. Pathological:** 
    *   *Mild Clonus:* 1 to 4 beats of clonus may occasionally be seen in anxious or highly reflexic individuals without underlying pathology.
    *   *Sustained Clonus:* Manifesting as 5 or more beats, sustained clonus is strictly pathological and indicates central nervous system disease.

**Grading of Deep Tendon Reflexes (DTR) Incorporating Clonus**

| Grade | Description | Clinical Implication |
| :--- | :--- | :--- |
| **0** | Absent | Lower motor neuron or nerve root lesion |
| **1+** | Hypoactive | Can be normal or pathological |
| **2+** | Brisk, normal | Healthy physiological state |
| **3+** | Hyperactive without clonus | Possible early or mild upper motor neuron lesion |
| **4+** | Hyperactive with **mild clonus** | Definite upper motor neuron lesion |
| **5+** | Hyperactive with **sustained clonus** | Severe upper motor neuron lesion |

### **Etiology**
Clonus indicates disinhibition of the spinal reflex arcs due to damage or disease of descending motor pathways (e.g., the corticospinal tract). Common causes include:
*   [[Traumatic brain injury]] (TBI)
*   [[Stroke and Rheumatic Heart Disease|Stroke]] (Cerebrovascular accident)
*   [[Multiple sclerosis]]
*   Spinal cord injury
*   Brain tumors
*   [[Cerebral palsy]]
*   Severe untreated infections affecting the CNS (e.g., meningitis or [[Rabies|encephalitis]])

**Mnemonic:**
To remember the classic signs of an Upper Motor Neuron Lesion (where clonus is prominently found), use the mnemonic **"SPASM"**:
*   **S**pasticity
*   **P**ositive Babinski sign
*   **A**bsent superficial reflexes
*   **S**uper-reflexia (Hyperreflexia)
*   **M**uscle Clonus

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
