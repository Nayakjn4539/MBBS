---
status: pending
tags: []
subject: Physiology
topic: Breast Development And Lactation
up: 1082
---

# Lactational Amenorrhea

**Lactational amenorrhea** is the temporary absence of [[menstruation]] and [[ovulation]] that occurs in a woman during the period of intensive breastfeeding (lactation) following [[parturition]]. 

#### Mechanism of Action (Neuroendocrine Reflex)
The physiological basis of lactational amenorrhea depends on the suppressive effects of [[Prolactin]] on the hypothalamo-pituitary-gonadal axis. 

1. **Suckling Stimulus:** Regular suckling by the infant stimulates [[mechanoreceptors]] in the nipple. 
2. **Neural Transmission:** Sensory signals are transmitted to the Adrenal Gland.
3. **Hormonal Surge:** The hypothalamus decreases the release of [[Dopamine Precursor - Levodopa|Dopamine]] (Prolactin-Inhibiting Hormone) and increases Prolactin-releasing factors, leading to a surge of **Prolactin** secretion from the lactotrophs of the anterior pituitary.
4. **GnRH Inhibition:** High levels of circulating Prolactin directly inhibit the pulsatile secretion of **[[Gonadotropin-Releasing Hormone]] (GnRH)** from the hypothalamus.
5. **Gonadotropin Suppression:** Decreased GnRH leads to the suppression of **[[Follicle-Stimulating Hormone]] (FSH)** and **[[Luteinizing Hormone#Luteinizing Hormone|Luteinizing Hormone]] (Luteinizing Hormone)** production from the anterior pituitary.
6. **Ovarian Inactivity:** Without the Luteinizing Hormone and adequate FSH levels, follicular development halts, leading to **anovulation** (absence of ovulation) and the cessation of the [[menstrual cycle]] ([[amenorrhea]]).

> [!warning] Diagram Alert
> Flowchart illustrating the neuroendocrine reflex of suckling leading to increased prolactin, subsequent inhibition of GnRH, decreased FSH/LH, and resulting anovulation

#### Role in [[Human Immunodeficiency Virus#Contraception|Contraception]] ("Nature's Contraceptive")
The state of lactational amenorrhea acts as a natural biological method of birth control, often referred to as the **Lactational Amenorrhea Method (LAM)**. 

*   **Effectiveness:** It is highly effective (acts as an effective contraception for about 3 to 6 months postpartum) *only* if breastfeeding is exclusive, frequent, and occurs round-the-clock.
*   **Limitation:** It is not considered a reliable long-term family planning method. Once the frequency of nursing decreases, Prolactin levels fall, GnRH pulsatility resumes, and ovulation can return unpredictably (often before the first postpartum menstruation occurs).

#### Hormonal Profile Comparison

| Hormone | Normal Menstrual Cycle | Lactational Amenorrhea |
| :--- | :--- | :--- |
| **Prolactin** | Normal / Baseline | **Markedly Elevated** |
| **GnRH** | Normal, Pulsatile | **Suppressed** |
| **FSH & LH** | Cyclical peaks (LH surge) | **Suppressed** (No cyclic peaks) |
| **[[Estrogen]]** | Cyclical rise | **Low** |
| **[[Progesterone]]** | High in luteal phase | **Low** |

#### Clinical Correlates & Applied Aspects
*   *[[Pharmacology/Jignotes/Anterior Pituitary Hormones/Hyperprolactinemia]]]:** Pathological elevation of Prolactin (e.g., due to a prolactinoma or anterior pituitary adenoma) mimics the physiological state of lactation. 
*   **Amenorrhea-Galactorrhea Syndrome:** This condition (also known as Chiari-Frommel syndrome when it persists after pregnancy) presents with inappropriate milk secretion (galactorrhea) and infertility/amenorrhea due to the exact same mechanism of GnRH suppression. 
*   **Treatment:** Dopamine agonists (like [[Bromocriptine]]) are used to suppress Prolactin secretion, thereby restoring the menstrual cycle and fertility.

#### Mnemonic
To remember the mechanism of how prolactin halts the menstrual cycle, think of **PROLACTIN**:
*   **P**revents
*   **R**elease
*   **O**f
*   **L**H
*   **A**nd
*   **C**auses
*   **T**emporary
*   **I**nfertility
*   **N**aturally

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
