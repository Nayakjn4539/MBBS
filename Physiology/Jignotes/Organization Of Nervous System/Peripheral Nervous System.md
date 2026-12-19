---
status: pending
tags: []
subject: Physiology
topic: Organization Of Nervous System
up: 1096
---

# Peripheral Nervous System

### Organization of the Peripheral Nervous System (PNS)

The Peripheral Nervous System (PNS) serves as the critical interface between the [[Central Nervous System]] (CNS) and the external environment and internal body structures. It consists of all nervous tissue outside the brain and spinal cord, functioning to collect and convey sensory information to the CNS and transmit motor commands from the CNS to effector organs. 

> [!warning] Diagram Alert
> structural organization and major functional subdivisions of the peripheral nervous system

#### Anatomical Components of the PNS
The PNS is structurally organized into nerves (bundles of axons) and ganglia (clusters of neuronal cell bodies). 

*   **Cranial Nerves:** Arise directly from the brain and brainstem. They primarily innervate structures of the head and neck.
*   **Spinal Nerves:** Arise from the spinal cord. Each of the 31 pairs of spinal nerves is formed by the fusion of a dorsal root (sensory) and a ventral root (motor).
*   **Ganglia:** Small collections of neuronal cell bodies located outside the CNS. Major types include dorsal root ganglia (contain cell bodies of pseudounipolar sensory neurons) and autonomic ganglia (contain cell bodies of postganglionic autonomic neurons).

#### Connective Tissue Organization of a Peripheral Nerve
A peripheral nerve trunk is highly organized and protected by three distinct layers of connective tissue:

1.  **Endoneurium:** The innermost layer of delicate connective tissue surrounding each individual nerve fiber along with its associated Schwann cell and basal lamina.
2.  **Perineurium:** A denser connective tissue layer that bundles multiple nerve fibers together into a fascicle. 
3.  **Epineurium:** The thick, outermost connective tissue sheath that encapsulates multiple fascicles, blood vessels, and adipose tissue to form the complete peripheral nerve.

> [!warning] Diagram Alert
> cross section of a peripheral nerve showing epineurium, perineurium, and endoneurium layers

#### Cellular Elements of the PNS
Unlike the CNS, the PNS contains specific glial cells responsible for support and myelination:
*   **Schwann Cells:** Wrap around axons in the PNS to form the myelin sheath, which dramatically increases the speed of action potential conduction (saltatory conduction). Unmyelinated axons are also engulfed by Schwann cell cytoplasm but lack the multiple myelin wrappings.
*   **Satellite Cells:** Surround and support neuronal cell bodies within the peripheral ganglia.

---

### Functional Divisions of the PNS

The PNS is broadly divided into two major functional divisions: the **Sensory (Afferent) Division** and the **Motor (Efferent) Division**.

> **Mnemonic:** **SAME DAVE**
> **S**ensory = **A**fferent | **M**otor = **E**fferent
> **D**orsal = **A**fferent | **V**entral = **E**fferent

#### 1. Sensory (Afferent) System
Transmits impulses from peripheral receptors back to the CNS. 
*   **Somatic Sensory:** Carries signals from skin, skeletal muscles, bones, and joints (e.g., touch, pressure, pain, temperature, proprioception).
*   **Visceral Sensory:** Carries signals from internal organs (e.g., stretch, ischemia, visceral pain).

**Classification of Peripheral Sensory Fibers:**
| Fiber Type | Myelination | Diameter & Speed | Primary Sensory Function |
| :--- | :--- | :--- | :--- |
| **A-alpha fibers (Ia, Ib)** | Heavily myelinated | Largest, Fastest | Proprioception (from muscle spindles, Golgi tendon organs) |
| **A-beta fibers (II)** | Moderately myelinated | Large, Fast | Discriminatory touch, pressure, vibration |
| **A-delta fibers (III)** | Lightly myelinated | Small, Intermediate | Fast/sharp pain, cold temperature |
| **[[Sensation Of Pain, Itch And Temperature\|C fibers]] (IV)** | Unmyelinated | Smallest, Slowest | Slow/aching pain, warm temperature, crude touch |

#### 2. Motor (Efferent) System
Transmits impulses from the CNS to effector organs (muscles and glands). It is further subdivided into the **Somatic Nervous System** and the **Autonomic Nervous System**.

##### A. Somatic Nervous System
*   **Control:** Voluntary.
*   **Effector Target:** [[Physiological Anatomy of Skeletal Muscle|Skeletal muscle]].
*   **Neural Pathway:** Consists of a single heavily myelinated motor neuron (the alpha motor neuron) extending directly from the CNS to the neuromuscular junction.
*   **Neurotransmitter:** Releases [[acetylcholine]] which binds to [[nicotinic receptors]] to initiate muscle contraction.

##### B. [[Autonomic Nervous System]] (ANS)
*   **Control:** Involuntary.
*   **Effector Targets:** Smooth muscle, [[cardiac muscle]], pacemaker cells, and [[Cholinergic Drugs|exocrine glands]]/[[Blood|endocrine glands]].
*   **Neural Pathway:** Typically utilizes a two-neuron chain consisting of a preganglionic neuron (originating in the CNS) and a postganglionic neuron (originating in an autonomic ganglion).
*   **Subdivisions:**
    1.  **Sympathetic Nervous System:** The "fight-or-flight" system (Thoracolumbar outflow). Activates the body for emergency situations, energy expenditure, and stress responses.
    2.  **Parasympathetic Nervous System:** The "rest-and-digest" system (Craniosacral outflow). Promotes energy conservation, digestion, and restorative bodily functions.
    3.  **[[Enteric Nervous System]]:** The "brain of the gut." An extensive, semi-autonomous network of neurons situated in the walls of the gastrointestinal tract controlling motility and secretion.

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
