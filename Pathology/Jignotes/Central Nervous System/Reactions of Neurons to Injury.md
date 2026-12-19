---
status: pending
tags: []
subject: Pathology
topic: Central Nervous System
up: 1021
---

# Reactions of Neurons to Injury

Neurons are highly specialized cells of the central nervous system that are incapable of dividing after the first few weeks of birth. Because of this, brain damage involving neurons is completely irreversible. Neurons respond to injury in a variety of ways depending upon the specific etiologic agent and the underlying pathologic processes. 

### 1. Vulnerability to Hypoxia and Ischaemia
Neurons are the most vulnerable cells in the brain to the damaging effects of ischaemia-hypoxia. Specific cell types, such as the Purkinje cells of the cerebellum and pyramidal cells, are particularly prone to ischemic damage. The undue vulnerability of neurons to hypoxia is explained by several critical factors:
*   Variations in cerebral circulatory blood flow.
*   The presence of acidic excitatory neurotransmitters, known as excitotoxins.
*   Excessive metabolic requirements of neurons to sustain continuous aerobic metabolism.
*   Increased sensitivity of neurons to [[Lactic Acid Formation|lactic acid]] accumulation.

**Mnemonic for Neuronal Vulnerability to Hypoxia: "MEAL"**
*   **M** – **Metabolic** requirement is excessive.
*   **E** – **Excitotoxins** (acidic excitatory neurotransmitters) cause targeted damage.
*   **A** – **Arterial** / cerebral circulatory blood flow variations.
*   **L** – **Lactic acid** sensitivity is drastically increased.

### 2. Acute Neuronal Injury (The "Red Neuron")
When subjected to acute ischaemic brain damage or global ischemia, neurons undergo specific early morphologic changes before progressing to liquefactive necrosis.
*   **Timeline:** These hallmark changes become microscopically noticeable if ischemia is prolonged for 12 to 24 hours.
*   **Morphological Features:** The cytoplasm of the affected neurons becomes intensely eosinophilic (staining bright pink or red), which is why they are commonly referred to as **red neurons**. The nucleus simultaneously becomes small and pyknotic (displaying severe chromatin condensation). 
*   **Outcome:** This early eosinophilic change indicates irreversible injury, leading to cell death. Dead and dying nerve cells are subsequently replaced by gliosis.

### 3. Neuronophagia
When neurons undergo selective hypoxic damage or necrosis, the body must clear the cellular debris.
*   Foci of necrosis are surrounded by mobile microglial cells (the nervous system counterpart of the monocyte-macrophage system).
*   These microglial cells perform phagocytosis of the damaged and necrosed neurons, a process specifically termed **neuronophagia**.
*   During this process, the microglial cells may assume the shape and phagocytic function of macrophages, becoming distended with fatty material and forming what are known as gitter cells.

> [!warning] Diagram Alert
> flowchart showing the sequence of acute ischemic injury leading to the formation of red neurons, subsequent microglial activation, and terminal neuronophagia

### 4. Intraneuronal Storage
In various metabolic and genetic disorders, particularly [[lysosomal storage diseases]], neurons undergo distinct morphological changes due to the pathological accumulation of unmetabolized substances.
*   **[[Tay-Sachs disease]]:** Characterized by the deficiency of hexosaminidase A, leading to the accumulation of GM2 ganglioside. Histologically, the neurons are ballooned with cytoplasmic vacuoles representing markedly distended lysosomes. 
*   **[[Niemann-Pick disease]]:** Neurons also show vacuolation and ballooning, and some lysosomes in the neurons are replaced by lamellated structures known as zebra bodies.
*   **Consequence:** Over time, this progressive ballooning and vacuolation leads to cell death, proliferation of microglia, and an overall loss of brain substance.

### 5. Subcellular Degenerative Changes
Neurons can undergo chronic intracellular degenerative changes, typically seen in neurodegenerative conditions like [[Alzheimer's disease]].
*   **Neurofibrillary tangles:** A filamentous collection of neurofilaments and neurotubules composed of hyperphosphorylated tau protein within the cytoplasm of neurons.
*   **Granulovacuolar degeneration:** The presence of multiple, small intraneuronal cytoplasmic vacuoles, some of which contain dark, dense granules known as Hirano bodies.

### 6. Central Chromatolysis and Axonal Degeneration
*   **Central chromatolysis:** A specific morphologic reaction of the neuronal cell body following damage to its axon, characterized by the dispersion of Nissl substance.
*   **Axonal degeneration:** Transection or severe damage to the axon results in secondary Wallerian degeneration and eventual atrophy of the associated neurons.

### Summary Table: Types of Neuronal Reactions

| **Type of Reaction** | **Characteristic Microscopic Feature** | **Associated Condition / Cause** |
| :--- | :--- | :--- |
| **Red neurons** | Intensely eosinophilic cytoplasm, small pyknotic nucleus | Acute ischaemic brain damage / Hypoxia |
| **Neuronophagia** | Phagocytosis of dead neurons by activated microglial cells | Irreversible neuronal necrosis |
| **Ballooning & Vacuolation** | Distended lysosomes filled with lipids/gangliosides | Tay-Sachs disease, Niemann-Pick disease |
| **Neurofibrillary tangles** | Intracellular aggregates of hyperphosphorylated tau | Alzheimer's disease |
| **Granulovacuolar degeneration** | Intraneuronal vacuoles containing Hirano bodies | Alzheimer's disease |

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
