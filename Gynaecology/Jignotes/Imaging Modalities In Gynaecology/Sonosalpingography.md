---
status: pending
tags: []
subject: Gynaecology
topic: Imaging Modalities In Gynaecology
up: 323
---

# Sonosalpingography

### Sonosalpingography (Sion Test)

**Sonosalpingography**, often performed in conjunction with **Saline Infusion Sonography (SIS)** or **Sonohysterography**, is a non-invasive ultrasound-based procedure used to evaluate the patency of the **[[fallopian tubes]]** and the morphology of the **uterine cavity**.

#### **Definition**
*   It involves the instillation of a contrast medium (usually sterile saline or agitated saline) into the uterine cavity via a catheter while performing **Transvaginal Ultrasonography (TVS)** to visualize the uterine cavity and assess tubal patency.
*   When specifically assessing the tubes using contrast agents (like air-saline), it may be referred to as **Hysterosalpingo-contrast sonography (HyCoSy)**.

#### **Indications**
1.  **Infertility Evaluation:** To assess tubal patency as an alternative to **[[Hysterosalpingography]] (HSG)** or **Laparoscopy**.
2.  **Abnormal Uterine Bleeding (AUB):** To detect intrauterine pathology like polyps or fibroids that may be missed on routine TVS.
3.  **Recurrent Pregnancy Loss:** To identify uterine anomalies (e.g., septate uterus) or adhesions.
4.  **Differentiation of Masses:** To distinguish between **submucous fibroids** and **[[endometrial polyps]]**.
5.  **Müllerian Anomalies:** To evaluate congenital malformations of the uterus.

#### **Procedure**
*   **Timing:** Ideally performed in the **[[proliferative phase]]** of the menstrual cycle (after cessation of menses but before ovulation) to avoid disrupting an early pregnancy and to minimize false positives due to secretory endometrium.
*   **Technique:**
    1.  A speculum is inserted, and the cervix is cleansed.
    2.  A narrow catheter (e.g., **Foley’s catheter** or insemination catheter) is passed through the cervix.
    3.  **Transvaginal ultrasound** probe is introduced.
    4.  **Sterile Saline** is instilled to distend the uterine cavity (for **Sonohysterography**).
    5.  **Agitated Saline** (saline mixed with air to create bubbles) is often used for **Sonosalpingography** to make the fluid echogenic and visible as it passes through the tubes.

#### **Findings and Interpretation**

**1. Uterine Cavity (Sonohysterography)**
*   **Normal:** The cavity appears as an anechoic (black), smooth, fluid-filled space with a thin, symmetrical endometrial lining.
*   **Endometrial Polyps:** Appear as smooth, homogeneously hyperechoic masses arising from the endometrium, outlined by the fluid. They may have a narrow stalk (pedunculated) or broad base (sessile).
*   **Submucous Fibroids:** Appear as hypoechoic, heterogeneous, broad-based masses distorting the cavity boundary. The overlying endometrium is elevated.
*   **Intrauterine Adhesions (Asherman's Syndrome):** Seen as echogenic bands crossing the cavity or preventing full distension.

**2. Tubal Patency (Sonosalpingography)**
*   **Patent Tubes:** The passage of fluid or echogenic bubbles can be tracked through the **fallopian tubes**. Spillage of fluid into the **Pouch of Douglas** (cul-de-sac) indicates at least one tube is patent.
*   **Blocked Tubes (Tubal Occlusion):** No fluid spill is observed in the peritoneum, or the tubes may appear distended (hydrosalpinx) if the distal end is blocked.

> [!warning] Diagram Alert
> Illustration of Sonosalpingography showing a transvaginal probe, a catheter in the uterus instilling fluid, and fluid spilling from the fimbrial ends of the fallopian tubes into the pouch of Douglas.

#### **Advantages**
*   **No Radiation:** Unlike **Hysterosalpingography (HSG)**, it does not use ionizing radiation.
*   **Less Painful:** Generally better tolerated than HSG.
*   **Comprehensive:** Evaluates the ovaries, myometrium, and endometrium in a single sitting (unlike HSG which focuses on the lumen).
*   **Diagnostic Accuracy:** Comparable to **[[Hysteroscopy]]** for diagnosing submucous fibroids and polyps.
*   **Cost-Effective:** Less expensive than MRI or operative hysteroscopy.

#### **Limitations**
*   **Operator Dependent:** Accuracy depends on the skill of the sonographer.
*   **Limited Tubal Visualization:** While spill confirms patency, it does not visualize the full length and architecture of the tube as clearly as HSG (unless specialized contrast is used).
*   **Therapeutic limitation:** Unlike laparoscopy, it is purely diagnostic (though fluid instillation may flush mucus plugs).

#### **Contraindications**
*   Suspected **pregnancy**.
*   Active **[[Pelvic Inflammatory Disease]] (PID)**.
*   Active vaginal or cervical infection.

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
