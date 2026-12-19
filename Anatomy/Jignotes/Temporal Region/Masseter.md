---
status: pending
tags: []
subject: Anatomy
topic: Temporal Region
up: 1149
---
# Masseter

### Masseter Muscle

The masseter is a thick, quadrilateral muscle that forms the most superficial and powerful muscle of mastication. It develops from the mesoderm of the first pharyngeal arch and plays a crucial role in chewing and biting. 

#### Origin and Insertion
The masseter is anatomically divided into three overlapping layers: superficial, middle, and deep. All layers originate from the zygomatic arch and insert onto the lateral aspect of the mandible.

| Layer | Origin | Insertion |
| :--- | :--- | :--- |
| **Superficial Layer** (Largest) | Anterior two-thirds of the lower border of the zygomatic arch and the zygomatic process of the maxilla | Lower part of the lateral surface of the ramus of the mandible and the angle of the mandible |
| **Middle Layer** | Deep surface of the anterior two-thirds of the zygomatic arch and the lower border of its posterior one-third | Central part of the ramus of the mandible |
| **Deep Layer** | Deep surface of the entire zygomatic arch | Upper part of the ramus of the mandible and the lateral surface of the coronoid process |

#### Nerve Supply
*   **Motor Innervation:** The masseteric nerve, which is a branch of the anterior division of the mandibular nerve (V3). The nerve passes through the mandibular notch to enter the deep surface of the muscle.

#### Blood Supply
*   **Masseteric Artery:** A branch of the second (pterygoid) part of the maxillary artery, which accompanies the masseteric nerve through the mandibular notch.
*   **Transverse Facial Artery:** A branch of the superficial temporal artery that runs horizontally across the superficial surface of the muscle.

#### Actions
*   **Elevation:** The primary action of the masseter is to forcefully elevate the mandible, closing the mouth (essential for crushing and grinding food).
*   **Protrusion:** The superficial fibres, which run downwards and backwards, assist in the protrusion of the mandible (pulling the jaw forward).

#### Anatomical Relations
*   **Superficial (Lateral):** Skin, superficial fascia, platysma, risorius, parotid gland, and the [[parotid duct]] (Stensen's duct) which crosses the muscle horizontally. Branches of the facial nerve and the transverse facial artery also course superficially over the masseter.
*   **Deep (Medial):** The ramus of the mandible, temporalis muscle (at the coronoid process), and the masseteric nerve and vessels passing through the mandibular notch.

> [!warning] Diagram Alert
> lateral view of the skull showing the origin and insertion of the three layers of the masseter muscle

#### Mnemonic
To remember the muscles derived from the 1st branchial arch (which are all innervated by the mandibular nerve, including the masseter):
**M.D. My TV**
*   **M**astication muscles (**Masseter**, Temporalis, Lateral pterygoid, Medial pterygoid)
*   **D**igastric (anterior belly)
*   **My**lohyoid
*   **T**ensor tympani
*   **T**ensor **V**eli palatini

To remember the action of the masseter easily: **Masseter Mashes** (elevates the jaw to mash food).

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
