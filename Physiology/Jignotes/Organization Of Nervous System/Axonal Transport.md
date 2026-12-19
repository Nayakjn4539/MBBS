---
status: pending
tags: []
subject: Physiology
topic: Organization Of Nervous System
up: 1108
---

# Axonal Transport

### Overview of Axonal Transport
Axonal transport (also known as axoplasmic transport) is the active physiological process responsible for the movement of organelles, proteins, lipids, and neurotransmitter vesicles to and from a neuron's cell body (soma) along its axon. 

Because the soma serves as the metabolic engine of the neuron where protein synthesis occurs, and simple diffusion is entirely too slow to distribute materials across long axons, this specialized transport system is essential to maintain neuronal homeostasis and synaptic transmission.

### Mechanism of Transport
*   **Tracks:** Cytoskeletal structures called [[microtubules]] run longitudinally along the core of the axon, acting as a system of guidewires or tracks.
*   **Energy Requirement:** The transport mechanism requires continuous metabolic energy in the form of [[Adenosine Triphosphate|ATP]] and involves calcium ions.
*   **Molecular Motors:** Transport is driven by specific motor proteins that attach to the cargo and "walk" along the microtubules using ATP hydrolysis.

> [!warning] Diagram Alert
> Schematic of an axon showing microtubules acting as tracks, with kinesin moving cargo anterogradely and dynein moving cargo retrogradely

### Types of Axonal Transport

Depending on the direction of flow, axonal transport is classified into two major pathways:

#### 1. Anterograde Transport (Orthograde Transport)
This pathway moves materials *away* from the cell body and toward the axon terminals. It is exclusively mediated by the molecular motor protein **kinesin**. It consists of two components operating at different speeds:

*   **Fast Anterograde Transport:**
    *   **Velocity:** Rapid, proceeding at approximately 400 mm/day.
    *   **Cargo:** Transports membrane-bound organelles, [[mitochondria]], neurotransmitter vesicles, and neurotrophins that are packaged in the [[endoplasmic reticulum]] and [[Golgi apparatus]] of the soma.
*   **Slow Anterograde Transport:**
    *   **Velocity:** Much slower, occurring at about 0.5 to 10 mm/day (averaging ~1 mm/day).
    *   **Cargo:** Transports soluble substances dissolved in the cytoplasm, primarily cytoskeletal proteins (like [[microfilaments]] and microtubules) and enzymes required for the structural and metabolic maintenance of the axon.

#### 2. Retrograde Transport
This pathway moves materials from the synaptic terminals *back* toward the cell body. 
*   **Motor Protein:** Mediated by the molecular motor protein **dynein** (specifically, cytoplasmic dynein).
*   **Velocity:** Approximately 200 mm/day.
*   **Cargo:**
    *   Used synaptic vesicles and degraded cellular materials, which are returned to the soma to be processed by [[lysosomes]].
    *   Target-derived survival signals, such as nerve growth factors, which are taken up via endocytosis at the nerve ending and delivered to the nucleus to regulate gene expression.

### Clinical & Pathological Significance

The retrograde transport mechanism, while vital for neuronal survival, acts as a vulnerability that can be exploited by various pathogens to invade the [[central nervous system]] (CNS):
*   **Viral Infections:** Neurotropic viruses such as the [[Rabies virus]] and Chicken pox virus (Varicella-zoster) are taken up at peripheral nerve endings and use retrograde transport to travel to the cell bodies in the CNS or dorsal root ganglia.
*   **Tetanus Toxin:** The toxin produced by *Clostridium tetani* binds to presynaptic membranes at the neuromuscular junction, is internalized, and utilizes retrograde axonal transport to reach the spinal cord. There, it blocks the release of inhibitory neurotransmitters (like [[Gamma-Aminobutyric Acid|GABA]] and [[glycine]]), leading to spastic paralysis.
*   **Nerve Injury:** When an axon is severed (axotomy), the interruption of normal axonal transport causes the distal segment to undergo [[Wallerian degeneration]]. Meanwhile, the lack of retrogradely transported nerve growth factors leads to degenerative changes in the cell body known as chromatolysis.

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
