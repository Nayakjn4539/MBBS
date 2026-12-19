---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 96
---

# Sensory ganglia

### General Features and Location
Sensory ganglia are aggregations of neuronal cell bodies situated just outside the [[central nervous system]]. They act as relay stations that carry sensory impulses (afferent information) from peripheral receptors toward the central nervous system. 

Major examples include:
*   **Dorsal root ganglia** associated with the posterior roots of the spinal nerves.
*   **Sensory ganglia of cranial nerves**, specifically the [[trigeminal nerve]] (V), [[facial nerve]] (VII), [[vestibulocochlear nerve]] (VIII), [[glossopharyngeal nerve]] (IX), and [[vagus nerve]] (X).

### Embryological Origin
Sensory ganglia develop from [[neural crest cells]] rather than the neural tube. 

### Microscopic Anatomy 
When viewed under a microscope, a sensory ganglion exhibits a highly organized architecture composed of neurons, supportive cells, nerve fibers, and connective tissue. 

> [!warning] Diagram Alert
> microscopic section of a sensory ganglion showing pseudounipolar neurons arranged in clusters separated by bundles of myelinated nerve fibers with each neuronal body completely surrounded by a ring of satellite cells

#### 1. Ganglion Cells (Neurons)
*   **Type of Neuron:** The majority are **pseudounipolar neurons**. A notable exception is the vestibulocochlear ganglion, which contains **bipolar neurons**.
*   **Arrangement:** The neuronal cell bodies are distinctly arranged in **groups or clusters**, mostly concentrated at the periphery of the ganglion.
*   **Morphology:** The cell bodies are large and spherical. 
*   **Nucleus:** Each neuron features a large, vesicular, and **centrally placed nucleus** with a prominent nucleolus.
*   **Axonal Bifurcation:** The single axon extending from the cell body bifurcates into a peripheral process (carrying information from the [[sensory receptors]]) and a central process (passing information into the [[spinal cord]] or brainstem).

#### 2. Supportive Cells
*   **Satellite cells (Capsular cells):** These are small, flattened, or low cuboidal cells that form a **well-defined, complete ring (capsule)** around the cell body of each individual neuron. 
*   **Function:** Satellite cells provide structural support, insulate the neuronal bodies, and regulate the exchange of metabolic substances within the peripheral microenvironment. Since sensory neurons do not receive synapses within the ganglion, this satellite cell capsule remains uninterrupted. 

#### 3. Nerve Fibers
*   **Organization:** Numerous fascicles of **myelinated nerve fibers** pass between the clusters of neurons. These fibers separate the neuronal groups and represent the processes entering and leaving the ganglion.

#### 4. Connective Tissue Capsule
*   The entire ganglion is enclosed by a well-defined **connective tissue capsule** formed by irregular connective tissue.
*   This capsule contains adipose cells, blood vessels, and fine connective tissue septa that penetrate the interior of the ganglion to provide structural framework.

### Clinical and Physiological Significance
*   **Action Potential Conduction:** Unlike neurons in the central nervous system, an action potential in a dorsal root ganglion neuron may initiate in the distal peripheral process, completely bypass the cell body, and continuously propagate along the proximal process to reach the synaptic terminals in the dorsal horn of the spinal cord.
*   **Receptor Activation:** The distal nerve endings of these neurons feature various sensory receptors activated by mechanical, thermal, chemical, and noxious stimuli.

### Comparative Histology: Sensory vs. Autonomic Ganglia
To effectively identify histological slides in an exam, it is crucial to differentiate sensory ganglia from [[autonomic ganglia]].

| Feature | Sensory ganglia | Autonomic ganglia (e.g., Sympathetic ganglia) |
| :--- | :--- | :--- |
| **Neuron Type** | Pseudounipolar neurons | Multipolar neurons |
| **Neuron Arrangement** | Clustered in groups at the periphery | Scattered randomly throughout |
| **Neuron Shape** | Large and spherical | Large and irregular in shape |
| **Nucleus Position** | Centrally placed | Eccentrically placed |
| **Satellite cells** | Form a complete, continuous ring/capsule | Few in number, forming an incomplete ring |
| **Synapses** | No synapses within the ganglion | Synapses occur within the ganglion |
| **Nerve Fibers** | Myelinated nerve fibers in discrete thick bundles | Mix of unmyelinated (postganglionic) and myelinated (preganglionic) fibers |

**Mnemonic for Sensory Ganglion Histology:**
**SENSORY**
*   **S**pherical neurons
*   **E**xactly central nuclei
*   **N**eural crest origin
*   **S**atellite cells form a complete ring
*   **O**rganized in distinct clusters
*   **R**oot (Dorsal root ganglia)
*   **Y**-shaped (Pseudounipolar) axonal processes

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
