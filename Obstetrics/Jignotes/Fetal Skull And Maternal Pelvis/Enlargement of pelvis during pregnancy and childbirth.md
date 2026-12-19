---
status: pending
tags: []
subject: Obstetrics
topic: Fetal Skull And Maternal Pelvis
up: 63
---
# Physiological enlargement of pelvis during pregnancy and childbirth
#### Mechanism of Pelvic Enlargement
The dynamic structural changes in the [[maternal pelvis]] during pregnancy are essential to safely accommodate the growing fetus and facilitate an uncomplicated childbirth. 
* **Hormonal Influence:** The primary physiological mechanism driving this enlargement is the relaxation of the pelvic joints. This generalized joint ligament laxity is primarily mediated by the circulating hormones of pregnancy, most notably **[[relaxin]]** and **[[estrogen]]**.

#### Specific Articular Changes
The hormonal softening specifically targets the fibrocartilaginous intersections of the bony pelvis, leading to measurable physical changes:
1. **Pubic Symphysis:** There is a distinct physiological increase in the width and pliability of the pubic symphysis. 
2. **Sacroiliac Joints:** The sacroiliac joints experience a significant increase in mobility and glide.

| Pelvic Articulation | Physiological Change During Pregnancy | Obstetric Impact |
| :--- | :--- | :--- |
| **Pubic symphysis** | Increased width and gap separation | Provides overarching expansion to the anterior pelvic ring |
| **Sacroiliac joints** | Increased mobility and ligamentous laxity | Increases the anteroposterior diameter at the pelvic brim |

#### Obstetric Significance
The physiological relaxation and expansion of these joints serve a critical mechanical role during the stages of labor:
* **Diameter Expansion:** The combined joint mobility results in a crucial increase in the **anteroposterior diameter** at the pelvic brim (inlet), creating more space for the engaging fetal head.
* **Positional Advantage:** The mobility of the sacroiliac joints is specifically accentuated when the mother assumes certain postures during delivery, most notably the **lithotomy position**. This dynamic adaptability allows the maternal pelvis to yield and expand maximally as the presenting part navigates the birth canal.

> [!warning] Diagram Alert
> illustration showing the anterior view of the maternal bony pelvis with arrows indicating the widening of the pubic symphysis and increased mobility at the bilateral sacroiliac joints

#### Associated Clinical Symptoms
While highly beneficial for obstetric outcomes, this physiological adaptation is a primary source of musculoskeletal discomfort for the expectant mother:
* **Backache:** The hormonally induced joint ligament laxity is a major contributing factor to maternal backache, a complaint affecting approximately 50% of pregnant women.
* **Postural Shifts:** This extreme laxity, coupled with rapid maternal weight gain, leads to an anterior tilt of the pelvis and compensatory **hyperlordosis** of the lumbar spine, further exacerbating the muscular spasm and strain.

**Mnemonic for factors causing backache in pregnancy:**
Remember **L-A-W**
* **L**igament laxity (due to relaxin and estrogen)
* **A**nterior tilt of the pelvis
* **W**eight gain (accompanied by hyperlordosis)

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
