---
status: pending
tags: []
subject: Obstetrics
topic: Diagnosis Of Pregnancy
up: 55
---

# Differential Diagnosis of Pregnancy

### Differential Diagnosis of Early Pregnancy (First Trimester)

The diagnosis of an early intrauterine pregnancy is usually straightforward with the aid of a urine pregnancy test and [[ultrasonography]]. However, several gynecological and physiological conditions can mimic the presumptive symptoms of pregnancy (such as [[amenorrhea]], nausea, and abdominal enlargement) and must be ruled out.

*   **Pseudocyesis (Phantom Pregnancy or False Pregnancy)**: A psychological condition where a non-pregnant woman firmly believes she is pregnant and develops symptoms of pregnancy.
    *   *Features*: The patient experiences amenorrhea, morning sickness, abdominal distension, and breast changes.
    *   *Differentiating points*: There are absolutely no definitive signs of pregnancy. Fetal heart sounds are absent, there are no actual fetal movements, the pregnancy test is negative, and ultrasonography reveals an empty uterine cavity.
*   **Uterine Fibroids (Leiomyoma)**: May cause symmetrical or asymmetrical uterine enlargement mimicking a gravid uterus. 
    *   *Differentiating points*: Usually presents with a firm and nodular feel on bimanual examination. Typically associated with a history of menorrhagia rather than amenorrhea. Transvaginal sonography clearly distinguishes the solid whorled mass of a fibroid from a fluid-filled gestational sac.
*   **Ovarian Cyst / Ovarian Tumor**: A large cystic mass can resemble a pregnant uterus. Functional cysts may also cause a delay in menstruation.
    *   *Differentiating points*: Presents as a lateralized adnexal mass. On [[High-risk Pregnancy#Pelvic Examination|pelvic examination]], the normal-sized [[uterus]] can be palpated separately from the mass, a distinct groove is felt between the mass and the uterus, and transmitted mobility from the cervix to the mass is absent.
*   **Hematometra**: Accumulation of menstrual blood inside the uterine cavity due to an outflow tract obstruction (e.g., imperforate hymen or cervical stenosis).
    *   *Differentiating points*: Presents with [[primary amenorrhea]] or [[secondary amenorrhea]] accompanied by cyclical, severe lower abdominal pain. A tense, tender uterine mass is palpated, but the pregnancy test is negative.
*   **Full Urinary Bladder**: Can present as a midline cystic pelvic mass that mimics a soft pregnant uterus.
    *   *Differentiating points*: The mass disappears completely following catheterization or voiding. 

---

### Differential Diagnosis of Late Pregnancy (Second and Third Trimesters)

In the later months, the primary symptom of pregnancy is progressive abdominal distension. Other conditions causing significant abdominal enlargement must be differentiated.

*   **Massive Ovarian Tumor**: Large ovarian tumors can massively distend the abdomen. 
    *   *Differentiating points*: Unlike an advanced pregnancy, there are no fetal movements or fetal heart sounds. The mass may feel cystic throughout without distinct fetal parts. 
*   **[[Ascites]]**: Accumulation of fluid in the peritoneal cavity leading to diffuse abdominal distension.
    *   *Differentiating points*: Distinct from a pregnant uterus due to the presence of shifting dullness and a demonstrable fluid thrill. A central tympanitic note on percussion (due to floating bowel) with dullness in the flanks is classic.
*   **Fibroid with Cystic Degeneration**: Large fibroids undergoing degeneration can soften, mimicking the consistency of a pregnant uterus and causing [[Chronic abdominal pain|abdominal pain]]. A negative pregnancy test and ultrasound examination confirm the diagnosis.

---

### Conditions Mimicking a Disproportionately Enlarged Uterus

Sometimes, a patient is genuinely pregnant, but the fundal height and uterine size are significantly larger than expected for the calculated period of gestation. The differential diagnosis for an "uterus larger than dates" includes:

*   **Wrong Dates**: The patient may have miscalculated her last menstrual period.
*   **Multifetal Gestation / Multiple Pregnancy**: The presence of twins or higher-order multiples. 
    *   *Diagnostic features*: Palpation of too many fetal parts, finding two or more fetal poles, or hearing multiple distinct fetal heart rates. Confirmed via ultrasonography.
*   **[[Polyhydramnios]]**: An excessive accumulation of [[amniotic fluid]].
    *   *Diagnostic features*: Abdomen is unduly enlarged and tense, fetal parts are difficult to palpate, fetal heart sounds are muffled, and a fluid thrill may be present. An [[Biophysical Assessment of foetal Wellbeing|amniotic fluid index]] > 25 cm on ultrasound confirms the diagnosis.
*   **[[Hydatidiform Mole]] / Molar Pregnancy**: A premalignant disease of the [[trophoblast]].
    *   *Diagnostic features*: Often presents with exaggerated pregnancy symptoms (severe [[hyperemesis gravidarum]]), early-onset [[preeclampsia]], and passage of grape-like vesicles. Ultrasound shows a classic "snowstorm appearance" with an absence of fetal parts.
*   **Macrosomia**: An excessively large fetus, most commonly associated with maternal gestational diabetes mellitus.
*   **Concealed Placental Abruption**: Premature separation of the placenta leading to a retroplacental hematoma.
    *   *Diagnostic features*: The uterus becomes tense, tender, and woody hard. The trapped blood expands the uterine volume, making it appear larger than the gestational age.

---

### Differentiating Features: Uterine vs. Adnexal Mass

When evaluating an early pregnancy versus a pelvic tumor, distinguishing a uterine mass from an adnexal mass is critical.

| Clinical Feature | Uterine Mass (e.g., Pregnancy, Fibroid) | Adnexal Mass (e.g., Ovarian Tumor) |
| :--- | :--- | :--- |
| **Location** | Central midline location | Lateralized (felt through lateral fornices) |
| **Palpation of Uterus** | Uterus cannot be palpated separately | Normal uterus palpated separately |
| **Groove Sign** | No groove between the mass and uterus | Distinct groove felt between mass and uterus |
| **Transmitted Mobility** | Moving the mass moves the cervix | Moving the mass does not move the cervix |

> [!warning] Diagram Alert
> Flowchart detailing the algorithmic approach to a female presenting with amenorrhea and a pelvic mass, branching into positive vs. negative pregnancy tests and subsequent ultrasound findings

---

### Helpful Mnemonic 

To remember the differential diagnosis of a disproportionately enlarged uterus (Uterus Larger than Dates), use the mnemonic **"My Pregnancy Has Many Factors"**:
*   **M** – Multifetal gestation
*   **P** – Polyhydramnios
*   **H** – Hydatidiform mole
*   **M** – Macrosomia
*   **F** – Fibroid coexisting with pregnancy (or Full Bladder)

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
