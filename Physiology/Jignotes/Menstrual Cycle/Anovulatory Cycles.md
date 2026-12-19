---
status: pending
tags: []
subject: Physiology
topic: Menstrual Cycle
up: 1050
---

# Anovulatory Cycles

### Definition and Overview
An anovulatory cycle is a menstrual cycle in which the [[ovaries]] fail to release an ovum (egg). While the individual may still experience bleeding, the hallmark of this cycle is the absence of [[ovulation]], which is strictly dependent on the presence of an [[Luteinizing Hormone#Luteinizing Hormone|Luteinizing Hormone]] driven by [[Gonadotropin-Releasing Hormone|GnRH]] and [[estrogen]] feedback. 

> [!warning] Diagram Alert
> Flowchart demonstrating the normal Hypothalamic-Pituitary-Ovarian axis versus the disrupted axis in anovulatory states

### Physiological Causes of Anovulation

Anovulation occurs naturally during specific life stages and conditions where the reproductive axis is purposefully suppressed.

| Physiological State | Endocrine Mechanism | Result |
| :--- | :--- | :--- |
| **Before Puberty** | Primordial follicles remain inactive. Increased [[inhibin]] levels lead to decreased [[gonadotropins]]. | No ovulation and no menstruation. |
| **Pregnancy** | Markedly increased [[human chorionic gonadotropin]] (HCG) causes profound negative feedback: $\downarrow$ GnRH $\rightarrow$ $\downarrow$ [[Follicle-Stimulating Hormone\|FSH]] & [[Luteinizing Hormone\|LH]]. | Suppression of follicular development and ovulation. |
| **Lactation** | Increased [[prolactin]] levels directly inhibit GnRH secretion $\rightarrow$ $\downarrow$ FSH & LH. | [[Lactational amenorrhea]] and suppression of ovulation. |
| **[[Menopause]]** | Exhaustion of follicles. The ovaries fail to respond to circulating FSH and LH. | Irregular anovulatory cycles leading to complete cessation of ovulation. |

> **Mnemonic:** To remember the normal physiological causes of anovulation, think **PPLM** (People Prefer Little Miracles):
> **P**re-puberty
> **P**regnancy
> **L**actation
> **M**enopause

### Pathological Causes of Anovulation

Disruptions anywhere along the hypothalamic-pituitary-ovarian axis or chromosomal anomalies can lead to anovulation, commonly presenting alongside [[amenorrhea]] (primary or secondary) or [[oligomenorrhea]].

#### Hypothalamic and Pituitary Disorders
*   **[[Kallmann Syndrome]] (Hypogonadotropic Hypogonadism):** 
    *   Congenital failure of GnRH neurons to migrate from the nose up the olfactory pathway to the Adrenal Gland. 
    *   Results in decreased circulating GnRH, leading to anovulation and [[anosmia]] (loss of smell).
*   *[[Pharmacology/Jignotes/Anterior Pituitary Hormones/Hyperprolactinemia]]]:** 
    *   Often caused by prolactin-secreting [[Pituitary Gland#Pituitary Adenomas|pituitary adenomas]]. 
    *   Excess prolactin suppresses gonadotropins ($\downarrow$ GnRH $\rightarrow$ $\downarrow$ FSH, LH), leading to anovulation, amenorrhea, and galactorrhea.

#### Ovarian and Genetic Disorders
*   **[[Turner Syndrome]] (Gonadal Dysgenesis):** 
    *   Chromosomal abnormality (45, XO).
    *   Characterized by ovarian dysgenesis, meaning no functional follicles are present to ovulate, leading to primary amenorrhea.
*   **[[Testicular Feminization Syndrome]] (Androgen Insensitivity Syndrome):**
    *   Genetic defect (XY fetus) causing insensitivity to [[androgens]].
    *   The patient appears female externally but lacks ovaries and a [[uterus]], possessing immature seminiferous tubules instead, making ovulation impossible.

### Key Mechanisms Preventing Ovulation
To understand why anovulation occurs, it is essential to trace the exact physiological failures blocking the release of the ovum:

1.  **Failure of the LH Surge:** In a normal cycle, an increase in estrogen (secreted by the developing follicle) triggers a positive feedback loop on days 12-14, causing an LH surge. Without adequate FSH to develop the follicle, or if GnRH pulsatility is absent, the LH surge never occurs.
2.  **Receptor Insensitivity:** In states like menopause, even if gonadotropins are highly elevated, the ovaries lack functional follicles with viable receptors to respond to the stimulation.
3.  **Suppression by Neurotransmitters:** Interplay between brain neurotransmitters and sex hormones (e.g., in stress, depression, or extreme weight changes) can directly suppress the hypothalamus, halting the cyclical release of hormones required for ovulation.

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
