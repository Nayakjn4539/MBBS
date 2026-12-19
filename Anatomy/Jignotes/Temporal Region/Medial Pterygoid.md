---
status: pending
tags: []
subject: Anatomy
topic: Temporal Region
up: 1141
---
# Medial Pterygoid

The medial pterygoid is a thick, quadrilateral muscle of mastication located within the infratemporal fossa. It shares a similar alignment and functional synergy with the masseter muscle, forming a muscular sling around the angle of the mandible. 

### Origin and Insertion

The medial pterygoid consists of two heads: a small superficial head and a large deep head. These two heads embrace the lower head of the lateral pterygoid muscle. 

| Muscle Head | Origin | Insertion |
| :--- | :--- | :--- |
| **Superficial head** | Tuberosity of the maxilla and the pyramidal process of the palatine bone. | Roughened area on the medial surface of the angle and adjoining part of the ramus of the mandible (below and behind the mandibular foramen and mylohyoid groove). |
| **Deep head** (large) | Medial surface of the lateral pterygoid plate and adjoining process of the palatine bone. | Same as the superficial head. |

> [!warning] Diagram Alert
> origin, insertion, and dual-head structure of the medial pterygoid muscle in the infratemporal fossa

### Nerve Supply
The muscle is innervated by the **nerve to medial pterygoid**, which arises directly from the main trunk of the mandibular nerve (V3). 
* *Note:* This nerve also supplies the tensor veli palatini and tensor tympani muscles via the otic ganglion without synapsing.

### Actions
* **Elevation:** It is a powerful elevator of the mandible, aiding in closing the mouth.
* **Protrusion:** Acting together with the lateral pterygoids, it assists in protruding the mandible.
* **Grinding Movements:** When the right and left medial pterygoids act alternately with the lateral pterygoids of the same side, they produce side-to-side chewing and grinding movements at the temporomandibular joint.

### Anatomical Relations
The medial pterygoid has critical neurovascular and muscular relations within the infratemporal region:

**Superficial (Lateral) Relations:**
* *Upper part:* Separated from the lateral pterygoid muscle by the lateral pterygoid plate, the [[lingual nerve]], and the inferior alveolar nerve.
* *Lower part:* Separated from the ramus of the mandible by the:
  1. Sphenomandibular ligament
  2. [[maxillary artery]]
  3. Inferior alveolar nerve and vessels
  4. Lingual nerve
  5. A portion of the parotid gland 

**Deep (Medial) Relations:**
* Tensor veli palatini muscle
* Superior constrictor of the pharynx
* Styloglossus muscle
* Stylopharyngeus muscle

---

### Mnemonic for Actions
To remember the primary actions of the medial vs. lateral pterygoids:
**"La and Me"**
* **La**: Jaw is open, so **La**teral pterygoid opens the mouth (depression).
* **Me**: Jaw is closed, so **Me**dial pterygoid closes the mouth (elevation).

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
