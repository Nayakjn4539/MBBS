---
status: pending
tags: []
subject: Anatomy
topic: Temporal Region
up: 1146
---
# Otic Ganglion

The otic ganglion is a small, oval, flat, reddish-grey peripheral parasympathetic ganglion located in the infratemporal fossa. It serves as a relay station for secretomotor fibers destined for the [[parotid gland]].

#### Topographical and Functional Attachments
*   **Topographical Attachment:** It is mechanically attached to the trunk of the mandibular nerve (V3).
*   **Functional Attachment:** It is functionally related to the [[glossopharyngeal nerve]] (CN IX), which provides its preganglionic parasympathetic fibers.

#### Location and Relations
The otic ganglion is situated just below the foramen ovale in the infratemporal fossa. Its immediate anatomical relations are:
*   **Medially:** Tensor veli palatini muscle.
*   **Laterally:** Trunk of the mandibular nerve.
*   **Superiorly:** Foramen ovale.
*   **Posteriorly:** Middle meningeal artery.

> [!warning] Diagram Alert
> relations of the otic ganglion in the infratemporal fossa showing surrounding muscles and vessels

#### Roots and Connections
Like other parasympathetic ganglia of the head and neck, the otic ganglion receives four types of nerve roots. However, **only the parasympathetic fibers relay (synapse)** within the ganglion.

| Root Type | Source / Origin | Pathway | Function / Destination |
| :--- | :--- | :--- | :--- |
| **Parasympathetic (Secretomotor)** | Inferior salivatory nucleus (medulla) | CN IX → Tympanic branch → Tympanic plexus → Lesser petrosal nerve → **Relays in Otic Ganglion** → Auriculotemporal nerve | Secretomotor to the parotid gland. |
| **Sympathetic** | Superior cervical sympathetic ganglion | Plexus around the middle meningeal artery → Passes through without relaying | Vasomotor to the parotid gland. |
| **Sensory** | Auriculotemporal nerve | Passes through without relaying | General sensory supply to the parotid gland. |
| **Motor** | Nerve to medial pterygoid (branch of mandibular nerve) | Passes through the ganglion without relaying | Motor supply to tensor veli palatini and tensor tympani muscles. |

> [!warning] Diagram Alert
> connections and roots of the otic ganglion showing parasympathetic sympathetic motor and sensory pathways

#### Secretomotor Pathway to the Parotid Gland
The complete parasympathetic (secretomotor) pathway traces the journey of fibers from the brainstem to the target gland:
1.  **Inferior salivatory nucleus** (in the medulla) 
2.  **Glossopharyngeal nerve** (CN IX)
3.  **Tympanic branch** (Jacobson's nerve)
4.  **Tympanic plexus** (in the middle ear)
5.  **Lesser petrosal nerve**
6.  **Otic Ganglion** *(Synapse occurs here)*
7.  **Auriculotemporal nerve** (Postganglionic fibers)
8.  **Parotid gland**

> **Mnemonic for Motor Root Supply:**
> The nerve to medial pterygoid passes through the otic ganglion to supply **"My Two Tensors"**:
> *   **M**edial pterygoid (direct branch, doesn't pass through ganglion but shares the parent nerve)
> *   **T**ensor tympani
> *   **T**ensor veli palatini

#### Clinical Anatomy
*   **Frey's Syndrome (Auriculotemporal Syndrome):** 
    *   Following penetrating wounds, parotid surgery, or parotid abscess drainage, the auriculotemporal nerve may be injured. 
    *   During regeneration, the secretomotor parasympathetic fibers of the auriculotemporal nerve may aberrantly join with the sympathetic fibers supplying the sweat glands of the overlying skin.
    *   As a result, a stimulus intended to produce saliva (like eating or thinking of food) inappropriately stimulates the sweat glands and local blood vessels.
    *   **Clinical Presentation:** This leads to localized redness (hyperemia) and profuse sweating in the preauricular and temporal region (shaving area) during eating.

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
