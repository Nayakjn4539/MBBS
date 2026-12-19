---
status: pending
tags: []
subject: Pharmacology
topic: Uterine Stimulants And Relaxants
up: 324
---

# Prostaglandins in Obstetrics

Prostaglandins are a class of autacoids that act as powerful [[uterine stimulants]] (also known as [[oxytocics]] or ecbolics). They play a pivotal role in the physiological initiation of labor and are utilized pharmacologically in various obstetric indications to stimulate the myometrium.

#### Types of Prostaglandins Used in Obstetrics

*Mnemonic to remember Prostaglandin classes:*
*   **M**isoprostol = PGE**1** (**M1**so)
*   **D**inoprostone = PGE**2** (**Di** = 2)
*   **C**arboprost = PG**F2Î±** (**Carbo** = Force)

| Drug | Prostaglandin Class | Primary Obstetric Uses |
| :--- | :--- | :--- |
| **[[Misoprostol]]** | Prostaglandin E1 analogue (PGE1) | Cervical ripening, Medical abortion, [[Postpartum hemorrhage]] ([[Postpartum Hemorrhage\|PPH]]) prophylaxis and treatment |
| **Dinoprostone** | Prostaglandin E2 analogue (PGE2) | Cervical ripening, Induction of labour |
| **Carboprost** | Prostaglandin F2Î± analogue (PGF2Î±) | Postpartum hemorrhage (PPH), Myometrial contraction |

> [!warning] Diagram Alert
> Table or flowchart mapping endogenous arachidonic acid pathways leading to the synthesis of PGE2 and PGF2a and their specific physiological effects on the myometrium

#### Major Clinical Indications

**1. Cervical Ripening and Induction of Labour**
*   **Mechanism:** Prostaglandins soften the cervix and facilitate its dilation, helping in its ripening before delivery. They also promote uterine contractions.
*   **Drug of Choice:** **Misoprostol** is the drug of choice for cervical ripening.
*   **Dosing for Ripening:** Misoprostol is typically administered off-label either orally (100 Î¼g) or vaginally (25 Î¼g) to induce ripening.

**2. Prevention and Treatment of Postpartum Hemorrhage (PPH)**
*   **Role:** Used to induce sustained myometrial contraction to stop bleeding after delivery.
*   **Misoprostol Dosing:**
    *   *Prevention:* 600 Âµg administered orally.
    *   *Treatment:* 800 Âµg administered sublingually.
*   **Alternative:** **Carboprost** is also utilized in the management of PPH.

**3. Medical Abortion**
*   **Combination Therapy:** Misoprostol is commonly used in combination with **[[Corticosteroid Antagonists#Mifepristone|mifepristone]]** (an antiprogestin) to induce early [[abortion]].

#### Adverse Effects
While highly effective, the use of prostaglandins in obstetrics requires careful monitoring due to potentially severe adverse effects:
*   **Uterine hyperstimulation**: Overstimulation of the myometrium which can compromise fetal blood flow or lead to uterine tetany.
*   **[[Uterine rupture]]**: A rare but life-threatening complication, especially possible if severe hyperstimulation occurs.
*   **Gastrointestinal Effects:** Abdominal cramps, [[Epidemiology & control of acute diarrheal disease|diarrhea]], and nausea are highly common (especially seen with misoprostol) due to the widespread effects of prostaglandins on the gut.

#### Contraindications and Precautions
*   **Prior [[Cesarean section]]** or major uterine surgery (carries a high risk of uterine rupture).
*   **[[Cephalopelvic disproportion]]**.
*   **[[Placenta previa]]**.
*   *Interaction warning:* When using misoprostol for cervical ripening, it must be discontinued for at least 3 hours before initiating **[[oxytocin]]** therapy to avoid extreme uterine hyperstimulation.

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
