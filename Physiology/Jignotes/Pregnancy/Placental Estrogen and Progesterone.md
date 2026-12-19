---
status: pending
tags: []
subject: Physiology
topic: Pregnancy
up: 1070
---

# Placental Estrogen and Progesterone

### [[Fetoplacental Unit]] and Steroidogenesis

By the 12th week of intrauterine life, the [[Human Chorionic Gonadotropin|fetus]] and the placenta begin to tightly interact in the formation of [[steroid hormones]]. This functional collaboration is known as the fetoplacental unit. Because neither the fetus nor the placenta contains all the enzymes necessary to produce both [[estrogen]] and [[progesterone]] independently, they must share precursors to maintain the hormonal balance of pregnancy.

> [!warning] Diagram Alert
> Flowchart demonstrating the fetoplacental unit: showing maternal cholesterol entering the placenta to form pregnenolone/progesterone, transferring to the fetal adrenal glands and liver to form DHEAS and 16-OHDHEAS, and returning to the placenta to form estradiol and estriol

---

### Placental Progesterone

#### Synthesis and Transport
*   The placenta synthesizes pregnenolone and progesterone directly from maternal [[cholesterol]].
*   By 10 weeks of gestation, the syncytiotrophoblasts of the placenta acquire the ability to secrete sufficient levels of progesterone to maintain the pregnancy independently, taking over this role from the [[corpus luteum]].
*   A portion of this progesterone enters the [[fetal circulation]] to serve as a substrate for the formation of [[cortisol]] and corticosterone in the fetal adrenal glands.

#### Physiological Functions
The actions of progesterone are crucial for preserving the pregnancy and preparing for maternal postpartum duties:
1.  **Nutritional Support:** It stimulates the development of decidual cells within the endometrium, ensuring a steady supply of nutrition to the developing embryo.
2.  **Uterine Quiescence:** It actively decreases uterine contractions throughout pregnancy, which is vital to prevent premature expulsion of the fetus (abortion).
3.  **Lactation Preparation:** It drives the enlargement of the breasts and the growth of the breast duct system to prepare the maternal body for [[Physiology of Lactation|lactation]].

| **Mnemonic: Functions of Progesterone** |
| :--- |
| **PRO-GEST**erone promotes **PRO-GEST**ation by:<br>• **P**roviding nutrition (decidual cells)<br>• **R**elaxing the [[uterus]] (stops contractions)<br>• **O**rganizing breasts for lactation |

---

### Placental Estrogen

#### Synthesis and Transport
The synthesis of placental estrogens relies heavily on the fetoplacental unit because the placenta lacks the enzymes to complete the process alone.
*   Placental pregnenolone enters the fetus and is converted by the fetal adrenal glands and fetal liver into dehydroepiandrosterone sulfate (DHEAS) and 16-hydroxydehydroepiandrosterone sulfate (16-OHDHEAS).
*   These sulfated androgens are transported back to the placenta.
*   Within the placenta, DHEAS is converted into [[Cholesterol to steroid hormones|estradiol]], while 16-OHDHEAS is converted into estriol.
*   *Clinical Note:* Because estriol is the principal estrogen formed during pregnancy and requires a functioning fetal liver and adrenal gland, maternal urinary estriol excretion can be monitored as a reliable index of the health and state of the fetus.

#### Physiological Functions
Unlike progesterone, which primarily maintains a quiet environment, estrogen promotes growth, expansion, and tissue elasticity:
1.  **Tissue Growth:** It causes marked enlargement of the fetal uterus, maternal breasts, the duct system, and the female external genitalia.
2.  **Labor Facilitation:** It relaxes the pelvic ligaments, making the pelvic structures more flexible to facilitate the passage of the fetus during delivery/labor. 

| Feature | Placental Progesterone | Placental Estrogen |
| :--- | :--- | :--- |
| **Primary Precursor** | Maternal cholesterol | Fetal DHEAS and 16-OHDHEAS |
| **Major Hormone Form** | Progesterone | Estriol (followed by Estradiol) |
| **Uterine Effect** | Decreases uterine contractions | Enlarges fetal uterus |
| **Pelvic Effect** | Minimal direct pelvic ligament effect | Relaxes pelvic ligaments for labor |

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
