---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 179
---

# Chorion

### Definition and Formation
The chorion is the cellular, outermost extraembryonic membrane that encloses the developing embryo. It is formed during the second week of development by the parietal extraembryonic mesoderm (also called somatopleuric extraembryonic mesoderm) on the inside and the overlying [[trophoblast]] on the outside. 

### Components of the Chorion
The chorion structurally consists of three distinct layers from the outside to the inside:
1. **Syncytiotrophoblast**: The outermost multinucleated layer, consisting of a continuous sheet of cytoplasm without distinct cell boundaries.
2. **Cytotrophoblast** (Langhans' layer): The intermediate layer made of a single layer of cuboidal cells that retain their cell walls.
3. **Extraembryonic somatopleuric mesoderm**: The innermost connective tissue layer.

> [!warning] Diagram Alert
> Cross-section of the developing blastocyst showing the three layers of the chorion (Syncytiotrophoblast, Cytotrophoblast, and Extraembryonic mesoderm) forming the wall of the chorionic cavity

### Types of Chorion
Initially, chorionic villi cover the entire surface of the trophoblast. As pregnancy advances and the gestational sac grows, the chorion differentiates into two distinct regions based on its relationship with the maternal [[decidua]]:

| Type of Chorion | Associated Decidua | Characteristics | Fate / Function |
| :--- | :--- | :--- | :--- |
| **Chorion Frondosum** (Bushy Chorion) | Decidua basalis | Villi retain their vascularity, undergo considerable branching, and grow extensively. | Contributes to the fetal part of the [[placenta]]. |
| **Chorion Laeve** (Smooth Chorion) | Decidua capsularis | Villi get compressed due to the growing sac, lose their blood supply, and degenerate. | Forms an avascular, smooth, bare area that completely regresses by the 3rd month of pregnancy. |

### Development of Chorionic Villi
The essential functional elements of the chorion are the chorionic villi, which undergo three progressive stages of development to establish the [[fetal circulation]] and the placental barrier.

1. **Primary Chorionic Villi**:
   * Consist of a central core of cytotrophoblast covered entirely by an outer layer of syncytiotrophoblast.
2. **Secondary Chorionic Villi**:
   * The extraembryonic mesoderm invades the central core of the primary villus.
   * They consist of three layers (from out to in): Syncytiotrophoblast, intermediate cytotrophoblast, and an inner core of extraembryonic mesoderm.
3. **Tertiary Chorionic Villi**:
   * Fetal blood capillaries develop within the extraembryonic mesodermal core.
   * These blood vessels establish connections with the embryonic circulatory system, allowing fetal blood to circulate through the villi while maternal blood circulates through the intervillous space.

*Mnemonic for Tertiary Villus layers (Outer to Inner)*: **S**ome **C**ells **M**ake **B**lood (**S**yncytiotrophoblast, **C**ytotrophoblast, **M**esoderm, **B**lood capillaries).

### Architecture of the Chorionic Villi
As the chorion frondosum develops, its villi organize into an intricate tree-like structure that branches into the maternal intervillous space:
* **Stem villus (Truncus chorii)**: The main trunk originating from the chorion.
* **Ramus chorii**: The primary branches of the stem villus.
* **Ramuli chorii**: The finer secondary branches.
* **Anchoring villi**: Terminal villi that attach firmly to the cytotrophoblastic shell and the maternal decidua basalis.
* **Floating villi (Free villi)**: Villi that dangle freely within the maternal blood of the intervillous space to provide enormous surface area for physiological exchange.

### Chorionic Plate and Cavity
* **[[Chorionic cavity]]**: Also known as the extraembryonic coelom, it is the space enclosed by the chorion. The embryo, amniotic sac, and secondary yolk sac are suspended within it by the connecting stalk. Over time, as the amniotic cavity expands, the chorionic cavity gets obliterated, and the [[amnion]] fuses with the chorion.
* **Chorionic plate**: The fetal surface of the placenta. It is covered by amniotic epithelium and contains a connective tissue layer that carries the main branches of the umbilical vessels radiating from the attachment of the [[umbilical cord]].

### Applied Anatomy
* **Chorion epithelioma / [[Choriocarcinoma]]**: A highly malignant tumor arising from the trophoblast cells of the chorion. It can result when the endometrium is too resistant to the blastocyst or from abnormal pregnancies like a persistent [[hydatidiform mole]].
* **Chorionic villus biopsy**: A prenatal diagnostic procedure that samples chorionic tissue to detect fetal genetic diseases and chromosomal malformations.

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
