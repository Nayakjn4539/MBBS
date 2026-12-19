---
status: pending
tags: []
subject: Physiology
topic: Menstrual Cycle
up: 1041
---

# Cervical Mucus Changes

### Preovulatory Phase (Proliferative Phase)
During the first half of the menstrual cycle, the developing ovarian follicles secrete increasing amounts of [[Estrogen]]. This hormonal shift drastically alters the physical and chemical properties of the cervical mucus to create an optimal environment for fertilization:
*   **Properties:** The cervical mucus becomes profuse, watery, thin, elastic, and alkaline.
*   **Function:** The alkaline and watery nature facilitates the easy penetration, survival, and transport of spermatozoa through the cervix into the uterine cavity. 

### Postovulatory Phase (Secretory Phase)
Following [[ovulation]], the [[corpus luteum]] forms and begins to secrete high levels of [[Progesterone]]. 
*   **Properties:** Under the influence of Progesterone, the cervical mucus becomes thick, viscous, and loses its elasticity.
*   **Function:** It acts as a protective barrier, preventing further sperm entry and shielding the potentially fertilized ovum from ascending infections. This property is also utilized by certain contraceptives, such as the progesterone-releasing [[Family Planning Methods|IUCD]] and mini-pills, which thicken the cervical mucus to prevent sperm from entering the uterus.

### Clinical Tests for Cervical Mucus
The characteristic changes in cervical mucus serve as excellent clinical indicators to determine the time of ovulation.

1. **Spinnbarkeit Test**
   *   This test assesses the elasticity (thread-forming capacity) of the mucus.
   *   During the preovulatory phase, a drop of cervical mucus can be stretched into a long thread of 10 cm or more without breaking.
   *   *Clinical Significance:* High elasticity strongly indicates peak Estrogen levels and imminent ovulation. Decreased elasticity indicates that ovulation has already taken place and Progesterone is now dominant.

2. **[[Fern Test]]**
   *   This test is performed by spreading a smear of cervical mucus on a glass slide and allowing it to air-dry. 
   *   During the preovulatory phase, the high salt/electrolyte content driven by Estrogen causes the mucus to crystallize into a distinctive microscopic "fern-like" pattern.
   *   *Clinical Significance:* The presence of ferning indicates the preovulatory window. After ovulation, the fern pattern completely disappears due to the rising levels of Progesterone.

> [!warning] Diagram Alert
> Microscopic view of the Fern Test showing arborization pattern, alongside a gross visual demonstration of the Spinnbarkeit stretch test using forceps

### Summary of Cervical Mucus Changes

| Feature | Preovulatory Phase | Postovulatory Phase |
| :--- | :--- | :--- |
| **Dominant Hormone** | Estrogen | Progesterone |
| **Consistency** | Thin, watery, profuse | Thick, viscous, scanty |
| **pH** | Alkaline | Acidic |
| **Elasticity (Spinnbarkeit Test)** | Highly elastic (stretches ≥10 cm) | Decreased/Absent elasticity |
| **Microscopic Pattern (Fern Test)** | Typical fern-like crystallization | Fern pattern disappears |
| **Sperm Permeability** | Easy penetration | Prevents sperm entry |

> **Mnemonic:** 
> **E**strogen makes the mucus **E**lastic and **E**asy for sperm entry.
> **P**rogesterone produces a **P**lug that **P**revents sperm penetration.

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
