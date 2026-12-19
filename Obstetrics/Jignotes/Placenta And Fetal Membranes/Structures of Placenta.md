---
status: pending
tags: []
subject: Obstetrics
topic: Placenta And Fetal Membranes
up: 22
---

# Structures of Placenta

### Gross Anatomy of the Term Placenta
The placenta is a crucial fetomaternal organ well formed by 12 weeks of gestation, consisting of a fetal portion (chorion frondosum) and a maternal portion (decidua basalis).

- **Shape:** Round to oval (discoidal).
- **Dimensions:** It measures 15–25 cm in diameter and is approximately 2.5–3 cm thick at its center.
- **Weight:** Weighs about 500–600 g, which makes the proportion of placental weight to fetal weight roughly 1:6 at term.
- **Coverage:** It occupies about 15%–30% of the inner uterine surface.
- **Functional Unit:** The placental cotyledon is the functional unit of the placenta, supplied by a main stem villus and its ramifying branches.

> [!warning] Diagram Alert
> gross anatomy of the placenta showing the smooth fetal surface with umbilical cord insertion and the rough maternal surface with multiple cotyledons

### Anatomical Surfaces of the Placenta

| Feature                 | Fetal Surface                                                                                                                             | Maternal Surface                                                                                                                          |
| :---------------------- | :----------------------------------------------------------------------------------------------------------------------------------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| **Covering**            | Covered by the smooth and glistening amnion.                                                                                              | Thin, greyish, shaggy layer (remnants of the decidua basalis).                                                                           |
| **Appearance**          | Smooth, shiny, and glistening.                                                                                                             | Rough, spongy, and dull red in color (due to maternal blood).                                                                              |
| **Origin Contribution** | Contributes to about four-fifths of the placenta at term.                                                                                | Contributes to less than one-fifth of the total placenta.                                                                                  |
| **Key Structures**      | - Central or near-central attachment of the umbilical cord. <br> - Radiating branches of umbilical vessels visible beneath the amnion. | - Mapped into 15–20 convex polygonal areas known as lobes or cotyledons. <br> - Limited by fissures occupied by the decidual septum. |

_Note: The amnion can be easily peeled off from the underlying chorion except at the insertion site of the umbilical cord. Small greyish spots may be visible on the maternal surface due to normal calcium deposition in degenerated areas, which is of no clinical significance._

### Microscopic and Structural Components
From the inner (fetal) side to the outer (maternal) side, the placenta is composed of the following distinct structural layers:
#### 1. Amniotic Membrane
- Consists of a single layer of cubical epithelium loosely attached to the adjacent chorionic plate.
- It does **not** take any part in the formation of the placenta itself.
#### 2. Chorionic Plate
This plate forms the inner boundary of the choriodecidual space. From within outwards, it consists of:
1.  Primitive mesenchymal tissue containing the branches of the umbilical vessels.
2.  A layer of cytotrophoblast.
3.  Syncytiotrophoblast.
_The stem villi arise directly from the chorionic plate._
#### 3. Intervillous Space (Choriodecidual Space)
- Situated between the chorionic plate and the basal plate.
- Contains maternal blood that directly bathes the chorionic villi, allowing for the exchange of gases and nutrients.
#### 4. Basal Plate
This forms the maternal boundary of the placenta. From outside inwards, it is composed of:
1.  A portion of the compact and spongy layer of the decidua basalis.
2.  **Nitabuch's layer**: A zone of fibrinoid degeneration of the outer syncytiotrophoblast where it meets the decidua (junction of the cytotrophoblastic shell and decidua).
3.  Cytotrophoblastic shell.
4.  Syncytiotrophoblast.

> [!warning] Diagram Alert
> cross-sectional histological view of the placenta showing the amniotic membrane, chorionic plate, intervillous space with chorionic villi, and the basal plate

### The Placental Membrane (Placental Barrier)
The placental membrane is the physical barrier separating maternal blood in the intervillous space from fetal blood within the fetal capillaries. It is exceptionally thin (about **0.025 mm** thick) to allow efficient exchange.
In early pregnancy, it consists of **5 distinct layers**:
1.  Syncytiotrophoblast
2.  Cytotrophoblast
3.  Basement membrane
4.  Stromal tissue
5.  Endothelium of the fetal capillary wall (with its own basement membrane)
> **Mnemonic to remember the layers of the Placental Membrane:**
> **S**ome **C**ells **B**uild **S**trong **E**ndothelium
>
> - **S** = **S**yncytiotrophoblast
> - **C** = **C**ytotrophoblast
> - **B** = **B**asement membrane
> - **S** = **S**tromal tissue
> - **E** = **E**ndothelium of the fetal capillary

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