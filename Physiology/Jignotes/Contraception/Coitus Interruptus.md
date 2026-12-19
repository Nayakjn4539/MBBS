---
status: pending
tags: []
subject: Physiology
topic: Contraception
up: 1085
---

# Coitus Interruptus

**Definition**
Coitus interruptus, commonly known as the withdrawal method, is a natural or behavioral method of contraception in which the penis is completely withdrawn from the partner before [[ejaculation]] occurs during coitus. 

**Mechanism of Action**
The primary objective of this method is to prevent the deposition of sperm into the female genital tract, thereby physically preventing the sperm from reaching and fertilizing the ovum. 

**Efficacy and Failure Rates**
The effectiveness of coitus interruptus is highly variable and depends entirely on precise timing and male self-control. 
*   **Reported Failure Rates:** Medical sources note failure rates ranging from **4%** up to **20%–30%**. This wide range highlights the stark difference between perfect use and typical use.
*   **Relative Effectiveness:** When compared to other forms of contraception, the withdrawal method is considered to have a much higher failure rate.

| Contraceptive Method | Estimated Failure Rate |
| :--- | :--- |
| **Coitus interruptus (Withdrawal)** | 4% to 30% |
| **[[Barrier methods]]** (e.g., condoms, diaphragms) | 2% to 12% |
| **[[Intrauterine devices]] (IUDs)** | < 2% |
| **[[Oral contraceptives]]** | < 1% |

**Disadvantages and Limitations**
*   **Risk of Pregnancy:** The most significant disadvantage is that even **1 drop of semen** is sufficient to cause pregnancy. Pre-ejaculatory fluid can often contain enough stray sperm to result in fertilization.
*   **High User-Error:** It relies entirely on the male's ability to accurately predict ejaculation and withdraw in time.
*   **No STI Protection:** Unlike barrier methods, coitus interruptus provides no effective protection against the transmission of sexually transmitted diseases.

> [!warning] Diagram Alert
> Bar chart comparing the failure rates of Coitus Interruptus with Barrier Methods, IUDs, and Oral Contraceptives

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
