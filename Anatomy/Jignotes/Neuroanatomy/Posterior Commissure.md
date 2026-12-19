---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 993
---
# Posterior Commissure

### Anatomical Location and Relations
The posterior commissure is a rounded band of white matter (commissural fibers) that crosses the midline of the brain, interconnecting specific regions of the two cerebral hemispheres.
*   **Position:** It is situated dorsal to the upper part of the cerebral aqueduct (aqueduct of Sylvius).
*   **Superior Relation:** It lies immediately inferior to the root and stalk of the [[pineal gland]].
*   **Anterior Relation:** It is located at the posterior boundary of the third ventricle, marking the transition zone between the diencephalon and the midbrain.

> [!warning] Diagram Alert
> median sagittal section of the brain highlighting the posterior commissure in relation to the third ventricle, cerebral aqueduct, and pineal gland

### Connections and Transmitted Fibers
As a commissural bundle, the posterior commissure is a critical decussation pathway for specific midbrain and diencephalic structures. It carries the following principal fibers:

| Fiber Type / Connection | Anatomical Details |
| :--- | :--- |
| **Inter-collicular Fibers** | Interconnects the right and left superior colliculi, allowing integration of visual and ocular reflexes across both hemispheres. |
| **Corticotectal Fibers** | Transmits descending motor fibers originating from the cerebral cortex to the tectum of the midbrain. |
| **Pretectal Fibers** | Carries crucial fibers from the pretectal nucleus of one side to the Edinger-Westphal nucleus of the opposite side. |

### Functional and Clinical Significance
The posterior commissure is heavily involved in reflex visual pathways and bilateral pupillary control.
*   **Consensual Light Reflex:** The nerve fibers crossing from the pretectal nucleus to the contralateral Edinger-Westphal nucleus are strictly responsible for the consensual pupillary light reflex. When light is shone into one eye, both pupils constrict simultaneously because the pretectal nucleus distributes signals bilaterally, utilizing the posterior commissure to reach the opposite side. 
*   **Clinical Correlate (Pineal Tumors):** Because of its close proximity to the pineal gland, a pinealoma (or other local expanding masses) can easily compress the posterior commissure and the underlying superior colliculi. This compression disrupts the crossing pretectal fibers, leading to a loss of the pupillary light reflex and causing deficits in conjugate vertical eye movements (upward gaze palsy).

### Mnemonic
To remember the primary functional pathway crossing the posterior commissure:
**P**osterior **C**ommissure = **P**upillary **C**rossing!
*(It transmits the pretectal fibers to the opposite Edinger-Westphal nucleus for the pupillary light reflex).*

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
