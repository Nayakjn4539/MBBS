---
status: pending
tags: []
subject: Anatomy
topic: Pelvic Blood Supply
up: 711
---

# Ovarian Vein

**Origin and Formation**
* The venous drainage of the ovary begins at the hilum of the ovary, where multiple veins emerge to form a rich venous network known as the pampiniform plexus.
* This venous plexus is situated within the mesovarium and extends into the suspensory ligament of the ovary. 
* As the plexus ascends toward the pelvic inlet, the multiple communicating veins condense to form a single continuous **ovarian vein** on each side.

**Course and Relations**
* Upon forming a single vessel, the ovarian vein ascends vertically on the posterior abdominal wall.
* It travels in close association with the corresponding ovarian artery throughout its ascent.
* Along its course, the ovarian vein passes directly anterior to the psoas major muscle and crosses anterior to the [[ureter]].

**Termination and Drainage Pattern**
The termination of the ovarian veins is clinically significant due to its asymmetrical drainage pattern.

| Feature | Right Ovarian Vein | Left Ovarian Vein |
| :--- | :--- | :--- |
| **Origin** | Pampiniform plexus at the ovarian hilum | Pampiniform plexus at the ovarian hilum |
| **Course** | Ascends anterior to right psoas major and ureter | Ascends anterior to left psoas major and ureter |
| **Termination** | Drains directly into the [[inferior vena cava]] | Drains into the left renal vein |
| **Angle of Entry** | Enters at an acute angle | Enters perpendicularly (at a right angle) |

**Clinical Anatomy**
* **Nutcracker Syndrome & Pelvic Congestion:** The left renal vein passes between the abdominal aorta and the superior mesenteric artery. If compressed between these two arteries, the venous pressure increases in the left renal vein. Because the left ovarian vein drains perpendicularly into the left renal vein, this back-pressure can cause pathological dilation and incompetence of the left ovarian vein and its pampiniform plexus, leading to chronic pelvic pain (analogous to a left-sided varicocele in males).
* **Pregnancy-Induced Venous Compression:** During late pregnancy, the expanding uterus and the fetal head can exert significant external pressure on the pelvic veins. Because venous blood from the lower limbs and pelvis must flow against gravity, this compression can impede venous return, leading to the development of varicosities in the lower limbs, vulva, and pelvis.

> **Mnemonic for Ovarian/Gonadal Vein Drainage:**
> **L**eft **L**eaves at **R**enal (Left goes to Left Renal vein)
> **R**ight **R**uns to **C**ava (Right goes directly to Inferior Vena Cava)

> [!warning] Diagram Alert
> anterior view of the posterior abdominal wall showing the asymmetrical drainage pattern of the right and left ovarian veins into the inferior vena cava and left renal vein respectively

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
