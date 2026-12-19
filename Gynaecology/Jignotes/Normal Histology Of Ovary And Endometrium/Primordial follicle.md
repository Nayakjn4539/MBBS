---
status: pending
tags: []
subject: Gynaecology
topic: Normal Histology Of Ovary And Endometrium
up: 16
---
### Primordial Follicle

The **primordial follicle** represents the fundamental functional unit of the ovary and constitutes the resting pool of oocytes established during fetal life. It is the earliest stage of follicular development.

#### **Definition and Formation**
*   **Formation:** Primordial follicles are formed during intrauterine life. No new follicles are formed after birth.
*   **Structure:** It consists of a **primary oocyte** arrested in the first meiotic division, surrounded by a single layer of flattened **follicular cells** (pre-granulosa cells).
*   **Location:** These follicles are densely packed in the **ovarian cortex**, just beneath the tunica albuginea.

#### **The Primary Oocyte**
*   **Origin:** Derived from **primordial germ cells** that migrate from the yolk sac to the genital ridge.
*   **Meiotic Arrest:** The oocyte initiates meiosis but becomes arrested in the **Diplotene stage** of **Prophase I** of meiosis.
*   **Duration:** This arrest persists from late fetal life until the follicle is recruited for ovulation (which can be up to 50 years later).
*   **Completion of Meiosis I:** Occurs only at the time of the **[[Luteinizing Hormone#Luteinizing Hormone|Luteinizing Hormone]]** just prior to ovulation, extruding the first polar body.

#### **Ovarian Reserve and Attrition**
The number of primordial follicles represents the **ovarian reserve**. There is a continuous process of **atresia** (degeneration) starting from intrauterine life.

| **Stage of Life** | **Approximate Number of Follicles** |
| :--- | :--- |
| **Intrauterine Life (5 months)** | 7 Million (Maximum) |
| **At Birth** | 2 Million |
| **At Puberty** | 400,000 (4 Lakhs) |
| **At Menopause** | < 10,000 |

*   **Total Ovulatory Events:** During the entire reproductive lifespan of a female, only about **400-500** follicles successfully ovulate. The vast majority (>99.9%) undergo atresia.

> [!warning] Diagram Alert
> Drawing of a Primordial Follicle showing a central primary oocyte with a large nucleus (germinal vesicle) surrounded by a single layer of flattened squamous follicular cells and a basement membrane

#### **Clinical Significance**
*   **Menopause:** Occurs when the pool of primordial follicles is exhausted (<1,000-10,000 remaining).
*   **Primary Ovarian Insufficiency (POI):** Depletion of the primordial follicle pool before the age of 40.
*   **Folliculogenesis:** The transition from a primordial follicle to a primary follicle involves the transformation of the flattened follicular cells into cuboidal **[[granulosa cells]]**. This initial recruitment is generally considered gonadotropin-independent.

### **Mnemonic for Meiotic Arrest**
**P**rimary Oocyte arrests in **P**rophase I (**P** for **P**).
**S**econdary Oocyte arrests in **M**etaphase II (**S** for **S**econd? No, recall **S**econdary = **M**etaphase â€” Think **S**top at **M**etaphase).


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
