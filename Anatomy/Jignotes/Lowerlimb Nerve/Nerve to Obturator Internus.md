---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Nerve
up: 867
---

# Nerve to Obturator Internus

The **nerve to obturator internus** is a crucial motor branch arising from the [[sacral plexus]] that supplies specific deep muscles of the gluteal region and pelvic wall. 

#### Origin and Root Value
*   **Origin:** It arises from the ventral (anterior) divisions of the anterior primary rami of the sacral plexus.
*   **Root Value:** L5, S1, and S2.

#### Anatomical Course and Relations
The nerve follows a distinct "out-and-back-in" anatomical pathway connecting the pelvis, gluteal region, and perineum:
1.  **Exit from Pelvis:** After its formation on the pelvic surface of the sacral plexus, the nerve exits the pelvis and enters the gluteal region through the greater sciatic foramen. 
2.  **Relation to Piriformis:** As it passes through the greater sciatic foramen, it emerges *below* the piriformis muscle.
3.  **Crossing the Ischial Spine:** In the gluteal region, it briefly descends to cross the posterior aspect of the ischial spine (and the attachment of the sacrospinous ligament). 
4.  **Re-entry via Lesser Sciatic Foramen:** It quickly leaves the gluteal region by hooking around the ischial spine and passing through the lesser sciatic foramen. 
5.  **Termination:** Upon passing the lesser sciatic foramen, it enters the perineum, running deep to the obturator fascia to reach the medial (pelvic) surface of the [[obturator internus]] muscle, which it innervates.

> [!warning] Diagram Alert
> course of the nerve to obturator internus showing its exit through the greater sciatic foramen crossing the ischial spine and re entry via the lesser sciatic foramen

#### Muscular Distribution
The nerve to obturator internus is entirely motor and supplies exactly two muscles:
*   **[[Superior gemellus]]:** Innervated by a branch given off in the gluteal region *before* the main nerve trunk passes through the lesser sciatic foramen.
*   **Obturator internus:** Innervated as the nerve sinks into the muscle's deep pelvic surface.

#### Summary Table: Nerve to Obturator Internus

| Feature | Description |
| :--- | :--- |
| **Plexus** | Sacral plexus (ventral divisions) |
| **Root Value** | L5, S1, S2 |
| **Foramina Traversed** | Greater sciatic foramen (exit) & Lesser sciatic foramen (re-entry) |
| **Muscles Supplied** | Superior gemellus, Obturator internus |

#### Mnemonic for Structures Crossing the Ischial Spine
To remember the key structures that exit the greater sciatic foramen, cross the ischial spine, and immediately re-enter through the lesser sciatic foramen, remember **PIN**:
*   **P**udendal nerve
*   **I**nternal pudendal vessels
*   **N**erve to obturator internus

*(Note: From medial to lateral, the arrangement on the ischial spine is Pudendal nerve, Internal pudendal vessels, and Nerve to obturator internus)*.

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
