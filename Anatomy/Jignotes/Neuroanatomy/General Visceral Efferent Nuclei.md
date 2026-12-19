---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 968
---
# General Visceral Efferent Nuclei

### General Visceral Efferent (GVE) Nuclei

The general visceral efferent (GVE) column consists of parasympathetic nuclei located within the brainstem. These nuclei give origin to preganglionic parasympathetic neurons that ultimately relay in peripheral autonomic ganglia. The postganglionic fibers arising from these ganglia provide motor innervation to smooth muscles, cardiac muscle, and various glands of the head, neck, thorax, and abdomen. The cranial nerves carrying GVE fibers are the oculomotor (CN III), facial (CN VII), glossopharyngeal (CN IX), and vagus (CN X) nerves. 

> [!warning] Diagram Alert
> Transverse sections of the brainstem highlighting the positions of the General Visceral Efferent nuclei and their corresponding peripheral autonomic ganglia

#### 1. Edinger-Westphal nucleus
*   **Location:** Situated in the midbrain, at the level of the superior colliculus.
*   **Associated Nerve:** Oculomotor nerve (CN III).
*   **Peripheral Ganglion:** The preganglionic fibers travel to the [[ciliary ganglion]].
*   **Target Structures:** Postganglionic fibers innervate the sphincter pupillae muscle (responsible for pupillary constriction) and the ciliaris muscle (responsible for visual accommodation).

#### 2. [[Superior salivatory nucleus]] and Lacrimatory Nucleus
*   **Location:** Located in the lower part of the pons. The lacrimatory nucleus is often considered the caudal part of the superior salivatory nucleus.
*   **Associated Nerve:** Facial nerve (CN VII).
*   **Peripheral Ganglia & Targets:**
    *   **Pterygopalatine Ganglion:** Receives fibers for the innervation of the lacrimal gland, as well as the mucous glands of the nasal cavity and palate.
    *   **Submandibular Ganglion:** Receives fibers for the secretomotor innervation of the submandibular and sublingual salivary glands.

#### 3. Inferior Salivatory Nucleus
*   **Location:** Positioned in the lower pons, just inferior to the superior salivatory nucleus.
*   **Associated Nerve:** Glossopharyngeal nerve (CN IX).
*   **Peripheral Ganglion:** The preganglionic fibers travel to the otic ganglion.
*   **Target Structures:** Postganglionic fibers provide secretomotor supply to the parotid gland.

#### 4. [[Dorsal nucleus of vagus]]
*   **Location:** Forms a long columnar nucleus extending through both the open and closed parts of the medulla oblongata.
*   **Associated Nerve:** Vagus nerve (CN X).
*   **Peripheral Ganglia:** The preganglionic fibers relay in multiple terminal ganglia situated close to or embedded within the walls of the target viscera.
*   **Target Structures:** Innervates the thoracic and abdominal viscera, specifically supplying the heart, lungs, foregut, and midgut.

#### Summary Table of GVE Nuclei

| Nucleus | Brainstem Location | Cranial Nerve | Peripheral Ganglion | Efferent Targets |
| :--- | :--- | :--- | :--- | :--- |
| Edinger-Westphal | Midbrain | Oculomotor (III) | Ciliary | Sphincter pupillae, Ciliaris muscles |
| Superior Salivatory & Lacrimatory | Lower Pons | Facial (VII) | Submandibular, Pterygopalatine | Lacrimal, submandibular, sublingual, nasal, and palatal glands |
| Inferior Salivatory | Lower Pons | Glossopharyngeal (IX) | Otic | Parotid gland |
| Dorsal Motor Nucleus of Vagus | Medulla Oblongata | Vagus (X) | Visceral/Terminal Ganglia | Heart, lungs, foregut, and midgut |

***

#### Mnemonic to Remember GVE Cranial Nerves
To easily remember the specific cranial nerves that contain General Visceral Efferent (parasympathetic) fibers, think of the year **1973**:
*   **10** = CN X (Vagus)
*   **9** = CN IX (Glossopharyngeal)
*   **7** = CN VII (Facial)
*   **3** = CN III (Oculomotor)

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
