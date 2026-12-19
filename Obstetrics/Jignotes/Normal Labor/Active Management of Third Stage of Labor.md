---
status: pending
tags: []
subject: Obstetrics
topic: Normal Labor
up: 86
---

# Active Management of Third Stage of Labor

### Active Management of the Third Stage of Labor (AMTSL)

The [[Clinical Course of Labor#Third Stage of Labor|third stage of labor]] begins after the expulsion of the [[Human Chorionic Gonadotropin|fetus]] and ends with the expulsion of the placenta and fetal membranes. The underlying principle of the **Active Management of the Third Stage of Labor (AMTSL)** is to excite powerful uterine contractions within one minute of the delivery of the baby. This physiological intervention facilitates the early separation of the placenta, produces effective myometrial contraction following its separation, and acts as a living ligature to compress the bleeding vessels at the placental site.

It is a universally recommended practice by the [[World Health Organization#World Health Organization|World Health Organization]] (WHO) for all institutional deliveries to prevent [[postpartum hemorrhage]] (PPH).

### Core Components of AMTSL

According to recent guidelines, the sequential steps in AMTSL consist of the following:

1. **Administration of a Uterotonic Agent:** This is the most crucial step. A parenteral uterotonic must be administered within **1 minute** of the delivery of the baby or immediately after the delivery of the anterior shoulder. 
2. **[[Delayed Cord Clamping]]:** The umbilical cord is clamped **1 to 3 minutes** after birth (or until cord pulsations cease). This allows for placental transfusion, transferring approximately 80 mL of blood to the neonate and preventing neonatal [[Definition and Classification of Anemia|anemia]].
3. **Controlled Cord Traction (CCT):** A specialized technique used to deliver the placenta safely and expeditiously, but *only* applied once the [[uterus]] is hard and contracted.
4. **Uterine Massage:** Immediately after the delivery of the placenta, the uterine fundus is massaged to ensure it remains well-contracted and to expel any accumulating blood clots.

> **Mnemonic for the steps of AMTSL:**
> **U**nited **C**are **T**o **M**others
> **U**terotonic administration
> **C**ord clamping (Delayed)
> **T**raction (Controlled cord traction)
> **M**assage (Uterine massage)

### Pharmacotherapeutics: Uterotonics in AMTSL

The choice of the uterotonic agent depends on availability, the patient's medical history, and institutional protocols. 

| Uterotonic Agent | Dose & Route | Remarks & Contraindications |
| :--- | :--- | :--- |
| **[[Oxytocin]]** (Drug of Choice) | 10 IU IM or slow IV infusion | Extremely safe. Must **never** be given as a rapid IV bolus as it causes severe [[Postural Hypotension\|hypotension]] and [[cardiac arrhythmias]]. |
| **Methylergometrine** (Methergin) | 0.2 mg IM or IV | Excellent sustained contraction. **Contraindicated** in severe preeclampsia, [[eclampsia]], and heart disease due to the risk of severe [[Systemic hypertension\|hypertension]] and tetanic uterine contractions. |
| **[[Misoprostol]]** (PGE1) | 600 mcg Orally or Sublingually | Heat and water-stable, making it ideal for low-resource settings. Can cause transient [[hyperthermia]] and [[Epidemiology & control of acute diarrheal disease\|diarrhea]]. |
| **[[Carbetocin]]** | 100 mcg slow IV | Long-acting oxytocin analogue. |
| **Carboprost** (15-methyl PGF2α) | 250 mcg IM | Effective but causes significant bronchospasm. **Contraindicated** in [[asthma]]. |

### Technique of Controlled Cord Traction

The expulsion of the placenta is aided by a specific manipulative procedure known as the **Modified Brandt-Andrews method**. Gentleness, patience, and care are prerequisites to prevent incomplete delivery of the fetal membranes or [[Inversion of the Uterus#Uterine Inversion|uterine inversion]].

* **Prerequisite:** The procedure is *only* to be adopted when the uterus is firm, hard, and contracted.
* **Counter-traction:** The palmar surface of the fingers of the left hand is placed just above the symphysis pubis, approximately at the junction of the upper uterine segment and lower uterine segment. The body of the uterus is pushed upwards and backwards toward the umbilicus.
* **Traction:** Simultaneously, the right hand holds the clamp on the umbilical cord and applies a steady tension in a downward and backward direction.
* **Delivery of membranes:** Once the placenta presents at the introitus, it is caught by both hands and twisted round and round to ensure the fetal membranes are peeled off the uterine wall completely without leaving behind any retained placental tissue.

> [!warning] Diagram Alert
> illustration of the modified Brandt-Andrews method of controlled cord traction showing the left hand applying upward counter-pressure above the symphysis pubis and the right hand applying steady downward traction on the umbilical cord

### Advantages vs. Disadvantages of AMTSL

| Advantages | Disadvantages |
| :--- | :--- |
| Minimizes blood loss in the third stage to approximately 1/5th. | Slight increased incidence of [[retained placenta]] (1–2%). |
| Shortens the duration of the third stage of labor to half (from ~15 mins to ~5-10 mins). | Secondary increase in the incidence of manual removal of placenta. |
| Drastically reduces the incidence of atonic postpartum hemorrhage. | Can cause severe fetal asphyxia if administered prematurely in undiagnosed twins. |

### Special Precautions: Undiagnosed Twins
It is imperative to limit the use of [[Active Management of Third Stage of Labour|AMTSL]] exclusively to singleton pregnancies or *only after* the delivery of the second baby in multifetal gestation. Accidental administration of a uterotonic agent following the delivery of the first baby in an undiagnosed twin pregnancy will cause a tetanic uterine contraction, producing grave danger of [[hypoxia]] and [[asphyxia]] to the unborn second baby. Always palpate the abdomen to rule out a second fetus before administering the uterotonic drug.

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
