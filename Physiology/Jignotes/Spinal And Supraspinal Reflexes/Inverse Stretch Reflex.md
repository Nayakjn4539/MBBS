---
status: pending
tags: []
subject: Physiology
topic: Spinal And Supraspinal Reflexes
up: 1234
---

# Inverse Stretch Reflex

The inverse stretch reflex (also known as the **Golgi tendon reflex** or **inverse myotatic reflex**) is a protective, polysynaptic spinal reflex that causes a muscle to relax when it is subjected to extreme or prolonged tension. This mechanism acts as a negative feedback loop to prevent structural damage to the muscle fibers and tendons. 

#### **Components of the Reflex Arc**
*   **Receptor:** [[Golgi tendon organ]] (GTO).
*   **Stimulus:** Increased muscle tension (can occur through excessive passive stretching or severe active muscle contraction).
*   **Afferent Nerve Fiber:** Group Ib afferent fibers (fast, heavily myelinated).
*   **Integrating Center:** Spinal cord (Specifically, the reflex is **disynaptic**, meaning it involves two synapses and an inhibitory interneuron).
*   **Efferent Nerve Fiber:** Alpha motor neuron.
*   **Effector:** The homonymous skeletal muscle (the same muscle that was originally tensed).
*   **Response:** Muscle relaxation.

> [!warning] Diagram Alert
> Schematic representation of the inverse stretch reflex arc showing the Golgi tendon organ in the muscle tendon, the Group Ib afferent fiber traveling to the dorsal horn of the spinal cord, its synapse with an inhibitory interneuron, and the resulting inhibition of the alpha motor neuron leading back to the same muscle.

#### **Mechanism of Action**
1. **Detection:** When a muscle contracts strongly or is stretched excessively, the tension pulls on the collagen fibers within the [[tendon]]. This compresses the nerve endings of the Golgi tendon organ.
2. **Afferent Transmission:** The mechanical deformation triggers an [[action potential]] that travels via **Group Ib afferent fibers** to the dorsal horn of the spinal cord.
3. **Central Integration (Disynaptic Pathway):** 
   * The Group Ib afferent fibers synapse onto an **inhibitory interneuron** in the spinal cord.
   * Simultaneously, collateral branches may synapse onto excitatory interneurons that supply the antagonistic muscles (a process known as **reciprocal excitation**).
4. **Efferent Transmission:** The inhibitory interneuron releases inhibitory neurotransmitters (such as [[glycine]] or [[Gamma-Aminobutyric Acid|GABA]]), which hyperpolarize the **alpha motor neuron** supplying the tensed muscle.
5. **Effector Response:** The hyperpolarization turns off the motor drive to the muscle, causing immediate **muscle relaxation** and a drop in tension.

#### **Physiological Significance**
*   **Protection against Tearing:** The primary function of the inverse stretch reflex is protective. By causing relaxation when tension reaches a critical threshold, it prevents the muscle from tearing or the tendon from avulsing from its bony attachment. This sudden relaxation is often referred to as the **lengthening reaction**.
*   **Equalization of Muscle Force:** The reflex helps to distribute the contractile load evenly across all muscle fibers. Fibers exerting too much tension are selectively inhibited, transferring the load to less involved fibers, which ensures smooth and coordinated movement.
*   **Maintenance of Posture:** It works in concert with the [[stretch reflex]] to regulate [[muscle tone]] and maintain steady posture without undesirable oscillation.

#### **Clinical Application: [[Clasp-Knife Phenomenon]]**
In clinical neurology, the clasp-knife phenomenon is an exaggerated manifestation of the inverse stretch reflex seen in patients with an **upper motor neuron lesion** (such as after a stroke). 
*   When an examiner passively stretches a spastic limb (e.g., flexing a highly rigid, extended knee), there is initially massive resistance due to a hyperactive stretch reflex.
*   As the examiner applies more force, the tension builds until it intensely fires the Golgi tendon organs.
*   This triggers a sudden, massive inverse stretch reflex, causing the limb's resistance to "melt away" instantly, snapping closed or open much like the blade of a pocket clasp-knife.

---
**💡 Mnemonic for Reflex Receptors and Functions:**
**"Spindle senses Stretch (Length), GTO senses Go-To-Off (Tension)"**
*   **S**pindle = **S**tretch / Length (initiates contraction).
*   **GTO** = **G**oes **T**o **O**ff (senses tension, turns *off* the muscle via relaxation).
---

### **Comparison: Stretch Reflex vs. Inverse Stretch Reflex**

| Feature | Stretch Reflex (Myotatic) | Inverse Stretch Reflex (Inverse Myotatic) |
| :--- | :--- | :--- |
| **Receptor** | [[Muscle spindle]] | Golgi tendon organ |
| **Stimulus** | Increased muscle length (stretch) | Increased muscle tension |
| **Receptor Arrangement** | In parallel with extrafusal fibers | In series with extrafusal fibers |
| **Afferent Fiber** | Group Ia afferent fibers and Group II afferent fibers | Group Ib afferent fibers |
| **Synapses Involved** | Monosynaptic (one synapse) | Disynaptic (two synapses; involves interneuron) |
| **Efferent Target** | Alpha motor neuron | Alpha motor neuron |
| **Effector Response** | Muscle contraction | Muscle relaxation |
| **Antagonistic Muscle** | Inhibited ([[reciprocal inhibition]]) | Excited (reciprocal excitation) |
| **Function** | Maintains posture and muscle tone | Protects against muscle/tendon rupture |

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
