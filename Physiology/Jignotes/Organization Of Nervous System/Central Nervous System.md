---
status: pending
tags: []
subject: Physiology
topic: Organization Of Nervous System
up: 1095
---


# Central Nervous System (Organization)

The Central Nervous System (CNS) is the primary command and integration center of the body. It consists of the brain and the spinal cord, which work together to process sensory information, generate motor commands, and regulate higher cognitive and autonomic functions. 

> [!warning] Diagram Alert
> Schematic flowchart showing the major hierarchical divisions of the Central Nervous System from the brain down to the spinal cord

## Major Divisions of the Brain
The brain is anatomically and embryologically divided into three primary vesicles that further differentiate into secondary structures. 

**Mnemonic to remember the secondary vesicles from rostral to caudal:**
*“**T**ell **D**iana **M**eet **M**e **M**onday”*
(Telencephalon, Diencephalon, Mesencephalon, Metencephalon, Myelencephalon)

### 1. Forebrain (Prosencephalon)
The forebrain is the most highly developed section of the human brain, responsible for complex processing, autonomic control, and sensory relay.
*   **Telencephalon (Cerebrum):** 
    *   Contains the cerebral cortex, [[basal ganglia]], [[hippocampus]], and [[amygdala]].
    *   **Functions:** Sensory perception, cognition, learning and memory, motor planning, voluntary movement, and language.
*   **Diencephalon:**
    *   Contains the [[thalamus]] and Adrenal Gland.
    *   **Functions:** 
        *   **Thalamus:** Serves as the primary sensory and motor relay station to the cerebral cortex and regulates cortical activation.
        *   **Hypothalamus:** The "head ganglion" for autonomic and endocrine control, regulating motivated behavior, temperature, and circadian rhythms.

### 2. Midbrain (Mesencephalon)
The midbrain acts as a crucial relay and reflex center.
*   Contains the corpora quadrigemina (colliculi), cerebral peduncles, [[substantia nigra]], and tegmentum.
*   **Functions:** Acoustic relay and mapping, control of the eye (including movement, lens, and pupillary reflexes), and pain modulation via the periaqueductal gray. It also houses the central pattern generator for locomotion and righting reflexes.

### 3. Hindbrain (Rhombencephalon)
The hindbrain connects the rest of the brain to the spinal cord and is vital for basic survival functions and movement coordination.
*   **Metencephalon:**
    *   **Pons:** Bridges the cerebellum to the brainstem. Involved in respiratory and urinary control, eye movement, and facial sensation/motor control.
    *   **[[Cerebellum]]:** Sits dorsal to the pons and medulla. Responsible for motor coordination, motor learning, and maintaining equilibrium.
*   **Myelencephalon:**
    *   **Medulla Oblongata:** Continuous with the spinal cord. Houses vital autonomic centers for cardiovascular and respiratory control, auditory and vestibular input, and brainstem reflexes.

### The Brainstem
The midbrain, pons, and medulla oblongata are collectively referred to as the brainstem. The brainstem is the conduit for all ascending and descending pathways and contains the [[reticular activating system]], which is essential for maintaining consciousness and alertness.

## The Spinal Cord
The spinal cord is a cylindrical extension of the medulla oblongata that begins at the base of the skull and typically terminates between the L1 and L2 vertebrae in adults. 

*   **Segments:** Divided into 31 segments (8 Cervical, 12 Thoracic, 5 Lumbar, 5 Sacral, 1 Coccygeal), each giving rise to a pair of spinal nerves.
*   **Gray Matter:** Forms an "H" or butterfly shape centrally.
    *   **Dorsal horn:** Primarily sensory, receiving afferent input from the body.
    *   **Ventral horn:** Primarily motor, containing the cell bodies of motor neurons that project out via ventral roots to skeletal muscle.
    *   **Intermediolateral horn (Lateral horn):** Present in specific segments (T1-L2), housing preganglionic autonomic neurons.
*   **Functions:** Receives sensory input, houses reflex circuits (e.g., [[stretch reflex]], [[withdrawal reflex]]), and provides somatic and autonomic motor output.

## Structural Organization of Tissue
The tissue of the CNS is broadly organized by the density of neuronal cell bodies versus myelinated axons.

*   **Gray Matter:** Regions containing high concentrations of neuronal cell bodies, dendrites, and unmyelinated axons. In the CNS, gray matter is organized into:
    *   **[[Nucleus]] (Nuclei):** Distinct clusters of neuronal cell bodies deep within the brain (e.g., thalamic nuclei, cranial nerve nuclei).
    *   **Cortex:** Neurons organized into layers on the surface of the CNS (e.g., cerebral cortex, cerebellar cortex).
*   **White Matter:** Regions containing high concentrations of axon pathways. The white color comes from the high lipid content of the myelin sheath surrounding the axons. These bundles are typically referred to as tracts or fasciculi (e.g., corticospinal tract, spinothalamic tract).

## Cellular Components of the CNS
The CNS is composed of two principal cell types:

1.  **Neurons (Nerve cells):** The fundamental working units of the nervous system responsible for generating, receiving, and transmitting electrical signals (action potentials) and chemical signals (neurotransmitters).
2.  **Glial Cells (Neuroglia):** Non-neuronal supporting cells that outnumber neurons by an order of magnitude (about 10:1) and are critical for maintaining the internal milieu.
    *   **Astrocytes:** Star-shaped cells that provide a mechanical matrix, maintain the Blood-Brain Barrier, buffer extracellular potassium and neurotransmitters (like glutamate), and form glial scars after injury.
    *   **Oligodendrocytes:** Provide the myelin sheath around axons in the CNS, increasing the speed of action potential conduction.
    *   **Microglia:** Modified immune cells that act as the primary phagocytes of the CNS, clearing cellular debris and microbes.
    *   **Ependymal cells:** Epithelial cells lining the ventricular system of the brain; specialized ependymal cells in the choroid plexus secrete [[cerebrospinal fluid]] (CSF).

## Functional Summary of CNS Regions

| CNS Region | Major Functions |
| :--- | :--- |
| **Spinal Cord** | Sensory input relay, reflex circuits, somatic and autonomic motor output. |
| **Medulla** | Cardiovascular and respiratory control, brainstem reflexes, auditory/vestibular input. |
| **Pons** | Respiratory/urinary control, facial sensation/motor control, control of eye movement. |
| **Cerebellum** | Motor coordination, motor learning, posture, and equilibrium. |
| **Midbrain** | Acoustic relay/mapping, pupillary reflexes, pain modulation. |
| **Thalamus** | Sensory and motor relay to the cerebral cortex, regulation of cortical activation. |
| **Hypothalamus** | Autonomic and endocrine control, motivated behavior, temperature regulation. |
| **Basal Ganglia** | Shaping patterns of thalamocortical motor inhibition, motor planning. |
| **Cerebral Cortex** | Sensory perception, cognition, learning/memory, voluntary movement, language. |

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
