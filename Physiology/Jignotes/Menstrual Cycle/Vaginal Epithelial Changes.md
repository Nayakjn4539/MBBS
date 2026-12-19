---
status: pending
tags: []
subject: Physiology
topic: Menstrual Cycle
up: 1044
---

# Vaginal Epithelial Changes

### Vaginal Epithelial Changes During the Menstrual Cycle

The vaginal epithelium undergoes distinct, predictable microscopic changes in response to the fluctuating levels of ovarian hormones throughout the Menstrual Cycle. These changes can be divided into two main phases based on the dominant hormone.

#### 1. Preovulatory Phase (Follicular Phase)
*   **Dominant Hormone:** [[Estrogen]]
*   **Physiological Action:** High levels of Estrogen stimulate the growth and maturation of the vaginal mucosa. 
*   **Microscopic Changes:** The vaginal epithelium becomes markedly **thick and cornified** (accumulation of keratinized, flat superficial cells).
*   **Timing:** This cornification peaks around the **14th day** of the cycle, coinciding with [[ovulation]].

#### 2. Postovulatory Phase (Luteal Phase / Secretory Phase)
*   **Dominant Hormone:** [[Progesterone]]
*   **Physiological Action:** Following ovulation, the [[corpus luteum]] secretes Progesterone, which shifts the cellular architecture to prepare the reproductive tract for potential pregnancy.
*   **Microscopic Changes:** The vaginal epithelium continues to proliferate, but the hallmark change is a massive **infiltration of [[Functions of Blood|leukocytes]]** (white blood cells) into the epithelial layers.

> [!warning] Diagram Alert
> Histological comparison of the vaginal epithelium showing the cornified preovulatory phase versus the leukocyte-infiltrated postovulatory phase

#### Summary of Vaginal Epithelial Changes

| Phase of Menstrual Cycle | Dominant Hormone | Key Changes in Vaginal Epithelium |
| :--- | :--- | :--- |
| **Preovulatory Phase** | Estrogen | Thickening and **cornification** |
| **Postovulatory Phase** | Progesterone | Proliferation and **leukocyte infiltration** |

*Mnemonic to remember hormonal effects on the vagina:*
**E**strogen = **E**xtra thick & Cornified
**P**rogesterone = **P**roliferates & **P**olys (leukocytes)

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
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
