---
status: pending
tags: []
subject: Physiology
topic: Spinal And Supraspinal Reflexes
up: 1233
---

# Stretch Reflex

### Overview of Stretch Reflex
The **stretch reflex** (also known as the **myotatic reflex**) is the most fundamental reflex in the regulation of posture and movement. It is defined as a stereotyped, involuntary motor response where the stretch of a muscle serves as the stimulus, and the contraction of that same stretched muscle is the response. 

*   It is the best-known example of a **monosynaptic reflex**, meaning there is only one synapse between the afferent sensory neuron and the efferent motor neuron in the central nervous system (CNS).
*   The primary receptor involved is the **[[muscle spindle]]**, a specialized sense organ located within the fleshy part of the muscle.

> [!warning] Diagram Alert
> Schematic representation of the stretch reflex arc showing the muscle spindle, Ia afferent fiber, monosynaptic connection to the alpha motor neuron in the spinal cord, and the efferent projection back to the extrafusal muscle fibers, alongside the inhibitory interneuron circuit to the antagonist muscle.

### Types of Stretch Reflex
There are two distinct types of stretch reflexes based on the nature of the stimulus and the sensory fibers involved:

#### 1. Phasic Stretch Reflex
*   **Stimulus:** Rapid, sudden stretch of the muscle (e.g., tapping a muscle tendon with a reflex hammer).
*   **Receptor & Afferent:** Initiated by the primary endings of the muscle spindle, utilizing fast-conducting **group Ia afferent fibers**.
*   **Response:** A rapid, transient contraction of the muscle. This is the basis of clinical deep tendon reflexes like the **knee jerk reflex**.

#### 2. Tonic Stretch Reflex
*   **Stimulus:** Slow, steady, or sustained stretch (e.g., passive bending of a joint or the constant pull of gravity).
*   **Receptor & Afferent:** Initiated by both **group Ia afferent fibers** and **group II afferent fibers** from the muscle spindles.
*   **Response:** A sustained muscle contraction that contributes significantly to **[[muscle tone]]** and the maintenance of posture against gravity.

### Components of the Stretch Reflex Arc

| Component | Structure Involved | Function |
| :--- | :--- | :--- |
| **Receptor** | **Muscle spindle** | Detects the amount and rate of stretch within the muscle. |
| **Afferent Limb** | **Group Ia afferent fibers** and **Group II afferent fibers** | Conducts action potentials from the muscle spindle to the dorsal horn of the spinal cord. |
| **Integrating Center** | **Spinal cord** | Features a direct, **monosynaptic connection** releasing excitatory glutamate onto the motor neuron. |
| **Efferent Limb** | **[[Alpha motor neurons]]** | Exits via the ventral root and conducts action potentials back to the muscle. |
| **Effector** | **[[Extrafusal muscle fibers]]** | The main skeletal muscle fibers that contract to oppose the stretch. |

### Mechanism of [[Reciprocal Inhibition]]
A critical feature of the stretch reflex is its dual action on opposing muscle groups. When a stretch reflex excites one muscle (the protagonist), it simultaneously inhibits the antagonist muscles. This is known as **reciprocal inhibition**.

*   **Pathway:** Inside the spinal cord, the incoming **group Ia afferent fiber** bifurcates. One branch directly excites the homonymous **alpha motor neuron**.
*   The other branch terminates on a specialized inhibitory interneuron known as a **Golgi bottle neuron** (or Ia inhibitory interneuron).
*   The inhibitory interneuron releases an inhibitory neurotransmitter (like [[glycine]]) onto the **alpha motor neuron** that supplies the antagonist muscle, causing an **inhibitory postsynaptic potential** (IPSP).
*   **Significance:** Prevents opposing muscles from contracting simultaneously, allowing the intended movement to occur smoothly and efficiently.

### Damping Function (Signal Averaging)
The stretch reflex provides a crucial **damping function** to smooth out muscle contractions. 
*   Motor signals from the brain often arrive at the spinal cord in an uneven, jerky fashion. 
*   The muscle spindle reflex acts as a "shock absorber" or signal averager. If the spindle apparatus is intact, the resulting muscle contraction is smooth. 
*   Damage to the posterior roots or the spindle system results in oscillating, jerky, or unsmooth movements.

### Clinical Applications: Deep Tendon Reflexes (DTRs)
Clinicians use the stretch reflex (muscle jerks) to evaluate the integrity of the peripheral nerves and the degree of facilitation from the central nervous system.

#### Common Reflexes and Spinal Segments
*   **Biceps reflex:** C5, C6 spinal nerves
*   **Triceps reflex:** C7 spinal nerve
*   **Patellar (Knee Jerk) reflex:** L4 spinal nerve
*   **Achilles (Ankle) reflex:** S1 spinal nerve

> **Mnemonic for DTR Spinal Roots:**
> **1, 2, 3, 4, 5, 6, 7, 8!**
> S**1**, S**2** (Achilles/Ankle)
> L**3**, L**4** (Patellar/Knee)
> C**5**, C**6** (Biceps)
> C**7**, C**8** (Triceps)

#### Clinical Interpretation & Grading
Reflexes are typically graded on a scale from 0 to 5+:
*   **0:** Absent (Indicates lower motor neuron lesion, peripheral neuropathy, or [[spinal shock]])
*   **1+:** Hypoactive
*   **2+:** Brisk, normal
*   **3+:** Hyperactive without [[clonus]]
*   **4+:** Hyperactive with mild clonus (Suggestive of upper motor neuron lesion and increased facilitatory impulses from the brain)
*   **5+:** Hyperactive with sustained clonus

### Role of [[Gamma Motor Neurons]]
While **alpha motor neurons** cause the main muscle mass to contract, **gamma motor neurons** innervate the contractile ends of the intrafusal fibers inside the muscle spindle. 
*   **Alpha-Gamma Coactivation:** During voluntary movement, both alpha and gamma motor neurons are stimulated simultaneously. 
*   **Purpose:** This prevents the muscle spindle from becoming slack or "unloaded" when the extrafusal muscle shortens. By maintaining tension on the intrafusal fibers, the spindle remains sensitive to unexpected changes in muscle length throughout the entire range of motion, preserving the reflex capability.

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
