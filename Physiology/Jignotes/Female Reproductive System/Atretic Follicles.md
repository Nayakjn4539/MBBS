---
status: pending
tags: []
subject: Physiology
topic: Female Reproductive System
up: 1025
---

# Atretic Follicles

### Atretic Follicles & Follicular Atresia

An atretic follicle is an ovarian follicle that undergoes a continuous process of degeneration and resorption known as follicular atresia. Instead of reaching full maturity and progressing to [[ovulation]], the vast majority of follicles in the ovary undergo this programmed cell death.

#### Overview and Significance
*   **Prevalence:** A female is born with millions of primordial follicles. However, only about 400 to 500 of these will ever fully mature and ovulate during her reproductive lifespan. The rest (over 99%) degenerate and become atretic follicles.
*   **Continuous Process:** Follicular atresia begins in utero (during intrauterine life) and continues continuously throughout childhood, puberty, and adulthood until the ovarian reserve is depleted at [[menopause]].
*   **Selection Process:** During the [[menstrual cycle]], a cohort of follicles is recruited, but typically only one becomes the dominant follicle. The subordinate follicles that fail to mature undergo atresia.

#### Mechanism of Atresia
The degeneration of a follicle is primarily mediated by [[apoptosis]] (programmed cell death). The physiological mechanism involves several key steps:
1.  **Granulosa Cell Apoptosis:** The [[granulosa cells]] surrounding the oocyte are usually the first to undergo apoptosis.
2.  **Oocyte Degeneration:** Without the necessary support and nourishment from the granulosa cells, the oocyte breaks down and fragments.
3.  **Thecal Cell Changes:** The theca interna cells may persist slightly longer but eventually differentiate into secondary interstitial tissue or return to the ovarian stroma. 
4.  **Resorption:** [[Macrophages]] infiltrate the follicle to phagocytose the cellular debris, leaving behind a small scar or cystic remnant that is reabsorbed into the ovarian stroma.

#### Hormonal Regulation
The survival or atresia of a recruited follicle heavily depends on its sensitivity to [[gonadotropins]]:
*   **[[Follicle-Stimulating Hormone]] (FSH):** Serves as a crucial survival factor. As the dominant follicle grows, it secretes high levels of [[estrogen]] and [[inhibin]], which negatively feedback on the anterior pituitary to decrease FSH secretion. 
*   **Starvation of Subordinate Follicles:** The drop in FSH "starves" the smaller, less developed follicles that have fewer FSH receptors. Without adequate stimulation, they become atretic follicles.
*   **[[Androgens]]:** High local concentrations of androgens within the follicle (without sufficient aromatase to convert them to estrogen) promote atresia.

#### Comparison: Dominant Follicle vs. Atretic Follicle

| Feature | Dominant Follicle | Atretic Follicle |
| :--- | :--- | :--- |
| **Fate** | Undergoes ovulation | Undergoes apoptosis and resorption |
| **FSH Receptors** | High density, highly sensitive | Low density, insensitive |
| **Hormonal Milieu** | High estrogen (estradiol) | High androgens, low estrogen |
| **Cellular Integrity** | Proliferating granulosa cells | Fragmented DNA, dying granulosa cells |
| **Vascularity** | High vascularity in the theca interna | Poor blood supply |

#### Clinical Application
*   **Menopause:** The culmination of lifelong follicular atresia leads to the exhaustion of the ovarian reserve. When no viable follicles remain to respond to gonadotropins, menopause occurs.
*   **[[Polycystic Ovarian Syndrome#Polycystic Ovarian Syndrome|Polycystic Ovarian Syndrome]] (PCOS):** In conditions like PCOS, the normal atretic process is partially halted. Many follicles begin to mature but arrest early, failing to either ovulate or undergo complete atresia, resulting in the characteristic "cystic" appearance of the [[ovaries]].

> [!warning] Diagram Alert
> Flowchart demonstrating the selection of the dominant follicle versus the apoptotic pathway leading to follicular atresia during the ovarian cycle.

#### Mnemonic
To remember the process and fate of atresia: **ATRESIA**
*   **A**poptosis of cells
*   **T**heca cells regress
*   **R**esorption by macrophages
*   **E**strogen is too low
*   **S**tarved of FSH
*   **I**nfertile outcome (no ovulation)
*   **A**ll but the dominant follicle die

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
