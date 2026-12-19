---
status: pending
tags: []
subject: Biochemistry
topic: Cytoskeleton
up: 38
---

# Microtubules

### Structure and Composition

Microtubules are a primary component of the cytoskeleton, existing as long, hollow, unbranched cylindrical tubes with an average outer diameter of approximately 25 nm. 

*   **Subunits:** They are polymers formed by the self-assembly of tubulin dimers, which consist of two closely related polypeptides: alpha-tubulin and beta-tubulin (each having a molecular mass of ≈50 kDa).
*   **Protofilaments:** The tubulin dimers assemble head-to-tail to form linear structures called protofilaments. Typically, 13 longitudinally arranged protofilaments associate in parallel to form the cylindrical sheet that rolls into the microtubule tube.
*   **Energy Requirement:** The assembly and polymerization of tubulin dimers strictly require the binding and hydrolysis of GTP. 
*   **Dynamic Nature:** They continuously undergo assembly and disassembly, a process critical for cell motility and [[Cell life cycle|cell division]].

> [!warning] Diagram Alert
> diagram showing the structure of a microtubule consisting of alpha and beta tubulin dimers forming 13 protofilaments in a cylindrical arrangement, and its assembly from the microtubule-organizing center

### Assembly and Nucleation

*   **Microtubule-Organizing Center (MTOC):** The growth of new microtubules is nucleated at the MTOC, which is typically located around a pair of centrioles in the centrosome.
*   **Gamma-Tubulin:** A third species of tubulin, gamma-tubulin, is highly concentrated in the MTOC and plays a critical role in nucleating and initiating the assembly of the protofilaments.

### Microtubule-Associated Proteins (MAPs) and Motor Proteins

Microtubules do not function alone; they interact with various accessory proteins to stabilize their structure and generate mechanical force.

| Protein Type | Examples | Function |
| :--- | :--- | :--- |
| **Stabilizing Proteins** | Microtubule-associated proteins (MAPs), Tau protein | Bind to microtubules to stabilize their assembly and prevent disassembly. |
| **Anterograde Motor Proteins** | Kinesin | An ATPase that acts as a molecular motor to move intracellular cargo (vesicles, organelles) along the microtubule away from the cell center towards the (+) end. |
| **Retrograde Motor Proteins** | Dynein | An ATPase that moves cargo towards the cell center (-) end. Also responsible for the bending movement of cilia and [[flagella]]. |

*Mnemonic to remember motor protein direction:*
**K**inesin **K**arries outward (Anterograde/Axonal flow)
**D**ynein **D**rags inward (Retrograde)

### Biological Functions

*   **Cellular Architecture:** Provide structural stability and rigidity to the cell, preventing structures like [[endoplasmic reticulum]] tubules from collapsing. 
*   **Cell Division:** Essential for the formation and function of the mitotic spindle, which is responsible for accurate chromosome segregation during mitosis.
*   **Intracellular Transport:** Act as a "track" for the targeted movement of endocytic vesicles, [[Microtubules|exocytic vesicles]], and secretory granules.
*   **Neuronal Function:** Major structural components of axons and dendrites, maintaining their structure and facilitating axoplasmic flow (transport of neurotransmitters and organelles).
*   **Cell Motility:** Form the core structural and functional apparatus (the axoneme) of cilia and flagella, energizing cell propulsion and fluid movement across epithelial surfaces.

### Clinical and Pharmacological Correlates

#### 1. Neurodegenerative Diseases
*   **[[Alzheimer's disease]]:** Characterized by the abnormal hyperphosphorylation and aggregation of the Tau protein. The abnormal Tau protein becomes insoluble, forms neurofibrillary tangles, and can no longer stabilize microtubules. This leads to microtubule degradation, disrupting [[axonal transport]] and causing neuronal death.

#### 2. Ciliary Dysfunction
*   **Kartagener's syndrome:** A genetic disorder resulting in the absence of dynein arms in the cilia and flagella. This leads to immotile cilia, causing male infertility (immotile sperm) and chronic respiratory infections (inability to clear mucus from the respiratory tract).

#### 3. Pharmacological Inhibitors (Anti-cancer Drugs)
Certain drugs target the dynamic assembly/disassembly of microtubules to arrest cells in mitosis, thereby acting as anti-neoplastic (anti-cancer) agents.
*   **[[Vinca alkaloids]]** (e.g., [[vincristine]], [[vinblastine]]): Bind to tubulin and inhibit the assembly of microtubules, thereby preventing the formation of the mitotic spindle.
*   **Colchicine:** Inhibits microtubule polymerization and impairs leukocyte mobility and phagocytosis (used in the treatment of acute gout).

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
