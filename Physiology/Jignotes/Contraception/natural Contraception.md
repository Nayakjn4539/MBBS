---
status: pending
tags: []
subject: Physiology
topic: Contraception
up: 1084
---

# natural Contraception

### Natural Methods of Contraception

Natural contraception (also known as behavioral methods) refers to techniques used to prevent pregnancy that do not rely on medications, physical devices, or surgical interventions. These methods are based on physiological changes during the [[menstrual cycle]] or behavioral modifications during coitus. 

#### 1. Total Abstinence
*   **Mechanism:** Complete avoidance of sexual intercourse.
*   **Effectiveness:** It is the only 100% effective method of contraception to avoid pregnancy and provides complete protection against [[sexually transmitted diseases]] (STDs).

#### 2. Calendar Method / Rhythm Method (Fertility Awareness)
*   **Mechanism:** Involves periodic abstinence or avoiding coitus during the fertile period (the "unsafe period").
*   **Identifying the Fertile Period:**
    *   [[Ovulation]] typically takes place around the 14th day (14 Â± 2 days) of a standard 28-day menstrual cycle.
    *   The fertile period extends from **3 to 4 days before ovulation** until **3 to 4 days after ovulation**. 
    *   Coitus during this window has a high probability of resulting in pregnancy. 
*   **The Safe Period:** The remainder of the menstrual cycle outside the fertile period is considered the safe period for sexual contact.
*   **Failure Rate:** Highly variable. While theoretical failure rates are cited around 6%, typical use failure rates can be as high as **20% to 30%** due to cycle irregularities and miscalculations.

> [!warning] Diagram Alert
> A 28-day menstrual cycle timeline indicating the safe periods, the ovulation day (Day 14), and the fertile/unsafe window surrounding ovulation

#### 3. [[Coitus Interruptus]] (Withdrawal Method)
*   **Mechanism:** The physical withdrawal of the penis from the [[vagina]] right before [[ejaculation]] occurs during coitus.
*   **Disadvantages:** 
    *   Requires immense self-control and precise timing.
    *   Even a single drop of pre-ejaculatory semen can contain enough spermatozoa to cause pregnancy.
*   **Failure Rate:** Similar to the rhythm method, typical failure rates are very high, ranging from **20% to 30%** in general practice (though perfectly timed theoretical use may yield lower failure rates around 4%).

#### 4. [[Breast Feeding]] / Lactational Amenorrhea Method (LAM)
*   **Mechanism:** Utilizing the natural postpartum anovulatory state induced by active [[Physiology of Lactation|lactation]].
*   **Physiological Basis:** 
    *   Suckling by the infant stimulates the release of [[Prolactin]] from the anterior pituitary.
    *   High levels of Prolactin inhibit the secretion of [[Gonadotropin-releasing hormone]] (GnRH) from the [[Adrenal Gland\|hypothalamus]].
    *   Decreased GnRH leads to suppression of [[Follicle-stimulating hormone]] (FSH) and [[Luteinizing hormone]] ([[Luteinizing Hormone#Luteinizing Hormone|Luteinizing Hormone]]).
    *   Without FSH and LH, there is no ovulation and no [[menstruation]] (hence, [[Lactational amenorrhea]]).
*   **Effectiveness:** It is an effective form of contraception for **3 to 5 months** postpartum, provided the mother is exclusively and frequently breastfeeding around the clock.

---

### Summary Table of Natural Contraceptive Methods

| Method | Mechanism of Action | Advantages | Disadvantages & Failure Rates |
| :--- | :--- | :--- | :--- |
| **Total Abstinence** | Complete avoidance of sexual intercourse | 100% effective, prevents STDs | Requires total behavioral compliance |
| **Calendar Method** | Abstinence during the 3-4 days before and after ovulation | No side effects, completely natural | High failure rate (20-30%), relies on a highly regular menstrual cycle |
| **Coitus Interruptus** | Withdrawal of the penis prior to ejaculation | Readily available, zero cost | High failure rate (20-30%), pre-ejaculatory semen can cause pregnancy |
| **Lactational Amenorrhea** | High Prolactin inhibits GnRH, FSH, and LH, preventing ovulation | Natural postpartum benefit, promotes mother-child bonding | Only effective for 3-5 months; requires exclusive breast feeding |

---

### Mnemonic for Natural Contraceptive Methods

To easily remember the four major natural behavioral methods, think of the **"A B C"**s of natural family planning:

*   **A** - **A**bstinence
*   **B** - **B**reastfeeding (Lactational Amenorrhea)
*   **C** - **C**alendar method
*   **C** - **C**oitus interruptus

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
