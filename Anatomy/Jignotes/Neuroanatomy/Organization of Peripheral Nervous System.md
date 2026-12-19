---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 941
---
# Organization of Peripheral Nervous System

The [[Peripheral Nervous System]] (PNS) serves as the critical communication relay between the central nervous system (CNS) and the rest of the body. It consists of all the nervous tissue situated outside the cranial cavity and vertebral canal, comprising cranial nerves, spinal nerves, and their associated ganglia.

> [!warning] Diagram Alert
> flowchart showing the anatomical and functional divisions of the peripheral nervous system

### Anatomical Organization of the PNS
Anatomically, the PNS is composed of bundles of nerve fibers supported by connective tissue, which emerge from the brain and spinal cord to reach peripheral structures.

*   **cranial nerves**: There are **12 pairs** of cranial nerves that emerge directly from the brain and pass through various foramina in the skull to innervate the head, neck, and specific viscera.
*   **spinal nerves**: There are **31 pairs** of spinal nerves that originate from the spinal cord and exit the vertebral column via the intervertebral foramina. Each spinal nerve is formed by the union of an anterior (motor) root and a posterior (sensory) root.

**Regional Breakdown of Spinal Nerves:**
| Region | Number of Nerve Pairs | Associated Vertebrae Notes |
| :--- | :--- | :--- |
| **Cervical** | 8 pairs | Note: There are 8 cervical nerves but only 7 cervical vertebrae. |
| **Thoracic** | 12 pairs | Correspond directly to the 12 thoracic vertebrae. |
| **Lumbar** | 5 pairs | Correspond to the 5 lumbar vertebrae. |
| **Sacral** | 5 pairs | Emerge from the sacrum. |
| **Coccygeal**| 1 pair | Emerge from the coccyx region (despite 4 coccygeal vertebrae). |

### Functional Organization of the PNS
Functionally, the peripheral nervous system is divided into two major systems that manage voluntary and involuntary activities.

**1. Somatic (Cerebrospinal) Nervous System**
*   Controls voluntary actions and innervates somatic structures such as skeletal muscles, skin, and joints.
*   **Pathway:** Its efferent (motor) fibers reach the effector organs (skeletal muscles) directly *without any interruption* or relay. 

**2. [[Autonomic Nervous System]] (ANS)**
*   Controls involuntary visceral functions, innervating smooth muscle, cardiac muscle, and secretory glands.
*   **Pathway:** Its efferent fibers do not travel directly to the target. Instead, they first relay in an autonomic ganglion before the postganglionic fibers pass to the effector organs.
*   **Subdivisions:** The ANS is further subdivided into the **sympathetic** (thoracolumbar outflow) and **parasympathetic** (craniosacral outflow) nervous systems.

### Microscopic Structure of a Peripheral Nerve
A peripheral nerve is essentially a collection of nerve fibers held together and protected by three distinct connective tissue coats:

1.  **Endoneurium:** A delicate, loose connective tissue layer that surrounds a *single individual nerve fiber* (axon, Schwann cells, and basal lamina). It contains collagen fibrils, fibroblasts, and occasional macrophages, but lacks blood vessels.
2.  **Perineurium:** A specialized layer of flattened perineurial cells that surrounds a *nerve fascicle* (a bundle of nerve fibers). The cells are connected by tight junctions, forming a highly selective **blood-nerve barrier**.
3.  **Epineurium:** The outermost dense irregular connective tissue layer that surrounds the *entire peripheral nerve* and binds multiple fascicles together. **Vasa nervorum** (blood vessels supplying the nerve) are exclusively located in the epineurium and perineurium.

> [!warning] Diagram Alert
> transverse section of a peripheral nerve showing the arrangement of endoneurium, perineurium, and epineurium

### Peripheral Ganglia
A ganglion is defined as an aggregation of nerve cell bodies located outside the central nervous system. In the PNS, ganglia are broadly classified into sensory and autonomic types, which possess distinct histological and functional characteristics.

**Comparison of Sensory and Autonomic Ganglia:**

| Feature | Sensory Ganglion (e.g., Dorsal Root Ganglion) | Autonomic Ganglion (e.g., Sympathetic Ganglion) |
| :--- | :--- | :--- |
| **Neuron Type** | Pseudounipolar neurons | Multipolar neurons |
| **Neuron Shape & Size** | Large and spherical | Small and irregular |
| **Nucleus Position** | Large, vesicular, and centrally placed | Large, vesicular, and eccentrically placed |
| **Neuronal Arrangement** | Neurons are arranged in distinct groups or clusters | Neurons are randomly scattered among nerve fibers |
| **Satellite Cells** | Form a complete, continuous ring around the neuronal body | Present, but do not form a complete ring around the body |

### Mnemonic for Cranial Nerves
To easily memorize the 12 pairs of cranial nerves in order (I to XII), you can use this fun, classic mnemonic to guarantee exam readiness:

*   **I** - **Oh** (*Olfactory*)
*   **II** - **Oh** (*Optic*)
*   **III** - **Oh** (*Oculomotor*)
*   **IV** - **Try** (*Trochlear*)
*   **V** - **Try** (*Trigeminal*)
*   **VI** - **Again** (*Abducent*)
*   **VII** - **Failure** (*Facial*)
*   **VIII** - **Victory** (*Vestibulocochlear*)
*   **IX** - **Give** (*Glossopharyngeal*)
*   **X** - **Value** (*Vagus*)
*   **XI** - **And** (*Accessory*)
*   **XII** - **Happiness** (*Hypoglossal*)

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
