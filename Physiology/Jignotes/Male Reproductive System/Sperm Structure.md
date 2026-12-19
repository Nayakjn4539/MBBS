---
status: pending
tags: []
subject: Physiology
topic: Male Reproductive System
up: 1005
---

# Sperm Structure

### STRUCTURE OF A SPERM (SPERMATOZOON)

A mature spermatozoon is a highly specialized, motile male gamete that is rich in [[DNA]]. It measures approximately 65 Âµm in length and 2 Âµm in diameter. Structurally, it is divided into four distinct regions: the head, neck, middle piece, and tail.

> [!warning] Diagram Alert
> detailed structural anatomy of a mature spermatozoon showing the head with acrosome, neck, middle piece with spiral mitochondria, and the flagellar tail

#### 1. The Head
*   **Nucleus:** The center of the head contains a prominent [[nucleus]] where the genetic material is highly condensed with chromatin. 
*   **Acrosome:** Covering the anterior two-thirds of the head is a thick, cap-like structure called the acrosome. 
    *   It is a lysosome-like organelle derived from the [[Golgi apparatus]].
    *   It is rich in powerful proteolytic enzymes, primarily hyaluronidase, acrosin, neuraminidase, and esterases.
    *   **Function:** These enzymes are essential for the [[acrosomal reaction]], allowing the sperm to depolymerize hyaluronic acid, digest the surrounding granulosa cells, and successfully penetrate the zona pellucida of the ovum during [[fertilization]].

#### 2. The Neck
*   The neck is a very short, narrow junction that connects the head to the middle piece. 
*   It contains centrioles that are critical for organizing the microtubules of the flagellum.

#### 3. The Middle Piece
*   **Mitochondrial Sheath:** Contains numerous [[mitochondria]] arranged tightly in a spiral sheath.
*   **Axial Filament:** The core consists of a long axial filament made of [[microtubules]] in a classic 9+2 arrangement (nine peripheral doublets surrounding a central pair).
*   **Function:** The mitochondria generate large amounts of [[Adenosine Triphosphate|ATP]], providing the required energy for the flagellar tail movement and maintaining sperm motility as it navigates the female genital tract.

#### 4. The Tail (Flagellum)
*   **Components:** Divided into the principal piece and the end piece. 
*   **Axoneme:** The long axial filament extends from the middle piece to form the axoneme in the tail.
*   **Motility Mechanism:** The tail performs a highly motile, twisting, and whip-like movement that propels the sperm forward. 
*   **CatSper Protein:** The membrane of the tail contains the CatSper protein, a specialized calcium channel. Calcium influx through this channel is critical for the hyperactivated, forward progressive motility of the sperm required to reach the ovum.

---

### Mnemonic for Sperm Structure

**HMT** - **H**ead, **M**iddle, **T**ail
*   **H**ead: **H**eredity (DNA) and **H**yaluronidase (inside the acrosome)
*   **M**iddle: **M**itochondria (provides the **M**otor power/ATP)
*   **T**ail: **T**ransport (twisting movement driven by the axoneme and CatSper protein)

---

### SPERM MATURATION & PREPARATION

Though fully formed structurally in the seminiferous tubules, the sperm undergoes further functional modifications before it can fertilize an egg:
*   **In the Epididymis:** Spermatozoa acquire forward progressive motility and are stored here (up to several weeks).
*   **Capacitation:** Once ejaculated into the female genital tract, sperm undergo further maturation. Inhibitory factors are washed away, the acrosome membrane weakens as cholesterol is removed, and cAMP-mediated calcium influx drastically increases sperm motility, prepping it for the acrosomal reaction.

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
