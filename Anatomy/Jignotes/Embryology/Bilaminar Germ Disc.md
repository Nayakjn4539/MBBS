---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 162
---
# Bilaminar Germ Disc

### Formation of the Bilaminar Germ Disc
During the second week of embryonic development, the inner cell mass (also known as the embryoblast) undergoes significant structural changes, differentiating into a two-layered flat structure called the bilaminar germ disc. This differentiation is a critical step in establishing the basic body plan and axis of the developing embryo.

> [!warning] Diagram Alert
> Formation of the bilaminar germ disc showing the epiblast, hypoblast, amniotic cavity, and yolk sac

#### 1. Components of the Bilaminar Disc
The embryoblast differentiates into two distinct cellular layers:
*   **Epiblast (Primary Ectoderm):** 
    *   Composed of tall, *columnar cells*.
    *   It forms the upper layer of the disc.
    *   The dorsal surface of the epiblast forms the floor of the newly developing amniotic cavity.
    *   It is considered the primary source of all three definitive germ layers (ectoderm, mesoderm, and endoderm) which will form during [[gastrulation]].
*   **Hypoblast (Primary Endoderm):**
    *   Composed of small, *cuboidal cells* or *flattened cells*.
    *   It forms the lower layer of the disc.
    *   The ventral surface of the hypoblast forms the roof of the primary yolk sac (exocoelomic cavity).

#### 2. Associated Cavities
As the bilaminar germ disc forms, two major fluid-filled cavities develop simultaneously:
1.  **Amniotic Cavity:** A space appears between the epiblast and the overlying [[trophoblast]]. The roof of this cavity is lined by amniogenic cells (derived from the trophoblast), while the floor is formed by the epiblast.
2.  **[[Yolk Sac]]:** Formed on the opposite side, the flattened cells from the hypoblast migrate to line the inner surface of the blastocyst cavity, creating the primary yolk sac. 

#### 3. Establishment of the Central Axis 
Initially, the embryo proper is a circular disc with no clear head or tail end. However, a crucial landmark soon develops:
*   **Prochordal Plate (Prechordal Plate):** In a localized circular area near the margin of the disc, the cuboidal cells of the hypoblast become distinctively *columnar*.
*   **Significance:** The appearance of the prochordal plate establishes the central axis of the embryo (giving it right and left halves) and designates the future cranial (head) end of the embryo, helping to distinguish it from the caudal (tail) end.

---

### The "Week of 2's" Mnemonic
The second week of human development is remarkably easy to remember because nearly all major developmental structures occur in pairs. 

**Mnemonic:** *In the **2nd** week of development, the embryo splits into **2's**!*

| Developmental Category | Two Corresponding Structures |
| :--- | :--- |
| **Embryoblast differentiates into 2 layers** | 1. Epiblast <br> 2. Hypoblast |
| **2 Cavities appear** | 1. Amniotic cavity <br> 2. Yolk sac (Primary and Secondary) |
| **Trophoblast differentiates into 2 layers** | 1. Cytotrophoblast <br> 2. Syncytiotrophoblast |
| **Extraembryonic mesoderm splits into 2 layers** | 1. Somatopleuric layer <br> 2. Splanchnopleuric layer |
| **2 Fetal Membranes form** | 1. [[Amnion]] <br> 2. [[Chorion]] |
| **2 Ends of the embryonic axis are established** | 1. Cranial axis (marked by prochordal plate) <br> 2. Caudal axis |

> [!warning] Diagram Alert
> Cross-section of a 2nd-week embryo illustrating the 'Week of 2s' concept with labeled paired structures

---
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
