---
status: pending
tags: []
subject: Anatomy
topic: Pelvic Muscles
up: 691
---

# Bulbospongiosus

### Bulbospongiosus Muscle

The bulbospongiosus is a paired, superficial muscle of the perineum located within the [[superficial perineal pouch]]. It plays a crucial role in both the male and female reproductive and urinary systems. Because of the anatomical differences in the external genitalia, the muscle exhibits distinct structural and functional variations between the sexes. 

In males, the right and left halves of the muscle unite at a median raphe to cover the bulb of the penis and the [[corpus spongiosum]]. In females, the two halves remain separated to allow passage for the urethra and vagina, individually covering the bulbs of the vestibule on each side.

#### Origin, Insertion, and Actions
Both the male and female bulbospongiosus muscles share a common posterior attachment point at the [[perineal body]], a central fibromuscular node where several perineal muscles converge. 

| Feature | Male Bulbospongiosus | Female Bulbospongiosus |
| :--- | :--- | :--- |
| **Origin** | • Perineal body <br> • Median raphe over the bulb of the penis | • Perineal body |
| **Insertion** | • **Posterior fibers:** Embrace the posterior end of the bulb <br> • **Middle fibers:** Embrace the bulb and corpus spongiosum <br> • **Anterior fibers:** Embrace the entire body of the penis and insert into the raphe on the dorsal surface of the penis | Fibers pass anteriorly to insert into the: <br> • Perineal membrane <br> • Bulb of the vestibule <br> • Body of the clitoris |
| **Actions** | • **Urinary:** Compresses the urethra to eject the last drops of urine <br> • **Reproductive:** Compresses the bulb to aid in the ejaculation of semen <br> • **Sexual:** Assists in the erection of the penis by compressing the deep dorsal vein and the bulb | • Acts as a sphincter of the vagina <br> • Assists in the erection of the clitoris |

#### Nerve Supply
In both sexes, the bulbospongiosus muscle is innervated by the muscular branches of the perineal nerve, which is a major branch of the [[pudendal nerve]]. 

#### Clinical and Functional Significance
*   **Perineal Body Integrity:** Because the bulbospongiosus anchors centrally at the perineal body, injury to this region (such as a severe perineal tear during vaginal childbirth or an episiotomy) can severely compromise its function. 
*   **Vaginal Sphincter Mechanism:** In females, the separated halves act together as a vaginal sphincter. Tearing or overstretching of the muscle can lead to a widened vaginal introitus or contribute to pelvic organ prolapse if the perineal body is disrupted.

> [!warning] Diagram Alert
> anatomical view of the male and female superficial perineal pouch showing the bulbospongiosus muscle

#### Mnemonic
To remember the core functions of the Male Bulbospongiosus, remember the **3 E's**:
*   **E**mptying (ejects the last drops of urine)
*   **E**jaculation (propels semen)
*   **E**rection (assists by compressing venous return)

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
