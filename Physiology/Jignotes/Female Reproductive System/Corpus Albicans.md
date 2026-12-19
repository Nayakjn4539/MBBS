---
status: pending
tags: []
subject: Physiology
topic: Female Reproductive System
up: 1027
---

# Corpus Albicans

### Overview of the Corpus Albicans

The corpus albicans (Latin for "white body") is a dense, fibrotic mass of scar tissue located within the ovary. It represents the final stage in the life cycle of an unfertilized ovarian follicle, formed by the structural and functional regression of the [[corpus luteum]]. 

### Formation Process: Luteolysis
The transition from an active endocrine structure to an inactive scar is a critical component of the normal ovarian cycle.

*   **Absence of Fertilization:** If the released ovum is not fertilized, there is no production of [[human chorionic gonadotropin]] (hCG) by a developing embryo to rescue the corpus luteum.
*   **Structural Degeneration:** Without trophic support, the corpus luteum undergoes apoptosis and structural degeneration, a process termed luteolysis. 
*   **Timeline:** This regression typically begins around the 24th to 28th day of a standard 28-day [[menstrual cycle]] (most distinctly around the 26th day). 
*   **Tissue Replacement:** The lipid-rich, yellow luteal cells are gradually phagocytosed by macrophages and replaced by pale, acellular connective tissue, officially forming the corpus albicans.

> [!warning] Diagram Alert
> Flowchart showing the life cycle of a follicle from the preovulatory follicle to the corpus hemorrhagicum, corpus luteum, and its ultimate regression into the corpus albicans, correlating with the days of the menstrual cycle

### Hormonal Consequences of Formation
The conversion into the corpus albicans is not just an anatomical change; it dictates the hormonal shifts that end one cycle and begin another.

1.  **Decline in Ovarian Hormones:** As the glandular tissue of the corpus luteum dies off, its capacity for [[steroidogenesis]] ceases, leading to a precipitous drop in the circulating levels of [[progesterone]] and [[estrogen]].
2.  **Menstruation Trigger:** The sudden withdrawal of progesterone and estrogen destabilizes the stratum functionale (the superficial 2/3 of the endometrium). This leads to intense vasoconstriction of the spiral arteries, tissue ischemia, necrosis, and the subsequent shedding of the uterine lining, clinically recognized as [[menstruation]].
3.  **Removal of Feedback Inhibition:** During its active phase, the corpus luteum secretes [[inhibin]] and progesterone which suppress the Adrenal Gland and anterior pituitary. The formation of the corpus albicans ends this suppression. 
4.  **Initiation of a New Cycle:** The relief of negative feedback allows for the renewed pulsatile release of [[gonadotropin-releasing hormone]] (GnRH), triggering the secretion of [[follicle-stimulating hormone]] (FSH) and [[luteinizing hormone]] ([[Luteinizing Hormone#Luteinizing Hormone|Luteinizing Hormone]]) to recruit a new cohort of follicles.

### Comparison: Corpus Luteum vs. Corpus Albicans

| Feature | Corpus Luteum | Corpus Albicans |
| :--- | :--- | :--- |
| **Meaning** | "Yellow body" | "White body" |
| **Structure** | Highly vascularized, lipid-rich glandular tissue | Avascular, dense, fibrotic scar tissue |
| **Primary Function** | Secretes high levels of progesterone, estrogen, and inhibin | Inactive; marks the end of the luteal phase |
| **Cycle Phase** | Mid-to-late luteal phase (Days 15-24) | End of luteal phase/onset of menstruation (Days 24-28+) |
| **Fate if Fertilized** | Maintained by hCG for early pregnancy | Does not form (until after pregnancy ends) |

### Easy Memory Mnemonic
To remember the sequence and function of these structures, just remember:
*   **L**uteum = **L**iving and active (secreting hormones).
*   **A**lbicans = **A**shes (the dead, white scar tissue left behind after the fire of the cycle burns out).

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
