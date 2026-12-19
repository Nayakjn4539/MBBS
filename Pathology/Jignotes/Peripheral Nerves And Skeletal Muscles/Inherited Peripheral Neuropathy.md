---
status: pending
tags: []
subject: Pathology
topic: Peripheral Nerves And Skeletal Muscles
up: 998
---

# Inherited Peripheral Neuropathy

### Pathologic Reactions in Peripheral Neuropathies

Peripheral neuropathy refers to disorders of the peripheral nerves arising from various etiologies, including inherited genetic mutations. The structural and functional impairment of the nerves fundamentally occurs through distinct pathologic reactions.

*   **Axonal degeneration (Axonopathy):** The primary injury affects the axon, leading to secondary breakdown of the myelin sheath.
*   **Segmental demyelination (Demyelinating polyneuropathy):** The primary injury targets the [[Leprosy|Schwann cells]] or the myelin sheath, leaving the underlying axon relatively intact.
*   **Hypertrophic neuropathy:** Recurrent episodes of demyelination and subsequent remyelination cause the proliferation of Schwann cells around the axons. This produces a characteristic microscopic appearance known as **onion bulbs**. 

> [!warning] Diagram Alert
> Flowchart demonstrating the pathologic reactions of peripheral nerves including axonal degeneration and segmental demyelination leading to onion bulb formation

### Major Types of Inherited Peripheral Neuropathies

While many peripheral neuropathies are acquired, several notable conditions are inherited as genetic defects that cause metabolic or structural damage to the nerves.

#### 1. Familial Amyloidotic Polyneuropathies (FAP)
This is a group of [[heredofamilial amyloidosis]] disorders characterized by the abnormal deposition of misfolded proteins in nervous tissue.
*   **Pathogenesis:** The disease is driven by the tissue deposition of mutant transthyretin (ATTR).
*   **Target Tissues:** The amyloid deposits have a strong predilection for peripheral nerves and autonomic nerves.
*   **Clinical Presentation:** Manifests as progressive sensorimotor and autonomic neuropathy, often alongside cardiac involvement.

#### 2. Leucodystrophies (Dysmyelinating Diseases)
These are hereditary metabolic diseases caused by specific enzyme deficiencies required for the synthesis, formation, and maintenance of [[Signal Transmission in Myelinated Fibers|myelin]].
*   **Pathology:** They are characterized by diffuse demyelination and gliosis.
*   **Examples:** Important variants include metachromatic leucodystrophy, sudanophilic leucodystrophy, adrenoleucodystrophy, and globoid cell leucodystrophy (also known as Krabbe's disease). 

#### 3. Hepatic Porphyrias
[[Porphyrias]] are disorders of heme biosynthesis. The hepatic porphyrias are particularly known to cause significant neurological dysfunction.
*   **Inheritance:** Most acute forms are inherited in an autosomal dominant pattern.
*   **Neurological Impact:** They primarily affect the [[Examination of the Newborn#Nervous System|nervous system]], resulting in acute neurovisceral attacks.
*   **Subtypes:** Important examples include [[acute intermittent porphyria]] (AIP), variegate porphyria, and hereditary coproporphyria.

### Summary of Inherited Conditions Affecting Peripheral Nerves

| Disease Category | Key Defect/Pathogenesis | Key Morphologic or Clinical Feature |
| :--- | :--- | :--- |
| **Familial amyloidotic polyneuropathy** | Deposition of mutant transthyretin (ATTR) | Amyloid deposits in peripheral and autonomic nerves |
| **Leucodystrophies** | Specific enzyme deficiencies impairing myelin maintenance | Diffuse demyelination; examples include Krabbe's disease |
| **Hepatic porphyrias** | Defects in heme biosynthesis leading to toxic precursor buildup | Acute neurovisceral attacks |

> **Mnemonic to remember inherited etiologies of peripheral nerve damage: PAL**
> *   **P** - Porphyrias (Hepatic types causing neurovisceral attacks)
> *   **A** - Amyloidotic polyneuropathies (Familial ATTR deposition)
> *   **L** - Leucodystrophies (Dysmyelinating diseases)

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
