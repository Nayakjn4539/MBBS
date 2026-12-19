---
status: pending
tags: []
subject: Pathology
topic: Central Nervous System
up: 1023
---

# Reactions of Glial Cells to Injury

### Reactions of Glial Cells to Injury in the Central Nervous System

**Overview of Glial Responses**
Neuroglia (glial cells) provide a supportive matrix and metabolic maintenance for neurons. Unlike neurons, which are generally incapable of division after early infancy, glial cells can proliferate and respond dynamically to various forms of injury such as [[Acute Limb ischemia|ischemia]], infection, trauma, or demyelination. Glial cells are broadly divided into macroglia (astrocytes, oligodendrocytes, and ependymal cells of neuroectodermal origin) and microglia (of mesenchymal origin).

### 1. Reactions of Astrocytes to Injury
Astrocytes are star-shaped cells with fine branching processes that act as the primary support cells of the brain and spinal cord. They are the principal cells responsible for repair and scar formation in the Central Nervous System.

*   **Gliosis (Reactive Astrocytosis):**
    *   This is the most important and common histopathologic indicator of CNS injury.
    *   In response to damage, astrocytes undergo both hypertrophy (increase in size) and hyperplasia (increase in number).
    *   They proliferate to fill the tissue defect created by neuronal death, forming a dense web of processes known as a glial scar.
    *   Unlike fibroblasts in the rest of the body, astrocytes do not produce significant collagen; the "scar" is formed almost entirely by dense networks of glial processes (fibrillary gliosis).
*   **Morphologic Variants of Reactive Astrocytes:**
    *   **Gemistocytes (Gemistocytic Astrocytes):** During acute injury, astrocytes become markedly swollen, featuring abundant, brightly eosinophilic (pink) cytoplasm and an eccentric nucleus.
    *   **Rosenthal Fibres:** Thick, elongated, intensely eosinophilic, corkscrew-shaped structures found within astrocytic processes. They are typically seen in long-standing gliosis and certain benign tumors like [[Pilocytic astrocytoma]].
    *   **Alzheimer Type II Astrocytes:** Characterized by an enlarged, pale, empty-appearing nucleus and glycogen accumulation in the cytoplasm. These are prominently seen in patients with Hepatic encephalopathy and Wilson disease.

### 2. Reactions of Microglia to Injury
Microglial cells are the resident macrophages of the CNS and belong to the monocyte-macrophage system. Normally, they are small, inconspicuous cells with bean-shaped nuclei and tiny, highly branched processes.

*   **Activation and Phagocytosis:**
    *   Upon injury (e.g., Cerebral infarction, hemorrhage, or infection), resting microglia become activated, enlarge, and transform into amoeboid shapes to perform active phagocytosis.
*   **Key Pathologic Manifestations:**
    *   **Gitter cells (Glitter cells):** When microglia phagocytose lipid-rich necrotic debris (specifically the breakdown products of myelin), they become enlarged, foamy, lipid-laden macrophages. These are classically seen clearing debris in the late stages of a Cerebral infarction (liquefactive necrosis) and in active [[Multiple Sclerosis]] plaques.
    *   **Rod cells:** In response to certain chronic infections, classically [[Neurosyphilis]] and viral encephalitis, microglial nuclei become elongated and cigar-shaped.
    *   **Neuronophagia:** The specific process where activated microglial cells surround and phagocytose a dying or dead neuron.
    *   **Microglial nodules:** Small aggregates of proliferating microglial cells commonly seen surrounding necrotic tissue in viral encephalitides.

> [!warning] Diagram Alert
> Flowchart showing the transformation of resting microglia into active amoeboid Gitter cells and their role in neuronophagia following an ischemic brain injury

### 3. Reactions of Oligodendrocytes to Injury
Oligodendrocytes are responsible for producing and maintaining the myelin sheath around axons in the CNS.

*   **Limited Regenerative Capacity:** Unlike peripheral Schwann cells, oligodendrocytes have a very limited capacity to regenerate and remyelinate axons after an injury.
*   **Demyelination:** In primary demyelinating diseases like Multiple Sclerosis, oligodendrocytes are selectively targeted and destroyed by autoimmune mechanisms, leading to characteristic demyelinated plaques and bare, non-functional axons.
*   **Viral Inclusions:** In [[Progressive Multifocal Leukoencephalopathy]] (PML) caused by the JC virus, oligodendrocytes are directly infected. This leads to enlarged nuclei packed with glassy, amphophilic viral inclusions, followed by cell death and patchy demyelination.

### 4. Reactions of Ependymal Cells to Injury
Ependymal cells are cuboidal-to-columnar ciliated cells that line the ventricles and the central canal of the spinal cord, assisting in the circulation of cerebrospinal fluid (CSF).

*   **Ependymal Granulations:** Following severe inflammation of the ventricular lining (e.g., Ventriculitis), ependymal cells can be destroyed. They do not effectively regenerate; instead, the underlying subependymal astrocytes proliferate to fill the gaps. This forms small, raised, irregular nodules on the ventricular surface known as ependymal granulations.
*   **Viral Infections:** Ependymal cells can harbor viral inclusions. A classic example is the large "owl's eye" intranuclear inclusions seen in Cytomegalovirus encephalitis.

---

### Mnemonic to Remember Glial Cell Functions & Reactions
**"A-M-O-E-ba"** in the Brain!
*   **A** - Astrocytes: **A**natomical support & **A**strocytosis (Scarring/Gliosis).
*   **M** - Microglia: **M**acrophages, **M**unching debris (Neuronophagia & Gitter cells).
*   **O** - Oligodendrocytes: **O**utfitting axons (Myelination).
*   **E** - Ependymal cells: **E**nclosing ventricles (CSF flow & Ependymal granulations).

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
