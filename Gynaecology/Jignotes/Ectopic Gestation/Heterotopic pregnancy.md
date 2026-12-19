---
status: pending
tags: []
subject: Gynaecology
topic: Ectopic Gestation
up: 159
---

# Heterotopic Pregnancy

### Definition
Heterotopic pregnancy is defined as the **simultaneous coexistence** of an intrauterine pregnancy and an [[ectopic pregnancy]]. Ideally, one gestation is implanted normally within the endometrial cavity, while the other is implanted outside the uterus, most commonly in the fallopian tube.

> [!warning] Diagram Alert
> schematic drawing showing a uterus with a normal gestational sac inside the cavity and a simultaneous ectopic mass in the ampulla of the fallopian tube

---

### Incidence and Epidemiology
The incidence varies significantly based on the method of conception:
*   **Spontaneous Conception:** It is a rare event, estimated to occur in **1 in 30,000** to **1 in 50,000** pregnancies.
*   **Assisted Reproductive Technology (Antiretroviral Drugs):** The incidence rises dramatically to **1% to 3.4%** in pregnancies resulting from in vitro fertilization (IVF) or ovulation induction.

### Risk Factors
The risk factors generally mirror those of tubal ectopic pregnancy, with a specific emphasis on fertility treatments:
*   **[[Assisted Reproductive Technology]] (ART):** This is the single most significant risk factor. The transfer of multiple embryos increases the likelihood.
*   **Tubal Factor Infertility:** Previous tubal surgery, [[salpingitis]], or [[pelvic inflammatory disease]] (PID).
*   **Pelvic Adhesions:** Prior abdominal surgeries.
*   **Smoking**.

---

### Clinical Features
Diagnosis is often delayed because symptoms can be attributed to the existing intrauterine pregnancy or complications of IVF (like [[ovarian hyperstimulation syndrome]]).
*   **Abdominal Pain:** The most common presenting symptom. It may be diffuse or localized to the adnexa.
*   **Vaginal Bleeding:** Spotting or bleeding may occur, often mistaken for a threatened abortion of the intrauterine pregnancy.
*   **Peritoneal Irritation:** Signs of hemoperitoneum if the ectopic component ruptures.
*   **Asymptomatic:** Some patients are asymptomatic, and the condition is an incidental finding during routine ultrasound.

### Diagnostic Challenges
*   **False Reassurance:** The visualization of a viable intrauterine pregnancy on ultrasound often leads the sonographer to stop looking for other pathology, leading to a missed diagnosis of the concurrent ectopic gestation.
*   **Ovarian Hyperstimulation:** In IVF patients, enlarged, multicystic ovaries due to ovarian hyperstimulation syndrome (OHSS) can obscure adnexal masses, making sonographic interpretation difficult.
*   **Beta-hCG Levels:** Serial quantitative beta-hCG levels are **not useful** in diagnosing heterotopic pregnancy. The viable intrauterine placenta produces appropriate rises in hCG, masking the abnormal production expected from an ectopic gestation.

---

### Diagnosis
*   **Transvaginal Ultrasound (TVS):** This is the primary imaging modality, though sensitivity is lower (only 26% diagnosed by TVS in some studies) due to the factors mentioned above.
    *   **diagnostic Criteria:** Visualization of an intrauterine sac *plus* an adnexal mass (separate from the ovary) or a specific extrauterine gestational sac with a yolk sac/embryo.
*   **Laparoscopy:** Often diagnosed definitively during surgical exploration for investigating pelvic pain or suspected appendicitis/torsion in a pregnant patient.

### Management
The primary goal is to **treat the ectopic gestation while preserving the viable intrauterine pregnancy**.

#### 1. Medical Management
*   **Systemic [[Methotrexate]]:** This is **CONTRAINDICATED**. Systemic methotrexate will harm or kill the viable intrauterine fetus.
*   **Local Injection:** Ultrasound-guided injection of **potassium chloride (KCl)** or hyperosmolar glucose directly into the ectopic gestational sac is an option. This is particularly useful for:
    *   [[Interstitial pregnancy]] (cornual).
    *   Cervical pregnancy.
    *   Cesarean scar pregnancy.
    *   Hemodynamically stable patients where surgery poses a high risk to the intrauterine pregnancy.

#### 2. Surgical Management
Surgery is the standard of care for tubal heterotopic pregnancies.
*   **Laparoscopy:** The preferred method in hemodynamically stable patients.
    *   **Procedure:** Salpingectomy is generally preferred over salpingostomy to minimize bleeding and persistent trophoblast, which could complicate the ongoing pregnancy.
    *   **Precaution:** Minimal manipulation of the uterus is required to avoid disturbing the intrauterine pregnancy.
*   **[[Septic Abortion#Laparotomy|Laparotomy]]:** Indicated for hemodynamically unstable patients (ruptured ectopic with shock).

#### 3. Expectant Management
This is rarely recommended due to the high risk of rupture and catastrophic hemorrhage endangering both the mother and the intrauterine fetus.

### Prognosis
*   **Intrauterine Fetus:** Generally good. After successful treatment of the ectopic component (via laparoscopy, laparotomy, or injection), the overall delivery rate for the intrauterine pregnancy is nearly **70%**.
*   **Maternal:** Mortality is low with prompt diagnosis and intervention but higher than solitary ectopic pregnancy due to delayed diagnosis.

---

### Comparison: Ectopic vs. Heterotopic Management

| Feature | Solitary Ectopic Pregnancy | Heterotopic Pregnancy |
| :--- | :--- | :--- |
| **Beta-hCG** | Useful for diagnosis (doubling time) and follow-up | **Not useful** (masked by IUP) |
| **Systemic Methotrexate** | First-line for unruptured, stable cases | **Contraindicated** (toxic to IUP) |
| **Surgery** | Salpingostomy or Salpingectomy | **Salpingectomy** preferred; Minimal uterine handling |
| **Local Injection** | Rarely used (cervical/cornual) | Useful alternative (KCl) to protect IUP |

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
