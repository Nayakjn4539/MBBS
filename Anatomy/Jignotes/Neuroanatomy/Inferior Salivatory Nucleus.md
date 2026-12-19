---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 971
---
# Inferior Salivatory Nucleus

The **inferior salivatory nucleus** is a parasympathetic nucleus situated in the brainstem, functioning as the primary origin for the secretomotor innervation to the [[parotid gland]].

#### Location and Functional Column
*   **Location:** It is located in the upper part of the [[medulla oblongata]] (described functionally by some texts as extending from the lower part of the pons, just below the superior salivatory nucleus).
*   **Functional Column:** It belongs to the **General Visceral Efferent (GVE)** column. This column provides preganglionic parasympathetic (autonomic) outflow to the viscera and glands.

#### Cranial Nerve Association
*   The preganglionic fibers from the inferior salivatory nucleus emerge from the brainstem via the **[[Glossopharyngeal nerve]] (Cranial Nerve IX)**. 

#### Secretomotor Pathway to the Parotid Gland
The parasympathetic secretomotor pathway originates in the inferior salivatory nucleus and follows a precise sequence of neural branches to reach its target organ:
1.  **Origin:** Preganglionic parasympathetic fibers arise from the inferior salivatory nucleus.
2.  **Cranial Nerve:** Fibers travel through the glossopharyngeal nerve (CN IX).
3.  **Tympanic Branch & Plexus:** The fibers enter the tympanic branch of CN IX, reaching the tympanic plexus located in the middle ear.
4.  **Lesser Petrosal Nerve:** They continue their course via the lesser petrosal nerve.
5.  **Ganglionic Relay:** The preganglionic fibers synapse with postganglionic neurons in the **[[otic ganglion]]**.
6.  **Postganglionic Distribution:** The postganglionic parasympathetic fibers hitchhike along the **auriculotemporal nerve** (a branch of the mandibular nerve, V3) to reach their final destination.
7.  **Target:** The fibers provide secretomotor supply to the parotid gland, inducing salivary secretion.

> [!warning] Diagram Alert
> Pathway of secretomotor fibers from the inferior salivatory nucleus to the parotid gland

#### Summary of the Parasympathetic Pathway

| Origin Nucleus | Associated Cranial Nerve | Preganglionic Nerve | Parasympathetic Ganglion | Postganglionic Nerve | Target Organ |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Inferior salivatory nucleus | Glossopharyngeal nerve (CN IX) | Lesser petrosal nerve | Otic ganglion | Auriculotemporal nerve | Parotid gland |

#### Clinical Anatomy
*   **Lesions of the Glossopharyngeal Nerve (CN IX):** Any lesion affecting the inferior salivatory nucleus or the efferent pathway of CN IX will cause a loss of secretomotor parasympathetic drive to the parotid gland, resulting in a marked decrease or absence of parotid gland secretions. 
*   *Frey's Syndrome:* Although not a direct lesion of the nucleus itself, penetrating injuries to the parotid gland can damage the auriculotemporal nerve. During regeneration, its parasympathetic fibers may inappropriately anastomose with the sympathetic fibers of the great auricular nerve that supply sweat glands, causing redness and sweating in the parotid region while eating.

#### Mnemonic
To easily remember the pathway of the inferior salivatory nucleus, remember:
**I G**o **T**o **L**ondon **O**ften **A**nd **P**arty!
*   **I** = **I**nferior salivatory nucleus
*   **G** = **G**lossopharyngeal nerve
*   **T** = **T**ympanic plexus
*   **L** = **L**esser petrosal nerve
*   **O** = **O**tic ganglion
*   **A** = **A**uriculotemporal nerve
*   **P** = **P**arotid gland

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
