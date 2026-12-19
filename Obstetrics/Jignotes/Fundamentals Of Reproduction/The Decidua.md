---
status: pending
tags: []
subject: Obstetrics
topic: Fundamentals Of Reproduction
up: 18
---

# The Decidua

### Definition and Formation
The decidua represents the specialized modification of the uterine endometrium that occurs during pregnancy. 
* Under the hormonal influence of [[progesterone]] and [[estrogen]], the normal endometrium is transformed into the decidua.
* This decidualization process occurs not only in a normal intrauterine pregnancy but also in an [[ectopic pregnancy]].

### Anatomical Divisions of the Decidua
Based on its anatomical relationship to the implanted conceptus, the decidua is classically divided into three distinct regions:

1. **Decidua basalis**: This is the portion of the decidua located directly beneath the site of implantation. It eventually forms the basal plate (the maternal surface) of the placenta. 
2. **Decidua capsularis**: This is the thin layer of the decidua that overlies the developing embryo, essentially acting as a capsule that encloses the conceptus within the uterine cavity.
3. **Decidua parietalis** (also known as **Decidua vera**): This comprises the remainder of the decidua that lines the peripheral walls of the uterine cavity, separate from the implantation site.

> [!warning] Diagram Alert
> illustration showing a pregnant uterus with clear labels pointing to the decidua basalis beneath the placenta, the decidua capsularis overlying the gestational sac, and the decidua parietalis lining the rest of the uterine wall

*Mnemonic to remember the divisions and their locations:*
*   **B**asalis = **B**ase (underneath the placenta)
*   **C**apsularis = **C**apsule (covering the baby)
*   **P**arietalis = **P**erimeter (lining the rest of the uterus)

### Histological Relationship with Fetal Membranes
The decidua is intimately connected to the fetal membranes. When observing the layers from the fetal compartment outwards to the maternal compartment, the microscopic sequence is as follows:
1. Amnion epithelium
2. Amnion mesenchyme
3. Zona spongiosa
4. Chorionic mesenchyme
5. [[Trophoblast]]
6. Decidua

### Physiological and Clinical Significance

#### 1. Role in Ectopic Pregnancy
* Because the conversion of the endometrium to decidua is driven by systemic pregnancy hormones, a robust decidua forms even when the pregnancy is extrauterine (e.g., tubal pregnancy). 
* If the ectopic pregnancy is interrupted or fails, this thickened lining sheds and is expelled through the vagina as a complete decidua cast.

#### 2. Prevention of Abnormal Trophoblastic Invasion
* The decidua basalis acts as a vital regulatory barrier that limits the depth of invasion by trophoblasts and chorionic villi into the uterine wall.
* **Morbidly adherent placenta**: If there is an inadequate development or deficiency of the decidua basalis, the underlying uterine musculature becomes directly exposed to infiltrating chorionic villi. This results in a spectrum of abnormal placental attachments:
  * **Placenta accreta**: The placenta is abnormally adherent directly to the myometrium.
  * **Placenta increta**: The placenta deeply invades into the myometrium.
  * **Placenta percreta**: The placenta aggressively penetrates through the myometrium up to or beyond the uterine serosa.

*Mnemonic for depth of invasion (A-I-P in alphabetical order of severity):*
*   **A**ccreta -> **A**dheres
*   **I**ncreta -> **I**nvades
*   **P**ercreta -> **P**enetrates

#### 3. Prostaglandin Metabolism
* The decidua vera (decidua parietalis) possesses specific enzymatic activity that plays a role in the inactivation of [[prostaglandins]] during human pregnancy, helping maintain uterine quiescence.

#### 4. Placental Separation during Labor
* The human placenta is functionally classified as a **deciduate placenta**.
* During the third stage of labor, the physical plane of separation for the expulsion of the placenta and membranes is typically located at the zona spongiosa layer. 

#### 5. Infection Risk in Molar Pregnancy
* In cases of a [[hydatidiform mole]] (molar pregnancy), the lack of protective membranes means that the presence of degenerated vesicles, sloughing decidua, and old accumulated blood can act as an ideal nidus. This environment strongly favors the nidation of bacterial growth, significantly increasing the risk of severe sepsis.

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
