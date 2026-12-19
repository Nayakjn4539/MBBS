---
status: pending
tags: []
subject: Obstetrics
topic: Normal Labor
up: 82
---

# Events of the Third Stage of Labor

### Definition and Duration
The [[Clinical Course of Labor#Third Stage of Labor|Third Stage of Labor]] begins immediately after the expulsion of the [[Human Chorionic Gonadotropin|fetus]] and ends with the expulsion of the placenta and fetal membranes. Its average duration is approximately 15 minutes.

### Events of the Third Stage
The major events of this stage are concerned with [[Stages of Labor#Placental Separation|placental separation]], [[hemostasis]], and the expulsion of the placenta.

#### 1. Placental Separation
*   **Mechanism**: Following the delivery of the baby, there is a marked reduction in the uterine surface area at the placental site due to uterine retraction.
*   The placenta, being inelastic, shears off from its attachment through the deep spongy decidual layer.

> [!warning] Diagram Alert
> mechanism of placental separation showing Schultze and Mathews-Duncan methods

*   **Methods of Separation**: There are two recognized ways by which the placenta separates:
    *   **Schultze method (Central Separation)**:
        *   Separation begins from the center.
        *   A retroplacental clot is formed.
        *   Vaginal bleeding is usually not seen until after the complete separation of the placenta.
        *   The fetal surface of the placenta (which is shiny) presents at the [[vulva]] and is expelled first.
    *   **Mathews-Duncan method (Marginal Separation)**:
        *   Separation begins from the periphery (margin).
        *   There is less formation of blood clots.
        *   Vaginal bleeding occurs as soon as the placenta starts to separate.
        *   The maternal surface of the placenta (which is dull and rough) presents at the vulva and is expelled first.

> **Mnemonic:** 
> *   **S**chultze is **S**hiny (presents the shiny fetal surface)
> *   **D**uncan is **D**irty/Dull (presents the dull/rough maternal surface)

| Feature | Schultze method | Mathews-Duncan method |
| :--- | :--- | :--- |
| **Site of initial separation** | Center | Periphery |
| **Retroplacental clot** | Present | Less common |
| **Appearance of bleeding** | After complete placental separation | As soon as the placenta separates |
| **Presenting part at vulva** | Fetal surface (shiny) | Maternal surface (dull) |
| **Part expelled first** | Fetal surface | Maternal surface |

#### 2. Control of Bleeding (Hemostasis)
*   Bleeding from the torn uterine sinuses at the placental site is controlled primarily by effective myometrial contraction and retraction.
*   The criss-cross arrangement of the myometrial fibers acts as a "**living ligature**" to compress the blood vessels and arrest bleeding.
*   [[Thrombosis]] of the vessels also contributes to achieving complete hemostasis.

#### 3. Expulsion of Placenta and Membranes
*   Once separated, the placenta and fetal membranes drop into the lower uterine segment and [[vagina]].
*   Expulsion can be achieved by voluntary "bearing down" efforts by the mother.
*   More commonly, the expulsion is aided by manipulative procedures (such as controlled cord traction) by the accoucheur.
*   The delivery of the "**after-birth**" is soon followed by slight to moderate bleeding, normally amounting to 100–250 mL.

### Maternal Signs during the Third Stage
*   The mother may experience chills and occasional shivering.
*   Slight, transient [[Postural Hypotension|hypotension]] is not unusual during this stage.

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
