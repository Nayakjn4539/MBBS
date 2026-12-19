---
status: pending
tags: []
subject: Physiology
topic: Male Reproductive System
up: 1004
---

# Spermiogenesis

**Spermiogenesis** is the final phase of [[spermatogenesis]] where haploid spermatids undergo extensive structural and morphological changes to mature into highly specialized, motile spermatozoa (sperm cells). No further cell division (mitosis or meiosis) occurs during this phase. 

#### **Key Structural Changes During Spermiogenesis**
The transformation from a round, unspecialized spermatid to a streamlined spermatozoon involves several critical modifications, enabling the cell to survive the acidic vaginal pH and successfully fertilize an ovum.

*   **Reduction in Cytoplasm:** The excess cytoplasm is shed as residual bodies. These shed materials are phagocytosed and digested by the supporting [[Sertoli cells]].
*   **Condensation and Elongation of the Nucleus:** The nucleus condenses, elongates, and compacts its [[DNA]] (chromatin) to form the sperm head. 
*   **Formation of the Acrosome:** A thick cap called the acrosome (or acrosomal cap) forms over the anterior two-thirds of the head. 
    *   It is derived mainly from the [[Golgi apparatus]].
    *   It acts as a lysosome-like organelle packed with proteolytic enzymes like hyaluronidase and acrosin, which are essential for penetrating the zona pellucida of the ovum during [[fertilization]].
*   **Formation of the Middle Piece (Mitochondrial Sheath):** [[Mitochondria]] migrate and wrap tightly in a spiral sheath around the proximal portion of the axial filament (axoneme). This supplies the large amounts of ATP required for flagellar movement.
*   **Development of the Tail (Flagellum):** Centrioles move to the opposite pole of the developing acrosome to organize the [[microtubules]] (9+2 arrangement) that will form the axial filament of the tail.

> [!warning] Diagram Alert
> stages of spermiogenesis showing the morphological transformation of a round spermatid into a mature spermatozoon, highlighting the formation of the acrosome, mitochondrial sheath, and tail

---

#### **Structure of a Mature Spermatozoon**
The newly formed mature sperm is a motile cell, rich in DNA, measuring about 65 Âµm long, and is divided into four main functional zones:

| Part | Description & Function |
| :--- | :--- |
| **Head** | Contains the highly condensed [[nucleus]] covered by the enzyme-rich acrosome. Essential for delivering genetic material and penetrating the ovum. |
| **Neck** | The narrow junction connecting the head to the middle piece; contains the centrioles. |
| **Middle Piece** | Contains a dense spiral sheath of mitochondria surrounding the axial filament. Acts as the "powerhouse" providing energy (ATP) for sperm motility. |
| **Tail (Flagellum)** | Composed of a principal piece and an end piece containing microtubules. Facilitates highly motile, twisting movements driven by the CatSper protein (a specialized calcium channel in the sperm membrane). |

---

#### **Spermiation**
Following the completion of **spermiogenesis**, the mature spermatozoa are detached from the Sertoli cells and released into the lumen of the seminiferous tubules. 
*   This release process is termed **[[Spermatogenesis#Spermiation|spermiation]]**.
*   Sertoli cells facilitate this by secreting fluid that helps wash the immotile spermatozoa into the rete testis and eventually to the epididymis, where they are stored and undergo further maturation (such as acquiring motility).
*   During this detachment, Sertoli cells also secrete plasminogen activator, which converts to Fibrinolytics (a proteolytic enzyme) to assist in severing the physical attachments between the sperm and the sustentacular cells.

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
