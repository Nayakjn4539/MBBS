---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 145
---

# Spinal Cord Histology

### General Architectural Plan
The [[Spinal Cord]] acts as the major conduit between the peripheral nervous system and the brain. In a transverse section, the spinal cord presents a highly organized structure consisting of a central core of gray matter surrounded by a peripheral coat of white matter. 

The external surface of the spinal cord is partially divided into right and left halves by two main indentations:
*   **Anterior median fissure**: A deep, wide cleft on the ventral surface that lodges the anterior spinal vessels.
*   **Posterior median sulcus**: A shallow longitudinal groove on the dorsal surface, from which a connective tissue septum extends deeply.

> [!warning] Diagram Alert
> Transverse section of the spinal cord showing butterfly-shaped gray matter, surrounding white matter columns, central canal, and spinal nerve roots

### Gray Matter
The central gray matter is arranged in an 'H' or butterfly shape. It consists of cell bodies of neurons, non-myelinated nerve fibers, and supporting [[neuroglial cells]] (astrocytes, microglia). The gray matter on each side is subdivided into distinct horns:

#### 1. Anterior Gray Horn (Ventral Horn)
*   A broad, rounded, anterior mass.
*   Contains large, multipolar motor neurons ([[alpha motor neurons]] and smaller gamma motor neurons) that innervate skeletal muscles.
*   The large motor neurons contain prominent nucleoli and abundant Nissl granules within their cytoplasm, indicating high synthetic activity.

#### 2. Posterior Gray Horn (Dorsal Horn)
*   A narrow, elongated posterior mass that extends almost to the posterolateral surface of the cord.
*   Contains primarily smaller sensory neurons that process afferent information.
*   **Important Nuclei:**
    *   **[[Substantia gelatinosa]]**: Located at the very apex of the posterior horn throughout the length of the cord; primarily involved in pain and temperature transmission.
    *   **Nucleus dorsalis (Clarke's column)**: A group of nerve cells situated at the base of the posterior horn, extending from the C8 to L3/L4 segments; associated with unconscious proprioception.

#### 3. Lateral Gray Horn
*   A small, triangular lateral projection of gray matter.
*   **Not present in all segments.** It is strictly restricted to the thoracic and upper lumbar segments (T1–L2) and the mid-sacral segments (S2–S4).
*   Contains visceral efferent (autonomic) preganglionic neurons:
    *   *T1–L2 segments*: Sympathetic preganglionic neurons.
    *   *S2–S4 segments*: Parasympathetic preganglionic neurons.

#### 4. Gray Commissure
*   A transverse band of gray matter connecting the right and left halves of the H-shape.
*   It encloses the central canal.

| Feature | Anterior Gray Horn | Posterior Gray Horn | Lateral Gray Horn |
| :--- | :--- | :--- | :--- |
| **Function** | Motor (Efferent) | Sensory (Afferent) | Autonomic (Visceral Efferent) |
| **Neuron Size** | Large, multipolar | Small | Intermediate |
| **Presence** | Throughout the spinal cord | Throughout the spinal cord | T1-L2 and S2-S4 only |
| **Key Structures** | Alpha motor neurons | Substantia gelatinosa, Nucleus dorsalis | Sympathetic & Parasympathetic neurons |

### Central Canal
*   Situated in the center of the gray commissure.
*   Superiorly, it communicates with the [[fourth ventricle]] of the brain.
*   **Histology**: The canal is lined by ependyma, which consists of a ciliated simple columnar epithelium. 

### White Matter
The peripheral white matter surrounds the gray matter core. 
*   **Composition**: It is made up primarily of myelinated nerve fibers (axons) ascending and descending in tracts, along with neuroglial cells (mostly oligodendrocytes generating myelin).
*   **H&E Appearance**: Because the lipid-rich [[myelin sheath]] is washed out and dissolved during routine tissue processing, the axons appear to be surrounded by clear, empty spaces or vacuoles.
*   **Subdivisions**: The gray horns and the surface sulci/fissures divide the white matter of each half into three funiculi or columns:
    1.  **Anterior white column**: Between the anterior median fissure and the anterior nerve roots.
    2.  **Lateral white column**: Between the anterior and posterior nerve roots.
    3.  **Posterior white column**: Between the posterior nerve roots and the posterior median septum.

### Meninges
The spinal cord is protected by three connective tissue investments known as meninges:
1.  **Pia mater**: The innermost, highly vascular layer that intimately follows the contours of the spinal cord. It forms lateral, tooth-like extensions called the **ligamentum denticulatum** that anchor the spinal cord to the dura mater within the subarachnoid space.
2.  **Arachnoid mater**: The middle, delicate, web-like layer. The space beneath it, the subarachnoid space, contains cerebrospinal fluid.
3.  **Dura mater**: The outermost, thick, tough, fibrous membrane.

> **Mnemonic for Roots/Horns:** 
> **SAME DAVE**
> **S**ensory = **A**fferent | **M**otor = **E**fferent
> **D**orsal = **A**fferent | **V**entral = **E**fferent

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
