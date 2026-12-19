---
status: pending
tags: []
subject: Pathology
topic: Central Nervous System
up: 1030
---

# Hydromyelia

*Please note: The sources provided do not contain any relevant information regarding Hydromyelia. This response includes information from outside of the given sources, and you may want to independently verify that information.*

### Definition and Core Concept
Hydromyelia is an abnormal, pathological dilatation of the central canal of the spinal cord. This expanded space becomes inappropriately filled with [[cerebrospinal fluid]] (CSF). 
*   **Key Histological Feature**: The dilated cavity remains lined by intact ependymal cells.
*   **Distinction**: It differs from [[Syringomyelia]], which is a cystic cavity (syrinx) that forms *outside* the central canal and is lined by reactive astrocytes (gliosis) rather than ependyma. However, because they often coexist and present similarly, the umbrella term Syringohydromyelia is frequently used in clinical practice.

> [!warning] Diagram Alert
> Cross-section of the spinal cord comparing the centrally dilated ependyma-lined canal in Hydromyelia versus a paracentral glial-lined syrinx in Syringomyelia

### Etiology and Pathogenesis
The core pathophysiology involves a disruption of normal CSF flow dynamics. The condition is most often congenital but can be acquired.

1.  **Obstruction of CSF Outflow**: The primary mechanism typically involves a blockage at the foramen magnum or within the ventricular system.
2.  **Pulsatile Pressure (Water-Hammer Effect)**: Normal arterial pulsations of the choroid plexus generate pressure waves in the CSF. When outflow is blocked, this pulsatile force is directed downward into the central canal.
3.  **Dilatation**: The continuous pressure forces the central canal to balloon outward, compressing surrounding neural tissue.

#### Common Associations
*   **Chiari Malformations**: Specifically Chiari Type I malformation (downward displacement of cerebellar tonsils) and Chiari Type II malformation (often associated with myelomeningocele).
*   **[[Congenital malformations in CNS#Dandy-Walker Malformation|Dandy-Walker Malformation]]**: Hypoplasia of the cerebellar vermis with cystic dilatation of the fourth ventricle.
*   **[[Neural Tube Defects]]**: Such as spina bifida or tethered cord syndrome.
*   **Acquired Causes**: Secondary to [[hydrocephalus]], spinal cord tumors (e.g., [[ependymoma]], hemangioblastoma), severe meningitis, or spinal trauma.

### Morphological Features
*   **Gross Appearance**: The spinal cord may appear visibly swollen, widened, or fluctuant. Upon transverse sectioning, a central cystic space filled with clear fluid is observed.
*   **Microscopic Appearance**: The dilated cavity is centrally located and entirely circumscribed by ependymal cells. Chronic expansion leads to the progressive compression and thinning of the adjacent gray matter and white matter tracts.

### Clinical Manifestations
Many patients are entirely asymptomatic, with the condition identified incidentally on an MRI scan. When symptomatic, the clinical presentation is dictated by the anatomic structures compressed by the expanding canal:

| Compressed Structure | Neurological Deficit | Clinical Presentation |
| :--- | :--- | :--- |
| **Anterior White Commissure** | Interruption of decussating spinothalamic tract fibers | **Dissociated sensory loss**: Loss of pain and temperature sensation with preserved fine touch and proprioception. Classically appears in a "cape-like" distribution over the shoulders, arms, and upper back. |
| **Anterior Horn** | Destruction of [[lower motor neurons]] | Flaccid weakness, muscle atrophy, and fasciculations in the hands and upper extremities. |
| **[[Lateral Corticospinal Tract]]** | Destruction of [[upper motor neurons]] (seen in late, expansive stages) | Spastic paraparesis, hyperreflexia, and a positive Babinski sign in the lower extremities. |

#### Mnemonic to remember the presentation:
**"CAPE"**
*   **C**ommissure (The anterior white commissure is damaged first).
*   **A**rms and shoulders affected (Produces a cape-like sensory deficit).
*   **P**ain and temperature lost (While touch and position sense are spared).
*   **E**xtension laterally (Eventual extension involves motor horns causing weakness).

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
