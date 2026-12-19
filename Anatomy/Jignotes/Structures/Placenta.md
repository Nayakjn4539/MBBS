---
status: pending
tags: []
subject: Anatomy
topic: Structures
up: 42
---

# Placenta

### Gross Anatomy of the Placenta

The placenta is a vital, disc-shaped fetomaternal organ that connects the growing fetus to the wall of the pregnant [[uterus]]. It typically weighs about 500 grams at term and is responsible for physiological exchange between the mother and the fetus.

*   **Fetal Surface:** This surface is smooth, shiny, and covered by a translucent layer of [[amnion]]. The [[umbilical cord]] is typically attached at or near the center of this surface. The umbilical vessels radiate from the cord insertion point beneath the amnion.
*   **Maternal Surface:** This surface is rough, irregular, and in direct contact with the uterine wall. It is divided by septa into 15 to 20 small lobules known as maternal cotyledons. 

> [!warning] Diagram Alert
> Cross-section of the placenta demonstrating the fetal and maternal surfaces, umbilical cord insertion, cotyledons, and intervillous spaces

### Structural Components

The placenta is formed from two distinct sources, making it a true fetomaternal organ:
1.  **Fetal Component:** Derived from the chorion frondosum (also called the chorionic plate).
2.  **Maternal Component:** Derived from the decidua basalis (also called the decidual plate), which is the highly modified endometrium of pregnancy lying deep to the developing [[blastocyst]].

### Histology and Chorionic Villi

The essential functional units of the placenta are the chorionic villi, which project into the intervillous space. The intervillous space is essentially a vast lake filled with maternal blood bathing the villi, allowing for exchange.

| Stage of Development | Microscopic Composition |
| :--- | :--- |
| **Primary Villi** | A central core of cytotrophoblast cells covered by an outer layer of syncytiotrophoblast. |
| **Secondary Villi** | A central core of extraembryonic mesoderm surrounded by cytotrophoblast and syncytiotrophoblast. |
| **Tertiary Villi** | The mesodermal core now contains differentiating fetal blood vessels and capillaries. |

**Key Cellular Elements in Villi:**
*   **Syncytiotrophoblast:** A continuous, multinucleated protoplasmic mass forming the outermost fetal layer. In older placentas, nuclei often gather in clusters called syncytial knots.
*   **Cytotrophoblast (Langhans cells):** A pale-staining, single layer of cuboidal cells beneath the syncytiotrophoblast. These cells become sparse as the pregnancy reaches full term.
*   **Hofbauer cells:** Specialized [[macrophages]] of fetal origin found within the connective tissue core of the chorionic villi. 
*   **Trophoblastic shell:** A layer of cytotrophoblast cells that covers and separates the syncytiotrophoblast from the maternal decidua, anchoring the placenta to the endometrium.

### The Placental Barrier

The placental barrier separates the maternal blood in the intervillous spaces from the fetal blood within the villous capillaries, allowing selective exchange. 

**Layers of the Placental Barrier (from maternal to fetal side):**
1.  Syncytiotrophoblast
2.  Cytotrophoblast (disappears in late pregnancy to thin the barrier)
3.  Extraembryonic mesoderm (Connective tissue)
4.  Endothelium of fetal capillaries

> **Mnemonic to remember the Placental Barrier layers:**
> **S**ome **C**ats **E**at **E**ggs
> **S**yncytiotrophoblast, **C**ytotrophoblast, **E**xtraembryonic mesoderm, **E**ndothelium

### Functions of the Placenta

The placenta acts as a temporary multi-system organ for the fetus.

> **Mnemonic for Placental Functions:**
> **E**very **P**lacenta **R**eally **N**eeds **E**xcretion
> **E**ndocrine, **P**rotection, **R**espiration, **N**utrition, **E**xcretion

*   **Respiration:** Exchange of oxygen and carbon dioxide.
*   **Nutrition:** Transport of water, electrolytes, amino acids, lipids, and carbohydrates.
*   **Excretion:** Removal of fetal waste products like urea.
*   **Protection:** Acts as a barrier against many pathogens, though some viruses (like HIV, Rubella) can cross. 
*   **Endocrine:** Secretes crucial hormones to maintain pregnancy, including [[Human chorionic gonadotropin]] (hCG), [[estrogen]], [[progesterone]], and placental lactogen.

### Morphological Variations and Cord Insertion

The normal human placenta is discoid and hemochorial. However, notable variations exist in shape and umbilical cord attachment:

**Morphological Variations:**
*   **Bidiscoidal placenta:** Consists of two separate discs.
*   **Placenta succenturiata:** A small accessory lobe of placental tissue is separated from the main disc.
*   **Placenta membranacea (Diffuse):** Thin, membranous placenta where chorionic villi persist all around the blastocyst.
*   **Circumvallate placenta:** The peripheral edge of the placenta is covered by a circular, thickened fold of [[decidua]] and fetal membranes.

**Cord Insertion Variations:**
| Insertion Type | Description |
| :--- | :--- |
| **Central** | Normal insertion near the center of the fetal surface. |
| **Battledore placenta (Marginal)** | The umbilical cord is attached at the peripheral margin of the placenta. |
| **Velamentous insertion** | The umbilical cord attaches to the chorioamniotic membranes outside the placental disc, leaving unprotected fetal vessels traversing to the placenta. |

### Clinical Anatomy and Pathology

*   **[[Placenta Previa]]:** An abnormal implantation of the blastocyst close to or over the internal cervical os. It is classified into 4 degrees:
    *   *First degree:* Implantation in lower uterine segment, not reaching the os.
    *   *Second degree:* Reaches the margin of the internal os.
    *   *Third degree:* Covers the internal os partially but not when fully dilated.
    *   *Fourth degree:* Completely covers the internal os, posing a severe risk of hemorrhage during delivery.
*   **Placenta Accreta:** Abnormal hypervascular invasion of placental tissue directly into the myometrium due to an absent or defective decidua basalis.
*   **Trophoblastic Tumors:**
    *   **[[Choriocarcinoma]]:** A highly malignant epithelial tumor arising from the [[trophoblast]] cells of the placenta.
    *   **Placental site trophoblastic tumor:** A rare tumor primarily composed of an intermediate, monomorphic population of trophoblasts presenting as polyhedral cells with hyperchromatic nuclei.

> [!warning] Diagram Alert
> Degrees of placenta previa illustrating first, second, third, and fourth degree coverage of the internal cervical os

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
