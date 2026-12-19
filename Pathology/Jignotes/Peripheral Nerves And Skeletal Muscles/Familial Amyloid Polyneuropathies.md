---
status: pending
tags: []
subject: Pathology
topic: Peripheral Nerves And Skeletal Muscles
up: 1000
---

# Familial Amyloid Polyneuropathies

### Overview and Pathogenesis
Familial amyloid polyneuropathies (FAP) belong to a group of heredofamilial [[amyloidosis]] disorders characterized by the extracellular deposition of misfolded proteins in the nervous system. 

*   **Biochemical Basis:** The condition arises due to genetic mutations that produce abnormal proteins prone to misfolding and aggregation. 
*   **Offending Protein:** In the vast majority of cases, the amyloid deposits consist of mutant transthyretin (ATTR), an abnormal variant of a normal transport protein. 
*   **Mechanism of Injury:** The mutated transthyretin becomes structurally unstable, leading to its deposition as insoluble amyloid fibrils within the extracellular spaces of the peripheral nerves and autonomic nerves. These deposits physically compress and damage nerve fibers and disrupt their blood supply (vasa nervorum), leading to progressive neuropathy.

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of Familial Amyloid Polyneuropathy from TTR gene mutation to the production of misfolded mutant Transthyretin (ATTR), leading to amyloid fibril formation and subsequent deposition in peripheral and autonomic nerves causing neuropathy.

### Sites of Involvement
The deposition of ATTR is not completely random and exhibits a predilection for specific tissues:
*   **Nervous System:** Extensive involvement of the peripheral nerves and autonomic nerves.
*   **Cardiovascular System:** The [[heart]] is also commonly involved, which can lead to life-threatening cardiac manifestations such as [[restrictive cardiomyopathy]] or conduction blocks.

### Clinical Features
The structural damage caused by the amyloid deposits manifests with significant neurological deficits:
*   **Peripheral Neuropathy:** Patients typically present with a progressive, ascending sensorimotor polyneuropathy. Symptoms often start with loss of sensation, pain, and weakness in the lower extremities.
*   **Autonomic Neuropathy:** Damage to the autonomic nerves results in severe dysautonomia, manifesting as orthostatic hypotension, gastrointestinal dysmotility (diarrhea/constipation), impotence, and neurogenic bladder.

### Morphological and Microscopic Features
**Gross Appearance:**
Affected nerves may be visibly thickened, nodular, and firm due to the extensive extracellular accumulation of amyloid.

**Microscopic Appearance:**
*   **H&E Stain:** The deposits appear as extracellular, amorphous, homogeneous, and eosinophilic (pink) hyaline material deposited within the endoneurium, perineurium, and around the walls of small blood vessels (amyloid angiopathy).
*   **Special Stains:** The diagnostic hallmark is positive staining with the Congo red stain. When the Congo red-stained tissue is viewed under a polarizing microscope, the deposits characteristically demonstrate a brilliant apple-green birefringence. This unique optical property is due to the cross-β-pleated sheet configuration of the amyloid fibrils.

### Laboratory Diagnosis
*   **Gold Standard:** The diagnosis relies heavily on a tissue biopsy of an affected organ. A sural nerve biopsy is a highly effective and widely accepted procedure to confirm the presence of amyloid in cases of familial amyloid polyneuropathies.
*   **Demonstration:** Identification of apple-green birefringence under polarizing microscopy following Congo red stain.
*   **Molecular Typing:** Proteomic analysis or immunohistochemistry is used to confirm that the amyloid is composed of ATTR.
*   **Genetic Testing:** DNA analysis to identify the specific mutation in the transthyretin gene confirms the familial nature of the disease.

### Summary Table

| Category | Specific Disease | Biochemical Type of Amyloid | Organs Commonly Involved |
| :--- | :--- | :--- | :--- |
| **Heredofamilial Amyloidosis** | Familial amyloid polyneuropathies | ATTR (Mutant transthyretin) | Peripheral nerves, autonomic nerves, heart |

> **Mnemonic:** 
> To remember the biochemical type and its target in FAP:
> **ATTR**
> **A**myloid 
> **T**ransthyretin 
> **T**argets 
> **R**oots (Nerve roots/Peripheral nerves)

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
