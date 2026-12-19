---
status: pending
tags: []
subject: Physiology
topic: Contraception
up: 1087
---

# Intrauterine Devices

### Intrauterine Contraceptive Devices (IUCDs / IUDs)

Intrauterine Contraceptive Devices (IUDs) are highly effective metal or plastic appliances introduced into the uterine cavity to prevent [[fertilization]] and the [[implantation]] of a zygote. They have a very low failure rate (less than 2 pregnancies per 100 women-years) and are a prominent method of long-acting reversible contraception.

> [!warning] Diagram Alert
> structure and placement of different generations of intrauterine devices inside the female reproductive tract

#### Classification of IUDs
IUDs are broadly classified into three generations based on their composition and the presence of active pharmacological agents:

| Generation | Type & Characteristics | Examples |
| :--- | :--- | :--- |
| **First Generation** | **Non-medicated IUDs**: Made of inert plastics (polyethylene). They act purely as a foreign body. Nontoxic but largely obsolete today. | Lippes loop (double S-shaped device) |
| **Second Generation** | **Copper-releasing IUDs**: T-shaped plastic devices wound with copper wire around the stem and arms. They allow the gradual release of ionic copper over several years. The number in the name denotes the copper surface area in square millimeters, which determines the device's lifespan. | Cu T 380A (effective for 5 years), Nova T380, Multiload 250 (effective for 2-3 years) |
| **Third Generation** | **Hormone-releasing IUDs**: Devices that continuously and slowly release [[progesterone]] or synthetic [[progestins]] directly into the local uterine environment. | Progestasert, Levonorgestrel-releasing intrauterine system |

#### Mechanism of Action
The primary aim of IUDs is to prevent the union of sperm and egg, or to make the endometrium hostile to a developing [[blastocyst]]. The mechanisms vary slightly depending on the specific generation of the device:

*   **Foreign Body Reaction (All IUDs):** The physical presence of the IUD acts as a foreign body, triggering a sterile local inflammatory reaction in the [[uterus]]. This causes cellular and biochemical changes in the endometrium that decrease sperm viability and prevent implantation.
*   **Spermicidal & Motility Effects (Copper IUDs):** Copper ions and sometimes zinc produce a toxic environment in the female reproductive tract. They severely impair sperm motility and interfere with [[sperm capacitation]], significantly reducing the number of sperm that successfully reach the [[fallopian tubes]].
*   **Cervical and Endometrial Alterations (Hormonal IUDs):** The continuous release of progesterone significantly thickens the cervical mucus, forming a physical barrier that prevents sperm from entering the uterine cavity. Furthermore, the hormone renders the endometrium unfavorable (hyperproliferative or atrophic) for blastocyst implantation.

#### Side Effects and Complications
While highly effective, IUDs can cause localized adverse reactions in the female reproductive tract. 

**Mnemonic to remember IUD Complications:** **BEPPI**
*   **B**leeding: Excessive menstrual bleeding (menorrhagia) is the most common side effect (especially with copper devices).
*   **E**xpulsion: Spontaneous displacement or expulsion of the device from the uterus.
*   **P**ain: Lower abdominal cramping and pelvic pain.
*   **P**erforation: Accidental penetration of the uterine wall during insertion.
*   **I**nflammation: Sterile local inflammatory reaction or increased risk of [[pelvic inflammatory disease]] if sexually transmitted pathogens are introduced during insertion.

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
