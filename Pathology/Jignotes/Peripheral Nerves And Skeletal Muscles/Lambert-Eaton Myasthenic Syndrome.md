---
status: pending
tags: []
subject: Pathology
topic: Peripheral Nerves And Skeletal Muscles
up: 1002
---

# Lambert-Eaton Myasthenic Syndrome

### Definition and Overview
Lambert-Eaton Myasthenic Syndrome is a rare autoimmune disorder of the neuromuscular junction characterized by muscle weakness of the limbs. It classically develops as a [[paraneoplastic syndrome]].

### Etiology and Associations
*   **Primary Association:** Most commonly arises secondary to a malignancy, specifically small cell carcinoma of the [[lung]].
*   **Mechanism of Association:** The underlying tumor cells express antigens that mimic normal neural proteins, triggering an immune response that cross-reacts with the structures at the neuromuscular junction.

### Pathogenesis
1.  **Autoantibody Production:** The immune system produces autoantibodies directed against presynaptic voltage-gated calcium channels at the neuromuscular junction.
2.  **Impaired Calcium Influx:** Blockade of these channels prevents the normal influx of [[calcium]] into the presynaptic nerve terminal during an [[action potential]].
3.  **Decreased Neurotransmitter Release:** Since presynaptic calcium is required for the exocytosis of synaptic vesicles, there is a markedly impaired release of [[acetylcholine]] into the [[synaptic cleft]].
4.  **Muscle Weakness:** The reduced acetylcholine release leads to insufficient stimulation of the muscle fiber, resulting in clinical weakness.

> [!warning] Diagram Alert
> schematic representation of the neuromuscular junction comparing normal acetylcholine release with impaired release due to blocked presynaptic voltage-gated calcium channels in lambert-eaton syndrome

### Clinical Features
*   **Pattern of Weakness:** Patients primarily present with proximal muscle weakness.
*   **Improvement with Activity:** A hallmark clinical feature is that muscle weakness *improves* with repeated use or exertion (as repeated nerve stimulation eventually forces enough calcium into the terminal to facilitate acetylcholine release).
*   **Ocular Sparing:** The [[extraocular muscles]] and the eyes are usually spared, which is a critical differentiating factor from other neuromuscular disorders.

### Diagnosis and Management
*   **Pharmacologic Response:** Symptoms do *not* improve significantly with the administration of anticholinesterase agents.
*   **Primary Treatment:** The syndrome typically resolves with the successful identification and surgical resection or targeted treatment of the underlying [[Molecualr Basis of Cancer|cancer]].

### Comparison Table: Lambert-Eaton Myasthenic Syndrome vs. [[Myasthenia Gravis]]

| Feature | Lambert-Eaton Myasthenic Syndrome | Myasthenia Gravis |
| :--- | :--- | :--- |
| **Target of Antibodies** | Presynaptic voltage-gated calcium channels | Postsynaptic [[acetylcholine receptors]] |
| **Associated Condition** | Small cell carcinoma of the lung | [[Thymoma]] or [[thymic hyperplasia]] |
| **Effect of Muscle Use** | Weakness *improves* with use | Weakness *worsens* with use |
| **Ocular Involvement** | Eyes usually spared | [[Ptosis]] and [[diplopia]] commonly present |
| **Response to Anticholinesterase** | Poor or no improvement | Significant improvement |

### Mnemonic
To easily recall the core concepts of the disease, remember **LAMBERT**:
*   **L** - [[Cancer Epidemiology\|Lung cancer]] association (Small cell carcinoma)
*   **A** - Autoantibodies against presynaptic calcium channels
*   **M** - Muscle weakness (proximal)
*   **B** - **B**etter with use (strength improves with exertion)
*   **E** - **E**yes are usually spared
*   **R** - **R**esection of the underlying tumor resolves symptoms
*   **T** - **T**reatment with anticholinesterase agents is ineffective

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
