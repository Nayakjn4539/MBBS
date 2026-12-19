---
status: pending
tags: []
subject: Pathology
topic: Central Nervous System
up: 1075
---

# Paraneoplastic Syndromes - CNS

### Paraneoplastic Syndromes of the Nervous System

[[Hepatocellular Carcinoma#Paraneoplastic Syndromes|Paraneoplastic syndromes]] are symptom complexes occurring in individuals with [[Molecualr Basis of Cancer|cancer]] that cannot be explained by direct tumor spread, local tissue invasion, distant [[metastasis]], or the release of hormones indigenous to the tumor's cell of origin. When these syndromes affect the central nervous system and [[peripheral nervous system]], they are broadly categorized as neuromyopathic paraneoplastic syndromes. 

They are of critical clinical importance because they may be the earliest or sole manifestation of an occult neoplasm.

#### Pathogenesis
The exact mechanism is complex, but it is primarily an immune-mediated process:
1. **Ectopic Antigen Expression:** Tumor cells ectopically express antigens that are normally restricted to the [[Examination of the Newborn#Nervous System|nervous system]] or neuromuscular system.
2. **Immune System Activation:** The immune system recognizes these ectopically expressed antigens as foreign.
3. **Cross-Reactivity (Molecular Mimicry):** An immunologic attack is mounted, involving T-cell responses and the production of autoantibodies. These immune mediators cross-react with normal neuronal or muscular antigens, leading to severe tissue damage in the central nervous system, peripheral nerves, or neuromuscular junction.

> [!warning] Diagram Alert
> flowchart illustrating the pathogenesis of paraneoplastic neuromyopathic syndromes showing a tumor cell expressing an ectopic neuronal antigen leading to cross-reactive autoantibodies attacking normal nervous system tissue

#### Major CNS and Neuromuscular Manifestations

The neuromyopathic paraneoplastic syndromes take diverse forms depending on the specific autoantibodies produced and the neural structures targeted. 

*   **[[Arboviral Encephalitis|Encephalitis]]:** Can present as limbic encephalitis, characterized by subacute onset of memory loss, confusion, and psychiatric disturbances.
*   **Cortical cerebellar degeneration:** Involves an autoimmune destruction of Purkinje cells in the [[cerebellum]], leading to severe ataxia, dysarthria, and nystagmus.
*   **[[Peripheral neuropathies]]:** Manifests as sensory, motor, or sensorimotor deficits.
*   **Polymyopathy:** A diffuse inflammatory muscle disease that closely resembles [[polymyositis]].

#### Paraneoplastic Syndromes of the Neuromuscular Junction

Two of the most heavily tested and clinically significant paraneoplastic syndromes involve the neuromuscular junction. They must be carefully differentiated from one another.

| Feature | [[Lambert-Eaton myasthenic syndrome]] | [[Myasthenia gravis]] |
| :--- | :--- | :--- |
| **Pathophysiology** | Autoantibodies against presynaptic calcium channels | Autoantibodies against postsynaptic [[acetylcholine receptors]] |
| **Mechanism** | Impaired release of [[acetylcholine]] from the presynaptic terminal | Accelerated degradation and blockade of acetylcholine receptors |
| **Associated Malignancy** | Highly associated with [[Small Cell carcinoma lung#Small Cell Carcinoma of the Lung\|small cell carcinoma of the lung]] | Highly associated with [[thymoma]] or [[thymic hyperplasia]] |
| **Clinical Presentation** | Proximal muscle weakness that **improves** with use (repeated firing builds up calcium) | Muscle weakness that **worsens** with use; eyes (ptosis/diplopia) are commonly involved |
| **Response to Anticholinesterase** | Agents do not significantly improve symptoms | Agents (e.g., pyridostigmine) improve symptoms |
| **Resolution** | Resolves with resection/treatment of the underlying cancer | Resolves/improves with thymectomy or immunosuppression |

> **Mnemonic for Lambert-Eaton Syndrome:**
> **LAMP**
> **L**ung cancer (small cell carcinoma of the lung)
> **A**ntibodies against calcium channels
> **M**uscle weakness that *improves* with use
> **P**resynaptic junction involvement

#### Clinical Management Principles
*   **Identify the Underlying Malignancy:** Because these syndromes are often the first sign of a tumor, extensive screening (imaging, [[Mucinous tumours of ovary#Tumor Markers|tumor markers]]) is required.
*   **Treat the Primary Tumor:** Resection, chemotherapy, or radiation therapy of the underlying cancer frequently leads to the resolution of the [[paraneoplastic syndrome]].
*   **Immunosuppression:** In some cases, therapies targeting the abnormal immune response (e.g., steroids, plasmapheresis, IVIG) may be utilized to manage severe neurologic deficits.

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
