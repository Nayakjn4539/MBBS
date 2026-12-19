---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 940
---
# Organization of Central Nervous System

### Major Divisions of the Central Nervous System

The [[Central Nervous System]] (CNS) is the chief controlling and coordinating system of the body. It is responsible for integrating and coordinating sensory information, ordering appropriate motor actions, and serves as the seat of learning, memory, intelligence, and emotions. The CNS is fundamentally composed of two main structures: the brain and the [[Spinal Cord]]. 

> [!warning] Diagram Alert
> main divisions of the central nervous system showing the brain and spinal cord

#### The Brain (Encephalon)
The brain lies situated within the cranial cavity and is continuous with the spinal cord inferiorly through the foramen magnum. It is broadly divided into three primary developmental and anatomical regions:

*   **Forebrain (Prosencephalon):** This is the most rostral part of the brain and comprises two major subdivisions.
    *   *Cerebrum:* Forms the largest part of the brain, consisting of two cerebral hemispheres connected by a massive bundle of white matter called the corpus callosum.
    *   *[[Diencephalon]]:* The centrally placed "between brain" which includes structures such as the thalamus and hypothalamus.
*   **Midbrain (Mesencephalon):** The narrow region of the brainstem that connects the forebrain to the hindbrain. Its narrow central cavity is the cerebral aqueduct, which allows communication between the third and fourth ventricles.
*   **Hindbrain (Rhombencephalon):** Consists of three distinct structures:
    *   *Pons:* Situated on the anterior surface of the cerebellum, inferior to the midbrain and superior to the medulla oblongata.
    *   *Medulla Oblongata:* A conical structure that connects the pons superiorly to the spinal cord inferiorly.
    *   *Cerebellum:* Located posterior to the pons and medulla, primarily responsible for coordinating muscular activity.

**Table: Organization of the Brain**
| Major Division | Subdivisions |
| :--- | :--- |
| **Forebrain (Prosencephalon)** | Cerebrum, Diencephalon |
| **Midbrain (Mesencephalon)** | Midbrain (Crus cerebri, Tegmentum, Tectum) |
| **Hindbrain (Rhombencephalon)**| Pons, Medulla oblongata, Cerebellum |

#### The Spinal Cord (Spinal Medulla)
The spinal cord is the long, cylindrical lower part of the central nervous system, situated securely within the vertebral canal of the vertebral column. 

*   **Extent:** It extends from the base of the skull downward to terminate at the lower border of the first lumbar vertebra (L1) in an adult. 
*   **Segments:** The spinal cord is segmented and gives rise to 31 pairs of spinal nerves, named according to their associated vertebral regions: 8 cervical, 12 thoracic, 5 lumbar, 5 sacral, and 1 coccygeal segment.

### Cellular Architecture
The nervous tissue of the CNS contains neurons (cell bodies, dendrites, and axons) which are supported by various neuroglial cells and supplied by an abundance of blood vessels. The tissue is visually and structurally divided into grey and white matter.

*   **Grey Matter:** Consists primarily of neuronal cell bodies, neuroglial cells, and dense capillary networks. 
    *   *In the Brain:* It generally covers the outer aspect of the cerebral and cerebellar hemispheres, forming the cortex. 
    *   *In the Spinal Cord:* It is centrally located, forming an H-shaped or butterfly-shaped pillar containing the central canal, and features anterior, lateral, and posterior gray columns (horns).
*   **White Matter:** Comprises predominantly myelinated nerve fibers (axons), dendrites, and neuroglia, giving it a characteristic pale appearance.
    *   *In the Brain:* It lies deep to the outer grey matter cortex.
    *   *In the Spinal Cord:* It forms the outer covering surrounding the central grey matter and is divided into anterior, lateral, and posterior white columns or funiculi.

> [!warning] Diagram Alert
> transverse section of the spinal cord showing the h shaped gray matter and surrounding white columns

### Protective Coverings and Ventricular System
The delicate nervous tissue of the brain and spinal cord is protected by the surrounding bony structures (cranium and vertebral column) and three protective connective tissue membranes called the Meninges. 

1.  **Dura Mater (Pachymeninx):** The outermost, thickest, and toughest fibrous membrane.
2.  **Arachnoid Mater:** A delicate, cobweb-like middle layer.
3.  **Pia Mater:** The innermost, highly vascular membrane that closely adheres to the surface of the brain and spinal cord.

Further protection and nourishment are provided by the [[Cerebrospinal Fluid]] (CSF). The CSF is produced by the choroid plexuses within the continuous internal cavities of the brain, known as the ventricles. It circulates through the ventricular system and flows into the subarachnoid space (the space between the arachnoid and pia mater), where it acts as a shock-absorbing water cushion for the entire central nervous system.

> **Mnemonic:**
> To easily remember the order of the meninges surrounding the central nervous system from the innermost layer to the outermost layer, remember the word **PAD**:
> **P** - Pia mater
> **A** - Arachnoid mater
> **D** - Dura mater.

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
