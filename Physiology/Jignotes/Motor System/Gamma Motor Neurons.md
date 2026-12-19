---
status: pending
tags: []
subject: Physiology
topic: Motor System
up: 1217
---

# Gamma Motor Neurons

Gamma motor neurons ($\gamma$-motor neurons) are a specialized class of [[lower motor neurons]] located in the anterior horn of the spinal cord and the motor nuclei of cranial nerves. Unlike [[alpha motor neurons]] ($\alpha$-motor neurons) that drive actual muscle contraction, $\gamma$-motor neurons serve a crucial proprioceptive and regulatory role by adjusting the sensitivity of the [[muscle spindle]].

#### Key Characteristics
*   **Fiber Type:** They give rise to **Type A$\gamma$ motor nerve fibers**.
*   **Size:** Small, myelinated fibers averaging about 5 micrometers ($\mu$m) in diameter. 
*   **Prevalence:** They constitute approximately 31% of all motor nerve fibers innervating skeletal muscle.
*   **Target:** They exclusively innervate [[intrafusal muscle fibers]] (the specialized muscle fibers located *inside* the muscle spindle). They do *not* innervate the force-generating [[extrafusal muscle fibers]].
*   **Function:** They regulate [[muscle tone]] and the sensitivity of the muscle spindle to stretch. They do not contribute directly to the contractile force of the whole muscle.

> [!warning] Diagram Alert
> anatomy of the muscle spindle showing extrafusal fibers, intrafusal fibers, and their alpha and gamma motor neuron innervations

---

### Types of Gamma Motor Neurons

There are two functionally and anatomically distinct types of gamma motor neurons, which regulate different aspects of the muscle spindle response:

| Feature | Dynamic Gamma Motor Neurons ($\gamma$-dynamic) | Static Gamma Motor Neurons ($\gamma$-static) |
| :--- | :--- | :--- |
| **Target Intrafusal Fiber** | Dynamic nuclear bag fibers (Bag1 fibers) | Static nuclear bag fibers (Bag2 fibers) and Nuclear chain fibers |
| **Sensory Ending Affected** | Primary (Group Ia) afferent endings | Primary (Group Ia) and Secondary (Group II) afferent endings |
| **Physiological Effect** | Enhances the **dynamic response** (sensitivity to the *rate* and *velocity* of muscle stretch). | Enhances the **static response** (sensitivity to the *steady-state length* or degree of stretch). |
| **Primary Use** | Adjusting spindle sensitivity during rapid, changing movements. | Maintaining continuous muscle tone and posture during steady actions. |

**Mnemonic:** 
*   **D**ynamic $\gamma$-neurons go to **D**ynamic bags.
*   **S**tatic $\gamma$-neurons go to **S**tatic bags and **C**hain fibers (**S**uper **S**ecure **C**hains).

---

### Mechanism of Action: Alpha-Gamma Coactivation

When a muscle contracts, the extrafusal muscle fibers shorten. If the muscle spindle did not shorten simultaneously, it would become slack (unloaded), and the Ia afferent fibers would stop firing. This would deprive the [[central nervous system]] (CNS) of vital information regarding muscle length during the contraction. 

To prevent this "unloading," the central nervous system utilizes **[[Alpha Motor Neurons#Alpha-Gamma Coactivation|alpha-gamma coactivation]]**:
1.  **Simultaneous Firing:** Descending motor pathways from the motor cortex and brainstem simultaneously stimulate both alpha motor neurons and gamma motor neurons.
2.  **Intrafusal Contraction:** The $\gamma$-motor neurons trigger the contraction of the polar (striated) ends of the intrafusal muscle fibers.
3.  **Stretching the Equatorial Region:** Contraction of the ends pulls and stretches the central, non-contractile equatorial region of the spindle (where the sensory receptors are located).
4.  **Maintained Sensitivity:** This internal stretch keeps the spindle taut and sensitive to any unexpected changes in length, even as the overall muscle is actively shortening.

---

### Control of Gamma Motor Neuron Discharge

Unlike $\alpha$-motor neurons, $\gamma$-motor neurons do *not* receive direct synaptic input from sensory afferents (like the Ia afferent fibers). Instead, their baseline firing rate (and thus muscle tone) is tightly controlled by descending supraspinal tracts:

*   **Reticulospinal Tract**: Particularly the medullary and pontine reticulospinal tracts, which are major regulators of antigravity muscle tone and posture.
*   **Vestibulospinal Tract**: Excites $\gamma$-motor neurons to maintain balance and upright posture.
*   **Bulboreticular Facilitatory Area**: A region in the brainstem that sends continuous facilitatory signals to $\gamma$-motor neurons, increasing spindle sensitivity to stabilize joints during delicate or complex voluntary movements.

#### Clinical Application: Jendrassik Maneuver
The **Jendrassik maneuver** (having a patient interlock their fingers and pull them apart strongly) is used clinically to enhance weak or absent deep tendon reflexes. 
*   **Mechanism:** This massive upper body activation sends spillover excitatory signals to the descending supraspinal centers, which broadly increases $\gamma$-motor neuron discharge. 
*   **Result:** The muscle spindles in the lower limbs become tighter and more sensitive, leading to a more pronounced patellar tendon reflex (knee jerk).

---

### Comparison: Alpha vs. Gamma Motor Neurons

| Characteristic | Alpha Motor Neurons ($\alpha$-MN) | Gamma Motor Neurons ($\gamma$-MN) |
| :--- | :--- | :--- |
| **Size & Conduction** | Large, very fast conduction (Type A$\alpha$, ~14 $\mu$m). | Small, slower conduction (Type A$\gamma$, ~5 $\mu$m). |
| **Innervation Target** | Extrafusal muscle fibers (the bulk of the muscle). | Intrafusal muscle fibers (inside the muscle spindle). |
| **Primary Function** | Generate force for posture and movement. | Regulate spindle sensitivity and muscle tone. |
| **Reflex Input** | Direct monosynaptic excitation from Ia afferent fibers. | No direct input from sensory afferents. |
| **Sensory Feedback** | Force monitored by Golgi tendon organs (Ib afferents). | Length monitored by Muscle spindles (Ia and II afferents). |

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
