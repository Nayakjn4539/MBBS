---
status: pending
tags: []
subject: Gynaecology
topic: Ectopic Gestation
up: 153
---
# Interstitial Pregnancy

### Definition and Anatomy
Interstitial pregnancy is a specific and rare type of [[ectopic pregnancy]] where the implantation of the fertilized ovum occurs in the proximal segment of the fallopian tube that traverses the muscular wall of the [[uterus]].

*   **Location:** The gestational sac is embedded within the **myometrium** of the uterine cornu.
*   **Terminology:** It is often clinically referred to as a **cornual pregnancy**, though strictly speaking, a cornual pregnancy implies implantation in the rudimentary horn of a bicornuate uterus.

> [!warning] Diagram Alert
> Coronal view of the uterus showing the interstitial part of the fallopian tube embedded in the uterine wall with an ectopic sac

### Clinical Significance and Pathophysiology
The unique anatomical location gives interstitial pregnancy distinct clinical characteristics compared to other tubal pregnancies:

1.  **Delayed Rupture:** Because the myometrium surrounds this section of the tube, it is more distensible than the ampulla or isthmus. Consequently, the pregnancy can advance to **12–16 weeks** of gestation before rupture occurs.
2.  **Catastrophic Hemorrhage:** The interstitial area is highly vascular, supplied by the anastomosis of the uterine artery and ovarian artery. Rupture at this site typically results in **profuse intra-abdominal bleeding**, leading to rapid hypovolemic [[shock]] and high maternal mortality rates.
3.  **Diagnostic Challenge:** Due to its location, it can be confused with an eccentric intrauterine pregnancy or a bicornuate uterus on examination.

### Diagnosis
Early diagnosis is critical to prevent fatal hemorrhage.

#### 1. Clinical Presentation
*   **Amenorrhea:** History of missed period.
*   **Abdominal Pain:** Can be severe; typically localized to one side.
*   **Vaginal Bleeding:** May or may not be present initially.
*   **Acute Rupture:** Sudden onset of severe abdominal pain, collapse, and signs of hemoperitoneum (hypotension, tachycardia).

#### 2. Ultrasound Findings (Transvaginal Sonography - TVS)
*   **Empty Uterine Cavity:** Absence of a gestational sac within the endometrial cavity.
*   **Eccentric Sac:** A gestational sac is seen separately from the uterine cavity but intimately associated with the uterine cornu.
*   **Interstitial Line Sign:** An echogenic line extending from the endometrial cavity to the gestational sac (highly specific).
*   **Myometrial Mantle:** The sac is surrounded by a thin layer of myometrium (often < 5mm).

### Management
The management depends on the hemodynamic status of the patient and the integrity of the uterine wall.

#### A. Surgical Management
Surgery is often preferred due to the high risk of hemorrhage or if the pregnancy is ruptured.

| Procedure | Indication/Description |
| :--- | :--- |
| **Laparotomy** | Indicated for hemodynamically unstable patients with ruptured interstitial pregnancy. "Open and see" approach is best when the patient is unstable. |
| **Laparoscopy** | Can be performed in hemodynamically stable patients with unruptured pregnancy by skilled surgeons. |
| **Cornuostomy** | Incision into the cornu to remove the products of conception, followed by repair. Often involves "wedge resection". |
| **Salpingectomy** | Removal of the tube, often requiring resection of the interstitial portion (cornual wedge resection). |
| **Hysterectomy** | May be necessary in cases of uncontrollable hemorrhage or in multiparous women where fertility preservation is not a goal. |

**Key Surgical Note:** When performing a Cornuostomy or wedge resection, the repair must be robust. There is a risk of **uterine rupture** during a subsequent pregnancy at the site of the repair.

#### B. Medical Management
Medical therapy is an option for hemodynamically stable patients with an unruptured interstitial pregnancy.

*   **Systemic Methotrexate (MTX):** Systemic administration of [[methotrexate]] can be used if criteria are met (hemodynamically stable, no rupture).
*   **Local Injection:** Direct local injection of **methotrexate** or **potassium chloride (KCl)** into the gestational sac under ultrasound or laparoscopic guidance.
*   **Combined Therapy:** Systemic MTX combined with local injection.

#### C. Conservative/Interventional Techniques
*   **Uterine Artery Embolization (UAE):** Can be used to control hemorrhage or as an adjunct to conservative management.

### Differential Diagnosis
It is crucial to differentiate interstitial pregnancy from:
1.  **Angular Pregnancy:** Implantation in the lateral angle of the uterine cavity (intrauterine).
2.  **Cornual Pregnancy:** Pregnancy in a rudimentary horn of a congenitally anomalous uterus.
3.  **Eccentric Intrauterine Pregnancy:** Normal pregnancy implanted laterally.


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
