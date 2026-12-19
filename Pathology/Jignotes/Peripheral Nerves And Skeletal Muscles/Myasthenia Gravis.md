---
status: pending
tags: []
subject: Pathology
topic: Peripheral Nerves And Skeletal Muscles
up: 1001
---

# Myasthenia Gravis

### Definition and Overview
Myasthenia gravis is an acquired autoimmune disease affecting the neuromuscular junction of skeletal muscles. It is characterized by an immunological blockade and destruction of [[acetylcholine receptors]] (AChRs), leading to progressive muscle weakness. It serves as a classic example of a [[Type II hypersensitivity reaction]].

### Aetiopathogenesis
The core pathological defect in myasthenia gravis lies in the transmission of the action potential across the motor end plate.

*   **Normal Neuromuscular Transmission:** Normally, [[acetylcholine]] is synthesized in the motor nerve terminal, stored in vesicles, and released spontaneously or upon stimulation. It crosses the [[synaptic cleft]] to combine with AChRs, initiating an action potential that triggers [[Mechanism of Skeletal Muscle Contraction|muscle contraction]].
*   **Pathological Defect in Myasthenia Gravis:**
    *   The patient forms autoantibodies directed against the postsynaptic acetylcholine receptors.
    *   These anti-AChR antibodies bind to the receptors, impairing neuromuscular transmission.
    *   The antibody binding accelerates the degradation of the AChRs, a process heavily aided by local complement activation.
    *   Consequently, there is a severe reduction in the number of functional AChRs available at the postsynaptic muscle membrane.

> [!warning] Diagram Alert
> structural differences of the neuromuscular junction showing normal anatomy versus myasthenia gravis with flattened postsynaptic folds and widened synaptic space

### Morphological Changes at the Neuromuscular Junction
The ultrastructural changes visible under electron microscopy are highly characteristic:

| Feature | Normal Neuromuscular Junction | Neuromuscular Junction in Myasthenia Gravis |
| :--- | :--- | :--- |
| **Postsynaptic Folds** | Complex, deep, and numerous | Flattened and simplified |
| **Synaptic Space** | Normal width | Widened |
| **Nerve Terminal** | Normal size and vesicle content | Normal (unaffected by the disease) |
| **AChRs Count** | Normal density | Markedly reduced |

### Histopathology of Skeletal Muscle
*   Routine histopathology of the affected muscle is typically not diagnostic in the early stages.
*   In advanced or late-stage disease, Type II fibre atrophy may be observed microscopically.

### Associations and Risk Factors
*   **Thymic Pathology:** Highly associated with abnormalities of the thymus gland. Patients frequently exhibit [[thymic hyperplasia]] or a benign [[thymoma]]. In fact, myasthenia gravis can present as a [[paraneoplastic syndrome]] secondary to a thymoma.
*   **Genetic Predisposition:** Strongly associated with certain HLA antigens.

### Clinical Features
*   **Pattern of Weakness:** The hallmark of the disease is muscle weakness that typically *worsens with repetitive use* and *improves with rest*.
*   **Ocular Manifestations:** The disease classically and most commonly involves the extraocular muscles initially, presenting with:
    *   **[[Ptosis]]** (drooping of the eyelids)
    *   **[[Diplopia]]** (double vision)

> **Mnemonic: "WEAK"** (For clinical presentation and pathology of Myasthenia Gravis)
> **W**orsens with use (improves with rest)
> **E**ye involvement (Ptosis and Diplopia)
> **A**utoantibodies against Acetylcholine receptors
> **K**iller Thymoma / Thymic hyperplasia association

### Diagnosis and Investigations
*   **Serology:** Detection of antiacetylcholine receptor antibodies in the patient's serum.
*   **Pharmacological Testing:** Symptoms markedly improve following the administration of anticholinesterase agents (e.g., edrophonium/Tensilon test).

### Treatment Modalities
The management is multi-pronged, aiming to increase synaptic acetylcholine and suppress the autoimmune response:
1.  **Anticholinesterase drugs:** To inhibit the breakdown of acetylcholine, thereby increasing its concentration and duration of action in the synaptic cleft.
2.  **Thymectomy:** Surgical removal of the thymus gland, which often dramatically improves symptoms, especially if a thymoma is present.
3.  **[[Immunosuppression]]:** Drugs to blunt the autoimmune production of antibodies.
4.  **Plasmapheresis:** To mechanically filter and remove the pathogenic autoantibodies from the patient's blood.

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
