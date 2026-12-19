---
status: pending
tags: []
subject: Obstetrics
topic: Induction Of Labor
up: 251
---

# Indications and Contraindications of Labour

### Induction of Labor

**Induction of Labor** is defined as the deliberate stimulation of uterine contractions before the spontaneous onset of labor, with or without ruptured fetal membranes, to achieve vaginal delivery. It is indicated when the benefits of delivery to the mother or fetus outweigh the benefits of continuing the pregnancy.

> [!warning] Diagram Alert
> Algorithm detailing the decision-making process, indications, and contraindications for the Induction of Labor

---

### Indications for Induction of Labor

The decision to induce labor is based on various maternal, fetal, and obstetric factors where expectant management poses a higher risk than delivery.

#### 1. Maternal Medical Complications
*   **[[Hypertensive disorders in pregnancy]]:** Including [[Pre-eclampsia]] and [[Eclampsia]].
*   **[[Diabetes mellitus]]:** Both gestational diabetes and overt diabetes (often considered for induction after 38 completed weeks if controlled on insulin, or earlier if vascular complications are present).
*   **Chronic renal disease**.
*   **Cholestasis of pregnancy** (Intrahepatic cholestasis).

#### 2. Obstetric Complications
*   **Postmaturity / Post-term pregnancy:** Prolongation of pregnancy past the expected date, posing risks of placental insufficiency.
*   **[[Premature Rupture of Membranes#Premature Rupture of Membranes|Premature rupture of membranes]] (PROM):** To prevent ascending infection like chorioamnionitis.
*   **[[Oligohydramnios]]** and **[[Polyhydramnios]]** (Hydramnios).
*   **[[Abruptio Placentae|Abruptio placenta]]:** In specific stable cases (mild or revealed) where vaginal delivery is deemed safe and rapid.

#### 3. Fetal Complications
*   **Intrauterine Growth Restriction (Intrauterine Growth Restriction):** Where the intrauterine environment is no longer favorable for fetal growth.
*   **Rh-isoimmunization:** To prevent severe fetal hemolysis in utero.
*   **Intrauterine death of the fetus (IUD):** To prevent maternal complications like disseminated intravascular coagulation ([[Disseminated Intravascular Coagulopathy|DIC]]) and psychological trauma.
*   **Major congenital anomaly:** Where continuation of pregnancy offers no fetal benefit.
*   **[[Unstable lie]]:** Induction (stabilizing induction) is performed *only after* correction into a longitudinal lie via external cephalic version.

| Category | Specific Indications |
| :--- | :--- |
| **Maternal** | Pre-eclampsia, Eclampsia, Diabetes mellitus, Chronic renal disease, Cholestasis of pregnancy |
| **Obstetric** | Postmaturity, Premature rupture of membranes, Oligohydramnios, Polyhydramnios, Abruptio placenta |
| **Fetal** | Intrauterine Growth Restriction, Rh-isoimmunization, Intrauterine death of the fetus, Major congenital anomaly |

---

### Contraindications for Induction of Labor

Induction of labor is contraindicated in situations where spontaneous labor or vaginal delivery is deemed unsafe for the mother or the fetus. 

#### Easy-to-Remember Mnemonic: **CAPUT**
Use the mnemonic **CAPUT** to remember the major absolute contraindications for induction:

*   **C** = **[[Contracted pelvis]]** / **[[Cephalopelvic disproportion]]** (CPD) / Advanced **Cancer cervix**
*   **A** = **Active genital herpes infection** / High viral load of active **[[HIV  AIDS|HIV infection]]**
*   **P** = **[[Placenta previa]]** (central) / **[[Indeterminate Bleeding and Vasa Previa#Vasa Previa|Vasa previa]]** / **Cord prolapse**
*   **U** = **Uterine scar** (Specific high-risk scars)
*   **T** = **Transverse lie** or other abnormal **malpresentations**

#### Detailed Breakdown of Contraindications

**1. Abnormal Uterine Scars (The "U" in CAPUT)**
A history of specific uterine surgeries significantly increases the risk of [[uterine rupture]] during induced labor. Contraindicated scars include:
*   Previous **classical cesarean section** or inverted T incision.
*   Previous **[[Myomectomy#Myomectomy|myomectomy]]** scar that entered the endometrial cavity.
*   Previous **hysterotomy**.
*   Previous **unification surgery** (for Mullerian anomalies).

**2. Placental and Cord Abnormalities**
*   **Placenta previa:** Especially central/major degrees where the placenta covers the internal cervical os.
*   **Cord prolapse** or **Cord presentation**.
*   **Vasa previa**: Risk of fetal exsanguination upon rupture of membranes.

**3. Maternal Pelvic and Systemic Conditions**
*   **Contracted pelvis** or overt **Cephalopelvic disproportion**: Mechanical obstruction prevents safe vaginal delivery.
*   **Invasive cervical cancer**: Risk of massive hemorrhage and tumor dissemination.
*   **Active genital herpes infection**: High risk of transmitting neonatal herpes.
*   **HIV infection**: With a high viral load (to prevent vertical transmission).

**4. Fetal Conditions**
*   **Malpresentations:** Such as Transverse lie, [[Brow presentation]], or Mentoposterior position.
*   **Non-reassuring fetal heart rate pattern:** Acute fetal distress indicating the fetus cannot tolerate the stress of induced contractions.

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
