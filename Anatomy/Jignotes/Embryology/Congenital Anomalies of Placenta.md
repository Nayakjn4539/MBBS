---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 187
---

# Congenital Anomalies of Placenta

### Abnormalities of Placental Shape and Lobulation
The normal placenta is typically a discoid (round or disc-like) structure. However, congenital variations in shape and lobulation frequently occur:
*   **Placenta succenturiata:** A small accessory placental lobe is separated from the main mass of the [[placenta]] but connected by blood vessels. If this accessory lobe is inadvertently retained in utero after delivery, it can cause severe postpartum hemorrhage or infection.
*   **Placenta membranacea (Diffuse placenta):** The chorionic villi persist all around the [[blastocyst]], covering the entire [[chorion]] rather than restricting to the chorion frondosum. 
*   **Bidiscoidal placenta:** The placenta consists of two distinct discs. Other shape variations include oval, triangular, irregular, or multi-lobed placentas.
*   **Fenestrated placenta:** Characterized by the presence of a hole or opening within the placental disc.

> [!warning] Diagram Alert
> Illustrations showing different shapes of placenta including discoid, bidiscoidal, succenturiate, fenestrated, and diffuse

### Abnormalities of Umbilical Cord Insertion
Typically, the [[umbilical cord]] attaches near the center of the fetal surface of the placenta. Anomalies in insertion include:
*   **Battledore placenta (Marginal insertion):** The umbilical cord is attached to the peripheral margin of the placenta rather than the center. 
*   **Velamentous insertion:** The umbilical cord fails to reach the placental disc directly and instead attaches to the fetal membranes (amnion and chorion). The larger branches of the umbilical vessels must travel unprotected through the free placental membranes before reaching the placental mass.
    *   **Vasa previa:** A highly dangerous condition often associated with velamentous insertion. The unprotected fetal vessels cross over the external os of the cervix. Because these vessels are exposed and lack Wharton's jelly, they are highly vulnerable to compression or tearing during delivery, which can lead to fatal fetal hemorrhage.

> [!warning] Diagram Alert
> Comparison between normal central cord insertion, marginal battledore insertion, and velamentous insertion with vasa previa

### Abnormalities of the Placental Margin
*   **Circumvallate placenta:** The peripheral edge of the placenta is undercut by a deep groove and is covered by a circular fold of [[decidua]]. This is caused by an abnormally central insertion of the membranes.

### Abnormalities of Implantation Site: Placenta Previa
The normal site of implantation is the upper uterine segment. **[[Placenta previa]]** occurs when the blastocyst implants close to the internal os, resulting in the placenta developing in the lower uterine segment. 

| Degree of Placenta Previa | Anatomical Description | Clinical Implication |
| :--- | :--- | :--- |
| **First degree** | Attachment extends into the lower segment but does not reach the internal os. | Generally milder clinical presentation. |
| **Second degree** | Placental edge extends right up to the margin of the internal os but does not cover it. | May cause bleeding as the lower segment stretches. |
| **Third degree** | Placenta covers the internal os, but will not fully occlude it once the cervix is completely dilated. | High risk of hemorrhage during labor. |
| **Fourth degree** | Placenta completely covers the internal os even when fully dilated. | Causes severe bleeding during pregnancy/parturition; necessitates surgical delivery. |

### Abnormalities of Depth of Invasion: Morbidly Adherent Placenta
Normal placental development involves extravillous trophoblast remodeling maternal spiral arterioles without invading the uterine muscle. **Morbidly adherent placenta** occurs when abnormally invasive trophoblastic tissue invades through the decidua basalis into the myometrium. This is especially common if the placenta implants over a previous uterine scar (e.g., prior cesarean section).

*   **Placenta accreta (Placenta creta):** The chorionic villi are abnormally adherent directly to the myometrium without deep muscle penetration.
*   **Placenta increta:** The chorionic villi invade deeply inside the uterine wall into the myometrium.
*   **Placenta percreta:** The chorionic villi invade entirely through the myometrium and reach the uterine serosa. They may even penetrate adjacent pelvic organs, such as the maternal bladder mucosa. This condition often requires a hysterectomy to control massive hemorrhage.

> **Mnemonic for Depth of Placental Invasion:**
> *   **A**ccreta **A**dheres to the muscle.
> *   **I**ncreta **I**nvades into the muscle.
> *   **P**ercreta **P**enetrates completely through the muscle!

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
