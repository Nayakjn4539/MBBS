---
status: pending
tags: []
subject: Physiology
topic: Spinal And Supraspinal Reflexes
up: 1242
---

# Clasp-Knife Phenomenon

*Disclaimer: The provided sources reference the Clasp-Knife phenomenon, lengthening reaction, Golgi tendon organ, and inverse stretch reflex primarily as examination topics. To provide a complete and comprehensive medical note, the detailed mechanistic explanations below incorporate external medical knowledge. Please independently verify this external information.*

### Definition & Overview
The Clasp-Knife Phenomenon (also known as the lengthening reaction) is a pathological neurological sign characterized by an initial high resistance to the passive stretch of a hypertonic muscle, followed by a sudden, dramatic reduction in resistance. The sensation mimics the physical action of opening a spring-loaded pocket knife. It is the classic clinical manifestation of the [[inverse stretch reflex]].

### Reflex Arc and Receptor Physiology
The phenomenon is driven by the interplay of two major proprioceptors providing continuous sensory feedback to the spinal cord:
*   **[[Muscle Spindle]]**: Provides *length feedback*. Triggers the [[stretch reflex]] to contract the muscle when it is lengthened.
*   **[[Golgi Tendon Organ]] (GTO)**: Provides *force feedback* or tension feedback. Triggers the inverse stretch reflex to relax the muscle under extreme tension to prevent tendon avulsion or muscle tearing.

#### Step-by-Step Mechanism
1.  **Passive Stretch**: A clinician passively and rapidly stretches a spastic limb (e.g., rapid knee flexion).
2.  **Initial Resistance (Spasticity)**: The rapid stretch powerfully activates the muscle spindles. Due to the lack of descending cortical inhibition (seen in UMN lesions), this triggers an exaggerated stretch reflex, causing severe muscle contraction and strong resistance against the examiner's movement.
3.  **Tension Accumulation**: As the examiner continues to apply force against the contracting muscle, tension within the muscle's tendon builds exponentially.
4.  **GTO Activation**: The extreme tension eventually crosses the high-threshold activation point of the Golgi tendon organ.
5.  **Afferent Signal**: Action potentials travel rapidly via myelinated Type Ib sensory fibers to the dorsal horn of the spinal cord.
6.  **Autogenic Inhibition**: The Ib fibers synapse onto inhibitory interneurons within the spinal cord. 
7.  **Sudden Release (Clasp-Knife)**: The inhibitory interneuron suppresses the alpha motor neuron supplying the same agonist muscle. The muscle suddenly relaxes, and the limb "gives way" or collapses, instantly terminating the resistance.

> [!warning] Diagram Alert
> Flowchart illustrating the reflex arc of the inverse stretch reflex, starting from Golgi tendon organ activation to the inhibition of the alpha motor neuron

### Clinical Significance
*   **Hallmark of Upper Motor Neuron Lesion**: The phenomenon is a classic sign of damage to the pyramidal/corticospinal tracts (e.g., stroke, traumatic spinal cord injury, or multiple sclerosis).
*   **Loss of Descending Inhibition**: Normally, supraspinal centers modulate spinal reflexes. Their disruption causes hyper-excitability of the stretch reflex, thereby necessitating the safety mechanism of the GTO to force relaxation and prevent structural damage.

### Differential Diagnosis: Spasticity vs. Rigidity
It is clinically vital to distinguish the clasp-knife phenomenon from other forms of muscle hypertonia during a neurological exam.

| Feature | Clasp-Knife Spasticity | Lead-Pipe Rigidity / Cogwheel Rigidity |
| :--- | :--- | :--- |
| **Underlying Lesion** | Pyramidal tract lesion (Upper Motor Neuron) | Extrapyramidal tract lesion ([[Basal Ganglia]]) |
| **Type of Resistance** | Velocity-dependent (increases drastically with rapid stretch) | Velocity-independent (constant regardless of stretch speed) |
| **Clinical Pattern** | High initial resistance followed by sudden release | Uniform, stiff resistance throughout the entire range of motion |
| **Affected Muscles** | Typically unidirectional (affects anti-gravity muscles: arm flexors, leg extensors) | Typically bidirectional (affects both agonist and antagonist muscle groups equally) |

### Mnemonic for Clasp-Knife Phenomenon
Remember the keyword **CLASP**:
*   **C** - **Corticospinal tract** damage (UMN lesion)
*   **L** - **Lengthening reaction**
*   **A** - **Autogenic inhibition**
*   **S** - **Spasticity** (velocity-dependent resistance)
*   **P** - **Post-synaptic inhibition** (mediated by the Golgi tendon organ)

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
