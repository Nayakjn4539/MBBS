---
status: pending
tags: []
subject: Physiology
topic: Cardiac Muscle
up: 138
---

# Gap Junctions

### Structure and Location of Gap Junctions
In cardiac muscle, individual muscle cells (myocytes) are mechanically, chemically, and electrically connected to one another to function as a highly coordinated pump. 

*   **Location:** Gap junctions are specialized intercellular connections located predominantly within the longitudinal portions of the [[intercalated discs]]—the specialized cell membranes that separate individual cardiac muscle cells.
*   **Molecular Composition:** They are the morphological correlate of [[electrical synapses]]. Each gap junction is composed of intercellular channels formed by the alignment of two hemichannels called connexons (one from each adjacent cell). 
*   **Protein Subunits:** Each connexon is formed by a hexameric ring of integral membrane proteins known as connexins.

> [!warning] Diagram Alert
> A detailed microscopic view of an intercalated disc between two cardiac myocytes, highlighting the specific locations of gap junctions, desmosomes, and fascia adherens.

### Components of the Intercalated Disc
The intercalated discs contain both mechanical and electrical junctions that work together to ensure the structural integrity and electrical continuity of the myocardium.

| Junction Type | Specific Structures | Primary Function |
| :--- | :--- | :--- |
| **Electrical Connections** | Gap junctions | Act as low-resistance pathways allowing the rapid diffusion of ions between cells, transmitting the [[action potential]]. |
| **Mechanical Connections** | Desmosomes and Fascia adherens | Physically bind adjacent cells together, preventing the muscle fibers from pulling apart during vigorous contraction. |

### Mechanism of Action
*   **Low-Resistance Ion Flow:** Gap junctions provide a highly permeable, low-resistance bridge between the cytoplasm of neighboring cells. 
*   **Rapid Depolarization:** When an action potential is initiated (normally by the sinoatrial node), positively charged ions flow with ease along the longitudinal axes of the cardiac muscle fibers through these channels. 
*   **Electrical Synapse:** Because the electrical impulse passes directly and almost instantaneously from cell to cell, gap junctions effectively serve as electrical synapses.

### Physiological Significance: The Functional Syncytium
The presence of abundant gap junctions is the primary reason why cardiac muscle behaves as a **functional syncytium**. 

*   **Synchronized Contraction:** Because the wave of depolarization can easily pass from cell to cell, the stimulation of a single cardiac myocyte results in the activation and contraction of the entire interconnected muscle mass. This ensures a synchronous, wave-like contraction necessary for effective blood pumping.
*   **All-or-None Phenomenon:** Because of the syncytial nature provided by gap junctions, the entire cardiac tissue obeys the All-or-none law. A threshold stimulus will cause the entire syncytium to contract as a single unit, whereas a subthreshold stimulus will yield no contraction at all.
*   **Two Separate Syncytia:** The human heart is actually divided into two distinct functional syncytia:
    1.  **Atrial syncytium**: Comprising the muscular walls of the two atria.
    2.  **Ventricular syncytium**: Comprising the muscular walls of the two ventricles.
    *   *Clinical Importance:* These two syncytia are separated by non-conducting fibrous tissue (the fibrous skeleton of the heart). Electrical impulses cannot pass directly through this tissue and must be conducted via the atrioventricular node (AV node) and bundle of His. This structural separation ensures that the atria contract a short time ahead of the ventricles, allowing optimal ventricular filling before the forceful ventricular ejection phase.

**Mnemonic:** 
To remember the role of Gap junctions, think **GAP**:
**G**oes **A**cross **P**romptly (Ions and action potentials travel rapidly across cells to create a syncytium).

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
