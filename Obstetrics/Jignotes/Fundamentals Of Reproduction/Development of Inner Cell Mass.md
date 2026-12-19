---
status: pending
tags: []
subject: Obstetrics
topic: Fundamentals Of Reproduction
up: 20
---

# Development of Inner Cell Mass

### Formation of the Inner Cell Mass (ICM)

Following successful [[fertilization]], the zygote undergoes a series of rapid mitotic divisions known as cleavage. This continuous division transforms the single-cell zygote into a 16-cell solid sphere called the [[morula]], which enters the uterine cavity around the 4th day. 

Fluid from the uterine cavity gradually permeates through the zona pellucida into the intercellular spaces of the morula. As these fluid spaces coalesce, a single large cavity known as the blastocele is formed. This marks the transition of the morula into the [[blastocyst]] stage (around the 5th day). 

At the blastocyst stage, the cells differentiate into two distinct lineages:
*   **Outer cell mass**: Known as the [[trophoblast]], which forms the outer wall and eventually gives rise to the placenta and chorion.
*   **Inner cell mass**: Known as the embryoblast or inner cell mass, which is eccentrically positioned at one pole of the blastocyst (the embryonic pole). This cluster of cells gives rise to the embryo proper, the amnion, and the umbilical cord.

> [!warning] Diagram Alert
> flowchart showing the sequence of differentiation from zygote to the trilaminar germ disc via the morula and blastocyst stages

---

### Differentiation into the Bilaminar Embryonic Disc

During the second week of development, concomitant with [[implantation]], the inner cell mass undergoes rapid structural reorganization. It flattens and differentiates into a two-layered structure known as the bilaminar embryonic disc.

The two layers of the bilaminar embryonic disc are:
1.  **Epiblast (Primary Ectoderm)**: 
    *   Consists of a thick layer of high columnar cells.
    *   Located on the dorsal aspect (facing the newly forming amniotic cavity).
    *   *Significance*: The epiblast is the ultimate source of all three definitive germ layers of the [[Human Chorionic Gonadotropin|fetus]].
2.  **Hypoblast (Primary Endoderm)**: 
    *   Consists of a thin layer of small cuboidal cells.
    *   Located on the ventral aspect (facing the blastocyst cavity, which will become the yolk sac).

### Formation of Extraembryonic Cavities

Simultaneous with the formation of the bilaminar embryonic disc, two major cavities develop from the layers of the inner cell mass:

*   **Amniotic Cavity**: Fluid accumulates between the cells of the epiblast, creating a space that rapidly enlarges. A layer of specialized cells called amnioblasts separates from the epiblast to form the amnion, which lines the roof of this cavity. 
*   **Yolk Sac**: Cells from the margins of the hypoblast migrate along the inner surface of the cytotrophoblast to form a thin membrane called the exocoelomic membrane (Heuser's membrane). This membrane, together with the hypoblast, encloses the primitive yolk sac.

---

### Gastrulation and the Trilaminar Embryonic Disc

During the third week of development, a pivotal process called gastrulation occurs. This transforms the bilaminar embryonic disc into a trilaminar embryonic disc, establishing the three definitive germ layers that will form all tissues and organs.

#### Steps of Gastrulation:
1.  **Formation of the Primitive Streak**: A linear band called the primitive streak appears on the dorsal surface of the epiblast, establishing the craniocaudal axis and bilateral symmetry of the embryo.
2.  **Invagination**: Epiblast cells migrate towards the primitive streak, detach, and slip beneath it (invagination).
3.  **Formation of Embryonic Endoderm**: The first invaginating cells displace the underlying hypoblast cells, completely replacing them to form the definitive embryonic endoderm.
4.  **Formation of Embryonic Mesoderm**: Subsequent migrating epiblast cells settle in the space between the newly formed embryonic endoderm and the overlying epiblast, creating the middle layer known as the embryonic mesoderm.
5.  **Formation of Embryonic Ectoderm**: The remaining cells that do not invaginate and stay in the epiblast layer become the definitive embryonic ectoderm.

---

### Derivatives of the Germ Layers

Once the trilaminar embryonic disc is established, organogenesis begins. Each germ layer differentiates into specific tissues and organ systems.

| Germ Layer | Major Derivatives and Tissues |
| :--- | :--- |
| **Embryonic Ectoderm** | [[Central nervous system]] (brain and spinal cord), [[peripheral nervous system]], [[epidermis]] of the skin, [[hair]], [[Nail]], enamel of teeth, lens of the eye, [[pituitary gland]], mammary glands. |
| **Embryonic Mesoderm** | [[Physiological Anatomy of Skeletal Muscle\|Skeletal muscle]], smooth muscle, [[cardiac muscle]], cartilage, bone, connective tissue, [[Omega-3 Fatty Acid#Cardiovascular System\|cardiovascular system]] (heart and blood vessels), blood cells, kidneys, gonads (ovaries and testes), [[spleen]]. |
| **Embryonic Endoderm** | Epithelial lining of the [[Right-Sided Heart Failure#Gastrointestinal Tract\|gastrointestinal tract]] and respiratory tract, parenchyma of the liver and [[pancreas]], [[thyroid gland]], [[parathyroid glands]], lining of the [[urinary bladder]]. |

#### **Mnemonic for Germ Layer Derivatives:**
To easily remember what each germ layer forms, think of their functional “personality”:
*   **Ectoderm = Attract-o-derm**: Things that make you attractive to the outside world (Skin, hair, nails, enamel) and the brains to interact with it (Central and peripheral nervous system).
*   **Mesoderm = Means-o-derm**: The "means" to move around and circulate (Muscles, bones, cartilage, cardiovascular system, kidneys, blood).
*   **Endoderm = End-o-derm (Inner-derm)**: Your innermost tubular structures and organs connected to them (GI tract lining, respiratory tract lining, liver, pancreas).

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
