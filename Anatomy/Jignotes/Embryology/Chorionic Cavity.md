---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 163
---

# Chorionic Cavity

### Chorionic Cavity (Extraembryonic Coelom)

#### Formation and Development
* The chorionic cavity, originally referred to as the extraembryonic coelom, begins its formation during the second week of embryonic development.
* Early in development, the cells of the [[trophoblast]] give rise to a mass of cells known as the extraembryonic mesoderm.
* Small cavities or spaces gradually appear within this thick layer of extraembryonic mesoderm. 
* These tiny spaces eventually coalesce to form a single, large fluid-filled cavity, the extraembryonic coelom or chorionic cavity.

#### Boundaries and Mesodermal Layers
The formation of the chorionic cavity splits the extraembryonic mesoderm into two distinct layers:
1. **Extraembryonic somatopleuric mesoderm** (Parietal layer): This layer lines the inner aspect of the trophoblast and the outer aspect of the amniotic cavity. Along with the overlying trophoblast, it constitutes the [[chorion]].
2. **Extraembryonic splanchnopleuric mesoderm** (Visceral layer): This layer tightly lines the outer surface of the secondary yolk sac.

*Mnemonic to remember the mesodermal layers:*
**SOMA** = **S**urrounds **O**uter **M**embrane & **A**mnion.
**SPLANCHNIC** = **S**urrounds the **Sac** ([[Yolk Sac]]).

#### Contents and Suspension
During the early weeks of gestation, the chorionic cavity is a massive space. Suspended within it are the most vital structures of the conceptus:
* The embryonic disc (developing embryo).
* The amniotic cavity, which lies dorsal to the embryonic disc.
* The secondary yolk sac, which lies ventral to the embryonic disc.

These structures do not float freely; they are tethered to the trophoblast (the outer wall) by a thick, unsplit band of extraembryonic mesoderm called the connecting stalk (the future [[umbilical cord]]).

> [!warning] Diagram Alert
> Cross-section of a 2-to-3-week conceptus showing the extensive chorionic cavity, with the centrally suspended amniotic cavity, yolk sac, connecting stalk, and the somatopleuric and splanchnopleuric layers of the extraembryonic mesoderm

#### Clinical and Functional Significance
* **Space for Early Expansion**: The cavity provides a fluid-filled void that allows the early embryo, [[amnion]], and yolk sac to grow rapidly without compression before the amniotic cavity is large enough to take over this protective role.
* **Physiological Hernia**: Up to the 10th week of development, the extraembryonic coelom extending into the fetal end of the umbilical cord serves as a critical receptacle. The rapidly growing, U-shaped midgut loop temporarily herniates into this space because the abdominal cavity is too small to accommodate it.
* **Intra/Extra-embryonic Communication**: Initially, the [[intraembryonic coelom]] (which eventually forms the body cavities) communicates freely with the extraembryonic coelom, allowing for early diffusion of fluid and nutrition. 

#### Fate and Obliteration
* As the pregnancy advances, the amniotic cavity grows rapidly at the direct expense of the chorionic cavity.
* The increasing volume of [[amniotic fluid]] pushes the amnion outward.
* Eventually, the extraembryonic coelom becomes completely obliterated when the expanding amnion reaches the chorion, fusing together to form the continuous amniochorionic membrane.

### Summary Table: Cavities of the Early Embryo

| Feature | Amniotic Cavity | Chorionic Cavity | Secondary Yolk Sac |
| :--- | :--- | :--- | :--- |
| **Origin / Formation** | From space appearing between the epiblast and the trophoblast | Coalescence of small spaces in the extraembryonic mesoderm | Formed by flattened cells arising from the hypoblast |
| **Mesodermal Covering** | Extraembryonic somatopleuric mesoderm | Splitting of the extraembryonic mesoderm defines the cavity itself | Extraembryonic splanchnopleuric mesoderm |
| **Ultimate Fate** | Expands massively to house and protect the entire fetus | Obliterated by the expansion of the amniotic cavity | Regresses; remnants become trapped in the umbilical cord |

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
