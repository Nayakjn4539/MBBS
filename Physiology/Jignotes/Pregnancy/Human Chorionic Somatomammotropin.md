---
status: pending
tags: []
subject: Physiology
topic: Pregnancy
up: 1069
---

# Human Chorionic Somatomammotropin

### Human Chorionic Somatomammotropin (hCS)

**Human Chorionic Somatomammotropin (hCS)**, also widely known as **Human placental lactogen (hPL)**, is a vital polypeptide hormone produced during pregnancy. It plays a crucial role in altering maternal [[Cellular Metabolism|metabolism]] to ensure adequate fetal nutrition and prepares the mother's body for postpartum feeding.

#### Source and Secretion
*   **Site of Synthesis:** hCS is secreted exclusively by the **syncytiotrophoblast** of the placenta.
*   **Secretion Pattern:** The concentration of hCS in maternal blood rises progressively and continuously throughout the weeks of gestation, peaking near term. 

> [!warning] Diagram Alert
> Line graph showing the progressive rise of human chorionic somatomammotropin levels in maternal blood throughout the 40 weeks of gestation

#### Physiological Actions
The primary physiological actions of hCS are targeted towards shifting maternal metabolic pathways and preparing for breastfeeding. These functions include:

1.  **Effects on Mammary Glands (Lactogenic Action)**
    *   Acting in synergy with [[estrogen]], [[progesterone]], and [[prolactin]], hCS stimulates the progressive enlargement of the mammary glands.
    *   It induces and prepares the glandular tissues for [[Physiology of Lactation|lactation]].

2.  **Effects on Fetal Growth (Anabolic Action)**
    *   hCS promotes the anabolism of [[Protein|proteins]].
    *   It facilitates the accumulation of these proteins in fetal tissues, which directly contributes to overall fetal growth.

3.  **Effects on Maternal [[Metabolic Profile of Adipose Tissue#Carbohydrate Metabolism|Carbohydrate Metabolism]] (Anti-Insulin Effect)**
    *   hCS reduces the peripheral utilization of [[glucose]] in the mother.
    *   By creating a state of mild maternal [[Metabolic Syndrome\|insulin resistance]], it ensures that a large quantity of glucose remains circulating in the maternal bloodstream, making it readily available to cross the placenta and nourish the growing [[Human Chorionic Gonadotropin|fetus]].

4.  **Effects on Maternal [[Lipids|Lipid Metabolism]] (Lipolytic Action)**
    *   To compensate for the reduced glucose utilization, hCS mobilizes fat from maternal adipose tissue.
    *   This provides maternal tissues with free fatty acids as an alternative source for **maternal energy**, sparing the precious glucose solely for fetal consumption.

#### Easy to Remember Mnemonic
To quickly recall the actions of **Human Chorionic Somatomammotropin**, remember the acronym **FARM**:
*   **F** - **Fetal growth** (via protein anabolism)
*   **A** - **Adipose tissue** mobilization (lipolysis for maternal energy)
*   **R** - **Reduced** glucose utilization in the mother
*   **M** - **Mammary gland** enlargement (induces lactation)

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
