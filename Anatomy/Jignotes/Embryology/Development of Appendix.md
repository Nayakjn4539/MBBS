---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 227
---

# Development of Appendix

### Origin and Embryological Primordium
The vermiform appendix and the cecum both originate from a common embryonic outpouching known as the cecal bud.
*   The cecal bud appears around the 6th week of intrauterine life as a small conical dilation.
*   It arises from the antimesenteric border of the postarterial segment of the midgut loop.

### Growth and Differentiation
The morphological divergence of the cecum and the vermiform appendix begins shortly after the appearance of the cecal bud.
*   **Proximal Portion:** The proximal part of the cecal bud undergoes rapid dilation and expansion to form the cecum.
*   **Distal Portion:** The distal portion of the cecal bud fails to dilate at the same rate. It remains narrow, elongates significantly, and develops into the tubular vermiform appendix.

### Positional Changes: The Medial Shift
During the greater part of early fetal life, the vermiform appendix extends directly from the apex (inferior tip) of the conical-shaped cecum.
*   As embryonic development progresses, the lateral wall (right wall) of the cecum grows at a much faster rate than its medial wall (left wall).
*   This unequal growth pattern pushes the original apex of the cecum towards the medial side.
*   Consequently, the point of attachment of the vermiform appendix shifts medially, ultimately coming to lie close to the ileocecal junction in the fully developed anatomical state.

> [!warning] Diagram Alert
> Stages of cecal and appendicular development showing the initial apical attachment of the appendix and its subsequent shift to the medial wall due to unequal lateral growth of the cecum

### Descent and Final Placement
The gross positioning of the vermiform appendix is directly tied to the physiological herniation and subsequent return of the midgut loop.
*   Following the 270-degree counterclockwise rotation of the midgut around the axis of the [[superior mesenteric artery]], the cecum initially comes to rest in a subhepatic position (just below the [[liver]]) in the right upper quadrant.
*   During subsequent development, the cecum undergoes a downward descent into the right iliac fossa.
*   As the cecum descends, the vermiform appendix is dragged along with it, achieving its final resting place in the right lower abdominal quadrant.

### Anatomical Positions of the Appendix
Because the vermiform appendix is attached to the mobile cecum, its final resting tip position is highly variable. These positions are classically described using the hour hand of a clock face.

| Position Name | Clock Position | Description |
| :--- | :--- | :--- |
| **Retrocecal / Retrocolic** | 12 o'clock | Most common position; lies tucked behind the cecum or the [[ascending colon]]. |
| **Splenic / Preileal** | 2 o'clock | Directed medially and passes anterior to the terminal [[ileum]]. |
| **Splenic / Postileal** | 2 o'clock | Directed medially and passes posterior to the terminal ileum. |
| **Pelvic** | 4 o'clock | Descends downwards over the pelvic brim into the pelvic cavity. |
| **Subcecal** | 6 o'clock | Rests strictly inferior to the cecum. |

**Mnemonic** to remember the positions of the vermiform appendix (ordered generally from most to least common):
**R**eally **P**opular **S**tudents **P**refer **P**arties
**R**etrocecal, **P**elvic, **S**ubcecal, **P**reileal, **P**ostileal

### Summary of Midgut Contributions
| Embryonic Structure | Adult Derivative |
| :--- | :--- |
| Midgut loop | Entire midgut tract |
| Postarterial segment | Distal duodenum, [[jejunum]], ileum, cecum, vermiform appendix, ascending colon, proximal 2/3 of [[transverse colon]] |
| Cecal bud | Cecum and vermiform appendix |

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
