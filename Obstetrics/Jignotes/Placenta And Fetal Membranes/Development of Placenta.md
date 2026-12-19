---
status: pending
tags: []
subject: Obstetrics
topic: Placenta And Fetal Membranes
up: 21
---
# Development of Placenta
The human placenta is a discoid, hemochorial, and deciduate organ that acts as the primary interface between the mother and the fetus. It provides vital pulmonary, hepatic, and renal functions for the developing fetus. The placenta is fundamentally well-formed by 12 weeks of gestation.
#### Components of the Placenta
The placenta originates from both fetal and maternal tissues:
*   **Fetal Component (80%)**: Formed by the ==chorion frondosum==. At term, about four-fifths of the total placenta is of fetal origin.
*   **Maternal Component (20%)**: Formed by the ==decidua basalis== and the maternal blood within the intervillous space. It constitutes less than one-fifth of the total placenta at term.

> [!warning] Diagram Alert
> schematic representation of early implanted blastocyst showing chorion frondosum and decidua basalis

#### Early Implantation and Trophoblast Proliferation
Following fertilization and subsequent implantation of the [[blastocyst]], major developmental changes occur to establish the uteroplacental interface:
*   Initially, the chorionic villi cover the entire surface of the blastocyst.
*   As growth progresses, the villi located at the embryonic pole proliferate extensively and are termed the chorion frondosum #pgobg , which becomes the fetal side of the placenta.
*   Conversely, the villi covering the abembryonic pole (facing the uterine cavity) degenerate and form the smooth chorion laeve. #pgobg 
*   With the expansion of the blastocyst, the amnion, chorion laeve, and [[decidua]] capsularis fuse to form the amniochorion. This structure subsequently fuses with the decidua parietalis, obliterating the uterine cavity.
#### Development of Chorionic Villi
The differentiation of the extravillous cytotrophoblasts and syncytiotrophoblast leads to the progressive formation of placental villi. 

*   **Before Day 12**: Buds of cytotrophoblast protrude into the primitive syncytium. The lacunae join to form a labyrinth lined by trophoblasts, creating the future intervillous space.
*   **Day 13 (Primary villi)**: Formed by a solid core of cytotrophoblast covered by a layer of syncytiotrophoblast.
*   **Day 16 (Secondary villi)**: Formed when extraembryonic mesenchymal cells invade the solid cytotrophoblast columns.
*   **Day 21 (Tertiary villi)**: Formed when [[angiogenesis]] (blood vessel formation) begins within the mesenchymal cores.

> **Mnemonic for Villi Development:**
> **P**lease **S**tudy **T**oday!
> *   **P**rimary Villi = Day 13
> *   **S**econdary Villi = Day 16
> *   **T**ertiary Villi = Day 21

#### Establishment of Placental Circulation
*   **Day 15**: Maternal arterial blood taps into the venous sinuses and enters the intervillous space.
*   **Day 17**: Fetal blood vessels become completely functional, successfully establishing the fetal-placental circulation. 

Within the placental stroma, fetal macrophages known as Hofbauer cells infiltrate the tissue. They act as immunosuppressants, secrete cytokines, and play a vital role in local immune regulation.

#### Growth Dynamics and the Term Placenta
In the first trimester, the growth of the placenta outpaces the growth of the fetus. 
*   **At 17 Weeks**: The weight of the placenta is exactly equal to the weight of the fetus. #pgobg 
*   **At Term (40 Weeks)**: The ratio of placental weight to fetal weight becomes approximately 1:6. #pgobg 

| Feature | Characteristics at Term |
| :--- | :--- |
| **Shape** | Discoidal, circular or oval disk |
| **Diameter** | 15–20 cm (can extend up to 22 cm) |
| **Thickness** | 2.5–3 cm at the center (thins out at the periphery) |
| **Weight** | Approximately 500 grams (normal range 470–600 g) |
| **Uterine Coverage** | Covers about 15%–30% of the inner uterine surface |
| **Maternal Surface** | Dull red, rough, and spongy. Divided by fissures into 15–20 convex polygonal areas known as cotyledons or lobes. Remnants of decidua basalis may be seen. |
| **Fetal Surface** | Smooth, glistening, and covered by the amnion. The umbilical cord is attached at or near the center, with branches of umbilical vessels radiating outward beneath the amnion. |

#### Placental Septa and Cotyledons
The maternal surface is mapped out by deep fissures. These fissures are occupied by the decidual septum, which extends from the basal plate towards the chorionic plate but stops short of the intervillous space, allowing blood to flow uninterrupted between lobes. 
*   Each of the grossly visible 15-20 polygonal areas is a lobe.
*   Strictly speaking, the functional unit supplied by each main stem villus and its ramifications is known as a cotyledon. 

> [!warning] Diagram Alert
> cross-section of a full-term placenta showing maternal surface with cotyledons and fetal surface with umbilical cord insertion

#### Placental Separation Plane
After the 30th week of pregnancy, a prominent venous plexus develops that separates the decidua basalis from the underlying myometrium. This structural change provides the natural cleavage plane for placental separation (specifically through the zona spongiosa) during the third stage of labor.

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
