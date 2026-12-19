---
status: pending
tags: []
subject: Anatomy
topic: Pelvic Blood Supply
up: 707
---

# Superior Rectal Artery

The superior rectal artery is the chief artery supplying the [[rectum]] and the upper portion of the [[anal canal]]. 

#### Origin and Course
*   **Origin:** It is the direct continuation of the [[inferior mesenteric artery]] at the pelvic brim. 
*   **Initial Course:** It crosses the left common iliac vessels, lying medial to the left ureter, and descends into the pelvis within the medial limb of the sigmoid mesocolon. 
*   **Bifurcation:** Opposite the third sacral vertebra (S3), where the rectum begins, it enters the proximal mesorectum in the midline and divides into **right** and **left branches**.
*   **Terminal Course:** These branches descend on each side of the rectum. Around the middle of the rectum, they break up into several smaller branches that pierce the muscular coat to enter the submucosa. They continue downwards within the anal columns, reaching all the way to the anal valves.

#### Distribution and Anastomoses
The superior rectal artery provides the primary blood supply to the upper two-thirds of the rectum, as well as the mucous membrane and musculature of the upper part of the anal canal. 

It establishes a rich collateral circulation in the pelvic region by anastomosing with several vessels:
*   **Within the rectal submucosa:** Its terminal branches form looped anastomoses at the level of the anal valves with branches from the **middle rectal artery** (from the internal iliac artery) and the **inferior rectal artery** (from the internal pudendal artery).
*   **Superiorly:** It anastomoses with the lowest sigmoid artery (a branch of the inferior mesenteric artery).

> [!warning] Diagram Alert
> anterior view of the rectum and anal canal showing the superior rectal artery descending, bifurcating at the S3 vertebra, and anastomosing with the middle and inferior rectal arteries in the submucosa

#### Clinical Anatomy
*   **Internal hemorrhoids (True Piles):** The superior rectal artery is accompanied by the superior rectal vein. Saccular dilatations of the internal rectal venous plexus above the pectinate line cause painless internal piles. The primary piles characteristically occur at the **3, 7, and 11 o'clock positions** (when viewed in the lithotomy position). This specific anatomical distribution matches the enlargement of the three main radicles of the superior rectal vein which travel in the anal columns (left lateral, right posterior, and right anterior positions) accompanied by the terminal branches of the superior rectal artery.

#### Summary Table of the Superior Rectal Artery

| Feature | Description |
| :--- | :--- |
| **Source** | Continuation of the inferior mesenteric artery |
| **Level of Origin** | Pelvic brim |
| **Bifurcation Level** | Third sacral vertebra (S3) |
| **Structures Supplied** | Upper two-thirds of rectum, upper anal canal (mucosa and muscles) |
| **Major Anastomoses** | Middle rectal artery, inferior rectal artery, lowest sigmoid artery |
| **Accompanying Vein** | Superior rectal vein (drains into the portal system via inferior mesenteric vein) |

*Mnemonic to remember the arterial supply of the Rectum:*
**SIM**ple supply for a simple tube:
**S**uperior rectal artery (from inferior mesenteric)
**I**nferior rectal artery (from internal pudendal)
**M**iddle rectal artery (from internal iliac)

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
