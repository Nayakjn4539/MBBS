---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 159
---

# Fertilization

### Definition and Key Concepts
Fertilization is the process of fusion of two highly specialized, mature, haploid germ cells (an ovum and a spermatozoon) resulting in the formation of a most unspecialized, diploid, single cell known as the zygote. It is fundamentally the antithesis of cell division, as it unites two haploid pronuclei to restore the diploid state, subsequently initiating rapid mitotic cell divisions.

*   **Site of Fertilization:** The process primarily takes place in the ampulla, which is the widest and lateral one-third of the uterine tube (Fallopian tube).
*   **Viability of Gametes:** The released ovum remains viable for only 24 to 48 hours following ovulation; if fertilization does not occur within this window, it degenerates. spermatozoa remain viable in the female reproductive tract for approximately 48 hours.

### Stages of Fertilization
The complex process of fertilization can be broadly divided into three major stages:

#### 1. Approximation of Gametes
This stage involves the transport of both the spermatozoon and the ovum to the ampulla of the uterine tube.
*   **Sperm Transport:** semen (seminal fluid) acts as the transport medium. A normal ejaculation contains about 2–3 ml of semen with roughly 100 million spermatozoa per ml. Secretions from the [[seminal vesicle]] provide fructose for energy, while the overall alkaline pH (7.2–7.6) ensures sperm survival.
*   **Capacitation:** Before a sperm can fertilize an ovum, it must undergo a maturation process called capacitation within the female reproductive tract. This involves the removal of a glycoprotein coat and seminal plasma proteins from the acrosomal cap, granting the sperm hyperactivated motility and the ability to undergo the acrosome reaction.

#### 2. Contact and Fusion of Gametes
For successful fertilization, the capacitated spermatozoon must penetrate three distinct barriers surrounding the ovum:

| Barrier | Description | Penetration Mechanism |
| :--- | :--- | :--- |
| **Corona radiata** | Outermost layer of follicular cells surrounding the oocyte. | Sperm motility and release of acrosomal enzymes (e.g., hyaluronidase). |
| **Zona pellucida** | Specialized extracellular matrix/glycoprotein layer. | Acrosome reaction releases acrosin to digest a path through the matrix. |
| **Vitelline membrane** | The cell membrane of the secondary oocyte. | Sperm-egg binding and fusion of the cell membranes. |

*   **Acrosome reaction:** The release of proteolytic enzymes (like acrosin and hyaluronidase) from the acrosome of the sperm, allowing it to digest its way through the protective layers of the ovum.
*   **Zona reaction:** Once a single sperm penetrates the zona pellucida and fuses with the vitelline membrane, physical and chemical changes occur in the zona pellucida that render it impermeable to other sperm. This critical reaction prevents polyspermy.

> [!warning] Diagram Alert
> stages of fertilization showing sperm penetrating corona radiata and zona pellucida

#### 3. Post-Fusion Events and Pronuclei Formation
*   **Completion of Meiosis II:** The entry of the spermatozoon serves as a signal for the secondary oocyte to complete its second meiotic division. This results in the formation of a mature ovum and the extrusion of the second polar body into the perivitelline space.
*   **Formation of Pronuclei:** The chromosomal material of the ovum decondenses to form the female pronucleus. Simultaneously, the head of the sperm swells and transforms into the male pronucleus, while its tail and middle piece detach and degenerate.
*   **Fusion:** The nuclear membranes of both pronuclei break down, and their chromosomes intermingle. The 23 chromosomes from the male and the 23 chromosomes from the female pair up, restoring the diploid number of 46 chromosomes (23 pairs).

### Results of Fertilization
The fusion of the gametes leads to several critical biological outcomes:

| Outcome | Clinical/Embryological Significance |
| :--- | :--- |
| **Completion of Meiosis II** | The secondary oocyte finally completes its maturation, shedding the second polar body. |
| **Restoration of Diploidy** | The fusion of two haploid pronuclei restores the normal diploid chromosome number (46, XX or 46, XY). |
| **Determination of Genetic Sex** | The sex of the new individual is determined at the moment of fertilization based on whether the fertilizing sperm carries an X or a Y chromosome. |
| **Establishment of Embryonic Axis** | The point of sperm entry helps to define the future axis of the developing embryo. |
| **Initiation of Cleavage** | Fertilization triggers rapid, repeated mitotic cell divisions of the zygote, propelling the developmental process forward. |

**Mnemonic to remember the Results of Fertilization:**
**C**ute **R**hinos **S**eek **A**wesome **I**ce 
*   **C**ompletion of second meiotic division
*   **R**estoration of diploid chromosomes
*   **S**ex determination
*   **A**xis of the embryo defined
*   **I**nitiation of cleavage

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
