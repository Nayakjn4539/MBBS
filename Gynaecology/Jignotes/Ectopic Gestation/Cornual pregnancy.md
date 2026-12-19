---
status: pending
tags: []
subject: Gynaecology
topic: Ectopic Gestation
up: 154
---


# Cornual Pregnancy (Interstitial Pregnancy)

### Definition and Terminology
While often used interchangeably in clinical practice, there is a distinct anatomical difference:
*   **Interstitial Pregnancy:** Implantation of the fertilized ovum in the proximal portion of the fallopian tube that lies within the muscular wall of the [[uterus]].
*   **Cornual Pregnancy (Strict Definition):** Pregnancy developing in the rudimentary horn of a bicornuate uterus or a septate uterus.
*   **Significance:** Both are rare forms of [[ectopic pregnancy]] but are notoriously dangerous due to high vascularity and potential for massive hemorrhage.

> [!warning] Diagram Alert
> Coronal section of the uterus showing the difference between an Interstitial pregnancy (in the tubal wall) and a true Cornual pregnancy (in a rudimentary horn)

### Pathophysiology
*   **Site:** The pregnancy implants in the segment of the tube that traverses the uterine myometrium.
*   **Distensibility:** Because this portion of the tube is surrounded by myometrium, it is more distensible than the rest of the tube. Consequently, rupture usually occurs **later** than other tubal pregnancies, often persisting into the late first or early second trimester (e.g., 7–12 weeks).
*   **Vascularity:** The area is richly supplied by the anastomosis of the uterine artery and ovarian artery. Rupture at this site leads to catastrophic, profuse intraperitoneal hemorrhage.

### Clinical Features
1.  **History:**
    *   Period of [[amenorrhea]] (often longer than typical tubal ectopics).
    *   Abdominal pain (may be severe and acute upon rupture).
    *   Risk factors: Previous salpingectomy, IVF (in vitro fertilization), uterine anomalies, or previous ectopic pregnancy.
2.  **Symptoms:**
    *   Abdominal pain.
    *   Vaginal bleeding.
    *   Signs of hypovolemic shock (collapse, tachycardia, hypotension) are common at presentation due to massive bleeding.
3.  **Physical Examination:**
    *   **Asymmetric Uterus:** A palpable mass may be felt at one uterine cornu, which may be tender.
    *   **Hemodynamic Instability:** Often present if ruptured.

### Diagnosis
Diagnosis can be challenging and is primarily based on imaging.
*   **Transvaginal Ultrasonography (TVS):**
    *   Visualization of a gestational sac surrounded by a thin rim of myometrium (< 5 mm) located eccentrically in the uterine cornu.
    *   **Interstitial Line Sign:** An echogenic line extending from the endometrial cavity to the ectopic sac (diagnostic specificity).
    *   Empty uterine cavity.
*   **Laparoscopy:** Can be used for diagnosis if USG is equivocal and the patient is stable.

### Differential Diagnosis
| Condition | Differentiating Features |
| :--- | :--- |
| **Angular Pregnancy** | Intrauterine pregnancy implanted in the lateral angle of the cavity; usually viable and can proceed to term (though high risk). |
| **Eccentric IUP** | Normal intrauterine pregnancy implanted laterally; surrounded by thick myometrium. |
| **Bicornuate Uterus** | Pregnancy in one horn of a bicornuate uterus (requires differentiation via 3D USG or MRI). |
| **Ovarian Tumor** | Adnexal mass separate from the uterus; no gestational sac characteristics. |

### Management
Management depends on the hemodynamic stability of the patient and the size of the gestation.

#### 1. Medical Management
Reserved for hemodynamically stable patients with unruptured pregnancies.
*   **Systemic Methotrexate (MTX):**
    *   Systemic [[Methotrexate]] is a first-line option for early, unruptured cases.
    *   Success depends on initial $\beta$-hCG levels and sac size.
*   **Local Injection:**
    *   Direct injection of **Methotrexate** or **Potassium Chloride (KCl)** into the gestational sac under ultrasound or laparoscopic guidance.
    *   Useful for heterotopic pregnancies (to preserve the intrauterine pregnancy) or to minimize systemic side effects.

#### 2. Surgical Management
Indicated for ruptured cases, hemodynamically unstable patients, or failed medical management.
*   **Laparotomy:** Often required for ruptured cases with massive hemoperitoneum to control bleeding quickly.
*   **Laparoscopy:** Feasible for unruptured cases or stable patients in skilled hands.
*   **Procedures:**
    *   **Cornuostomy:** Incision into the cornual aspect to remove the pregnancy, followed by repair.
    *   **Cornual Resection (Wedge Resection):** Excision of the interstitial portion of the tube and the surrounding myometrium. This is the traditional surgical treatment.
    *   **Hysterectomy:** May be necessary in cases of uncontrollable hemorrhage or massive uterine destruction, especially in multiparous women.

#### 3. Adjunctive Techniques
*   **Uterine Artery Embolization (UAE):** Can be used pre-operatively to reduce bleeding or to control hemorrhage.

### Complications and Prognosis
*   **Maternal Mortality:** Historically higher than other ectopics due to massive hemorrhage and shock.
*   **Uterine Rupture:** There is a risk of [[uterine rupture]] in subsequent pregnancies due to the scar on the myometrium. Elective [[Cesarean section]] is often recommended for future deliveries.

### Mnemonic for Clinical Features
**C-O-R-N-U-A**
*   **C**ornual location (proximal tube/rudimentary horn)
*   **O**ff-center gestational sac (eccentric on USG)
*   **R**upture occurs **LATE** (8–12 weeks)
*   **N**ear fatal hemorrhage (highly vascular)
*   **U**terine artery anastomosis (source of heavy bleeding)
*   **A**void pregnancy till healed (risk of scar rupture)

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
