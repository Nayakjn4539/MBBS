---
status: pending
tags: []
subject: Obstetrics
topic: Complicated Labor-Malposition And Malpresentation
up: 188
---

# Compound Presentation

#### Definition and Presentation
* A **compound presentation** is defined as the condition where more than one part of the [[Human Chorionic Gonadotropin|fetus]] presents simultaneously at the lower pole of the uterus or pelvic brim. 
* Specifically, it occurs when one of the extremities presents alongside one of the major fetal poles (for example, a hand presenting alongside the fetal head).
* **Crucial Exception:** A foot or lower limb presenting alongside a **[[breech presentation]]** is *not* classified as a compound presentation.
* The most commonly encountered variety is a **vertex presentation** combined with a prolapsed hand.

> [!warning] Diagram Alert
> illustration showing a fetus in utero with a compound presentation, specifically depicting the fetal head entering the pelvic brim alongside a prolapsed fetal hand or arm

#### Etiology and Risk Factors
Conditions that prevent the primary presenting part from completely filling and engaging in the pelvic inlet predispose a pregnant woman to this condition. The key risk factors include:
* Unengaged fetal head in a vertex presentation.
* **Hydramnios** (excessive accumulation of liquor amnii).
* **Multiple pregnancy** (e.g., twins).
* Other pre-existing forms of **malpresentation**.

*Mnemonic to remember risk factors for Compound Presentation:* **T H U M**b
* **T**wins
* **H**ydramnios
* **U**nengaged head
* **M**alpresentation

#### Diagnosis
The diagnosis is established clinically during the course of labor or immediately following membrane rupture:
* **Internal examination** (vaginal examination) is the primary method of diagnosis.
* It is mandatory to perform this examination whenever the **fetal membranes** rupture prematurely, or during labor in any patient with the aforementioned risk factors.
* The examining fingers will palpate the primary presenting part (like the vertex) alongside an extremity (like a hand or fingers) through the cervical opening.

#### Complications
A compound presentation can lead to significant maternal and fetal morbidity if not carefully managed, largely due to the poorly applied presenting part allowing other structures to slip past.

| Fetal Complications | Maternal Complications |
| :--- | :--- |
| **Cord prolapse** or occult **cord presentation** (highly associated and immediately life-threatening to the fetus) | Incidental risks associated with **emergency operative delivery**, especially through the vaginal route |
| Unexplained **fetal distress** or fetal hypoxia during labor | Increased risk of **blood loss** and obstetric hemorrhage |
| | Increased risk of **puerperal infection** |
| | Complications related to **anesthesia** during emergency surgical interventions |

#### Management Protocol
Management is heavily reliant on anticipation, early detection, and immediate readiness for surgical intervention. 

1. **Vigilant Monitoring and Early Detection:**
   * Conduct an immediate **internal examination** upon the rupture of membranes (whether spontaneous or artificial) to rule out a compound presentation and its most dreaded complication, **cord prolapse**.
   * Promptly investigate any instance of unexplained **fetal distress** during labor via internal examination to exclude an occult cord prolapse or cord presentation.

2. **Precautions during Surgical Induction:**
   * If a surgical induction of labor (such as an **amniotomy** or low rupture of membranes) is planned, it should ideally be conducted within the **operation theatre**.
   * The surgical team must be kept fully prepared for an immediate emergency **[[cesarean section]]** in case a cord accident occurs upon decompression of the amniotic sac.

3. **Managing the Unengaged Head:**
   * If the fetal head is not engaged prior to a planned low rupture of membranes, uterine activity may be carefully initiated using an **oxytocin infusion** to help drive the presenting part down into the pelvis.
   * Strict obstetric protocol dictates performing an **internal examination** *both before and after* the amniotomy to rapidly identify any cord accident or newly prolapsed extremity.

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
