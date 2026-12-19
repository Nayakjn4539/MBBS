---
status: pending
tags: []
subject: Obstetrics
topic: Fundamentals Of Reproduction
up: 15
---

# Morula

### Definition and Formation
The morula is a solid ball of cells resulting from the early mitotic divisions of a fertilized ovum. It represents a vital transitional stage in early embryonic development. 
*   **Timeline**: The morula typically reaches the **16-cell stage** and enters the uterine cavity on the **4th day** following [[fertilization]].
*   **Transition**: By the **5th day**, the morula develops into a fluid-filled [[blastocyst]].

*(Note: Detailed embryological mechanisms described below incorporate general medical knowledge outside the provided sources and should be independently verified.)*

### Cellular Composition and Structure
Following fertilization, the single-celled zygote undergoes rapid mitotic divisions known as cleavage. The cells formed by these divisions are called blastomeres. 
*   **Constraint**: The total size of the embryo does not increase during this stage because it remains encased within the rigid glycoprotein shell known as the zona pellucida.
*   **Inner Cell Mass**: The centrally located blastomeres within the morula. These cells will eventually become the embryoblast (the definitive embryo).
*   **Outer Cell Mass**: The peripherally located blastomeres. These will differentiate into the [[trophoblast]], which eventually forms the placenta and fetal membranes.

### Transport and Journey
*   **Origin**: The initial cleavage divisions occur as the embryo travels through the fallopian tube.
*   **Propulsion**: The combined action of ciliary beating of the tubal epithelium and muscular peristalsis of the tubal wall propels the developing morula forward.
*   **Arrival**: The morula completes its tubal transit and enters the uterine cavity exactly on the 4th day.

> [!warning] Diagram Alert
> flowchart showing the timeline from fertilization in the fallopian tube to zygote cleavage, 16-cell morula formation, tubal transport, entry into the uterine cavity on day 4, and transition to blastocyst on day 5

### Morphological Changes: Compaction
Before the morula can evolve into a blastocyst, a critical structural change known as **compaction** takes place.
*   **Cellular Adhesion**: The outer blastomeres maximize their surface contact with one another, forming strong tight junctions. 
*   **Internal Isolation**: This tight cellular seal effectively isolates the inner blastomeres from the external environment.
*   **Cavitation**: As the morula reaches the uterine cavity, fluid begins to pass through the zona pellucida into the intercellular spaces of the inner cell mass. This fluid coalesces to form a single cavity called a blastocele, marking the definitive transition to the blastocyst stage on the 5th day.

### Summary Timetable of Early Reproduction
| Developmental Event | Timeline | Anatomic Location |
| :--- | :--- | :--- |
| Fertilization | '0' hour | Ampulla of the fallopian tube |
| 16-cell stage (Morula) | 4th day | Enters the uterine cavity |
| Blastocyst formation | 5th day | Free-floating in the uterine cavity |
| Interstitial [[implantation]] | 7th day | Penetrates the uterine endometrium |

### Mnemonic
To easily remember the chronological sequence of early embryonic stages from fertilization to implantation:
**"Zebra Makes Big Imprints"**
*   **Z**ygote (Days 1–3: cleavage in the tube)
*   **M**orula (Day 4: enters the uterus)
*   **B**lastocyst (Day 5: cavity forms)
*   **I**mplantation (Day 7: embeds in the decidua)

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
