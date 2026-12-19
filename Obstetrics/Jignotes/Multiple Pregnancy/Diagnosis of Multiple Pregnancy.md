---
status: pending
tags: []
subject: Obstetrics
topic: Multiple Pregnancy
up: 117
---

# Diagnosis of Multiple Pregnancy

### Clinical History
A thorough history often provides the first clues for a multiple pregnancy. 
*   **Family History:** A positive family history of twinning, particularly on the maternal side, significantly increases the likelihood.
*   **Iatrogenic Factors:** History of recent treatment for infertility, specifically the use of ovulation-inducing drugs (such as [[gonadotropins]] or clomiphene citrate) or assisted reproductive techniques (ART) like in vitro fertilization (IVF).

### Symptoms
The minor ailments of a normal pregnancy are frequently exaggerated due to increased hormonal levels and undue enlargement of the [[uterus]].
*   **First Trimester:** Exaggerated nausea and vomiting ([[hyperemesis gravidarum]]) are common.
*   **Second and Third Trimesters:** 
    *   **Cardiorespiratory embarrassment:** Symptoms such as palpitation and [[Common Respiratory symptoms#Dyspnea|dyspnea]] (shortness of breath) appear earlier and are more severe.
    *   **Mechanical Symptoms:** Increased tendency for [[Minor Ailments During Pregnancy#Pedal Edema|pedal edema]], [[varicose veins]], and [[hemorrhoids]].
    *   **Abdominal Changes:** An unusually rapid rate of abdominal enlargement.
    *   **Fetal Activity:** The parous mother may report excessive fetal movements across different areas of the abdomen.

### Physical Examination

#### General Examination
*   Higher prevalence and severity of [[Definition and Classification of Anemia|anemia]] compared to a singleton pregnancy.
*   Unusual weight gain that is not explained by obesity or [[edema]].
*   Increased incidence of [[preeclampsia]] (up to 25%), manifesting as elevated [[blood pressure]] and [[proteinuria]].

#### Abdominal Examination
*   **Inspection:** The abdomen is unduly enlarged and assumes a *barrel shape*, losing the elongated contour typical of a normal pregnant uterus.
*   **Palpation:**
    *   The fundal height corresponds to a size greater than the expected period of amenorrhea (this discrepancy usually becomes evident from mid-pregnancy onwards).
    *   The abdominal girth at the level of the umbilicus exceeds the normal average at term (which is typically around 100 cm).
    *   The overall fetal bulk feels disproportionately larger in relation to the size of the palpated fetal head.
    *   Palpation reveals too many fetal parts (e.g., multiple limbs).
    *   The identification of two distinct fetal heads or three fetal poles makes the clinical diagnosis almost certain.
*   **Auscultation:** Hearing two distinct fetal heart sounds (FHS) at separate locations. A difference in the heart rate of at least 10 beats per minute confirms the presence of two living fetuses.

### Investigations
#### Ultrasonography (USG)
[[Ultrasonography]] is the gold standard investigation for confirming and monitoring a multiple pregnancy. 
*   **Early Confirmation:** Can reliably diagnose twins as early as the 10th week of gestation.
*   **Chorionicity and Amnionicity:** Essential for determining fetal risk.
    *   **Lambda sign** (or **twin peak sign**): A thick intertwin membrane indicating a dichorionic diamniotic placenta.
    *   **T sign**: A thin intertwin membrane indicating a monochorionic diamniotic placenta.
*   **Viability and Structural Assessment:** Detects fetal viability, the phenomenon of a vanishing twin, and screens for fetal anomalies (which have a higher incidence in multiple gestations).
*   **Growth Monitoring:** Serial scans (every 3–4 weeks) are utilized to track [[Ultrasonography#Fetal Biometry|fetal biometry]] and detect intrauterine growth restriction (IUGR) or discordant growth.
*   **Doppler Studies:** Doppler velocimetry is crucial for diagnosing complications specific to monochorionic twins, such as twin-to-twin transfusion syndrome (TTTS) or twin anemia polycythemia sequence (TAPS).
*   **Preparation for Delivery:** Helps assess the fetal lie, presentation, amniotic fluid volume, and placental localization.

> [!warning] Diagram Alert
> ultrasound images showing lambda sign and t sign to differentiate chorionicity in twin pregnancy

#### Biochemical and Laboratory Tests
*   **[[Human Chorionic Gonadotropin]] (hCG):** Levels are significantly higher than in singleton pregnancies.
*   **Maternal Serum Alpha-Fetoprotein (MSAFP):** Markedly elevated compared to singleton baseline values.
*   **Routine Antenatal Bloods:** Focused testing for [[hemoglobin]] levels and an oral glucose tolerance test (OGTT) due to the heightened risk of anemia and gestational diabetes mellitus.

### Differential Diagnosis
A key clinical finding in multiple pregnancy is a uterus that is larger than the period of amenorrhea. The differential diagnosis for this presentation can be easily recalled using a mnemonic.

**Mnemonic: The 6 M's of Uterus Larger Than Dates**
*   **M**ultiple gestation
*   **M**iscalculated dates (wrong dates)
*   **M**acrosomia (large fetus)
*   **M**olar pregnancy ([[hydatidiform mole]])
*   **M**yoma (uterine fibroid) coexisting with pregnancy
*   **M**assive fluid ([[polyhydramnios]])

| Condition | Differentiating Clinical Features |
| :--- | :--- |
| **Polyhydramnios** | Fluid thrill is present; fetal parts are difficult to palpate; fetal heart sounds are muffled. |
| **Miscalculated Dates** | Uterus size corresponds to ultrasound biometry; normal single fetus on USG. |
| **Molar Pregnancy** | Early onset preeclampsia; passage of vesicular tissue; absent fetal parts/FHS; "snowstorm" appearance on USG. |
| **Uterine Fibroid** | Firm, irregular masses felt on the uterus; confirmed by USG showing myometrial nodules. |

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
