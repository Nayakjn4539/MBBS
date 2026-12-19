---
status: pending
tags: []
subject: Obstetrics
topic: Fundamentals Of Reproduction
up: 19
---

# Chorion and Chorionic Villi

### Overview of the Chorion and Chorionic Villi

The chorion represents the outermost fetal membrane in human reproduction. The chorionic villi initially surround the entire [[blastocyst]]. As the pregnancy progresses, the structure undergoes regional differentiation based on its location and functional requirements.

*   **Chorion frondosum (Leafy Chorion)**: The villi located at the embryonic pole of the blastocyst proliferate extensively. This highly vascularized region eventually develops into the fetal side of the placenta.
*   **Chorion laeve (Smooth Chorion)**: The villi covering the remaining abembryonic pole, which faces the uterine cavity, undergo degeneration. 
*   **Obliteration of the Uterine Cavity**: As the blastocyst expands to fill the uterine cavity, the amnion, the chorion laeve, and the decidua capsularis fuse together to form the amniochorion. The amniochorion subsequently fuses with the decidua parietalis, which completely obliterates the uterine cavity.

### Stages of Chorionic Villi Development

The structural maturation of the chorionic villi occurs in three distinct chronological stages:

1.  **Primary Villi**: These are initially formed by solid columns of cells. They consist of an inner core of cytotrophoblast covered by an outer layer of syncytiotrophoblast.
2.  **Secondary Villi**: This stage is reached when the extraembryonic mesoderm invades the solid trophoblast columns. 
3.  **Tertiary Villi**: The final functional stage is achieved once [[angiogenesis]] begins in the mesenchymal cores. Fetal blood vessels are formed within the mesoderm. 

**Important Developmental Milestones**:
*   Maternal arterial blood does not actively enter the intervillous space until approximately day 15 after fertilization. 
*   By the 17th day, the fetal blood vessels become functional, thereby establishing a complete placental circulation. 
*   This vital fetal-placental circulation is fully completed when the blood vessels of the embryo directly connect with the chorionic vessels.

> [!warning] Diagram Alert
> Cross-section and longitudinal section of primary, secondary, and tertiary chorionic villi showing the progression of the trophoblast layers, mesoderm invasion, and internal blood vessel formation

### Histological Structure of a Mature (Tertiary) Villus

A cross-section of a fully developed tertiary villus reveals several distinct functional layers and cellular components:

*   **Outer layer**: A continuous, multinucleated layer of syncytiotrophoblast.
*   **Inner epithelial layer**: A single layer of cytotrophoblast, which prominently contains Langhans cells.
*   **Mesenchymal Core**: Composed of extraembryonic mesoderm.
*   **Vascular Elements**: The core contains fetal blood vessels required for the exchange of oxygen, nutrients, and waste products.
*   **Immune Cells**: The connective tissue core houses Hofbauer cells, which function as specialized phagocytic cells (macrophages) within the placenta.

### Immunological Properties of Trophoblasts

The placenta functions as an immunological barrier to prevent maternal rejection of the fetal semiallograft. 

*   **Villous Trophoblasts**: The villous trophoblasts are considered immunologically inert because Major Histocompatibility Complex (MHC class I antigens) and MHC class II antigens are completely absent from their surface.
*   **Extravillous Trophoblasts**: Conversely, the invasive extravillous cytotrophoblasts do express MHC class I molecules to interact with the maternal immune system within the decidua.

### Clinical Correlations and Pathology

Abnormalities in the development or attachment of the chorionic villi can lead to severe obstetrical complications:

*   **[[Hydatidiform Mole]]**: In certain pathological conditions, angiogenesis fails from a lack of circulation within the villi. The most striking exaggeration of this failure, combined with widespread hydropic degeneration, edema, and excessive trophoblastic proliferation in avascular villi, is seen in a hydatidiform mole.
*   **Placenta Accreta Spectrum**: This spectrum of disorders arises due to the absent or defective decidua basalis, leading to abnormal attachment of the chorionic villi. 
    *   *Placenta accreta*: The chorionic villi attach directly to the myometrium.
    *   *Placenta increta*: The villi abnormally invade deeply into the myometrium.
    *   *Placenta percreta*: The villi penetrate completely through the myometrium and attach to or breach the uterine serosa.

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
