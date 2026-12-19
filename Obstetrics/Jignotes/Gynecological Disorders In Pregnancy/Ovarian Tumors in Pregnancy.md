---
status: pending
tags: []
subject: Obstetrics
topic: Gynecological Disorders In Pregnancy
up: 148
---

# Ovarian Tumors in Pregnancy

### Types and Incidence of Ovarian Tumors in Pregnancy

Ovarian tumors complicating pregnancy are relatively uncommon but require careful evaluation to rule out malignancy and prevent acute complications. The majority of these masses are asymptomatic and are detected incidentally during routine antenatal [[ultrasonography]].

**Key "Most Common" Facts in Pregnancy:**
*   **Most common ovarian tumor overall (often remains undiagnosed):** Serous cystadenoma.
*   **Most common benign tumor diagnosed:** [[Dermoid cyst]] (Mature cystic teratoma).
*   **Most common tumor to undergo torsion:** Dermoid cyst.
*   **Most common time for torsion:** End of the first trimester and/or the puerperium.
*   **Most common malignant ovarian tumor:** [[Dysgerminoma]] (a type of germ cell tumor). 

### Clinical Presentation

Most ovarian masses in pregnant women are entirely asymptomatic. When symptomatic, the presentation may include:
*   **Dull aching pain:** Due to stretching of the ovarian capsule or pressure on surrounding pelvic structures.
*   **Pressure symptoms:** Increased urinary frequency or constipation.
*   **Acute abdominal pain:** Strongly indicates a surgical emergency such as torsion, rupture, or hemorrhage into the cyst.
*   **Abdominal distension:** Disproportionate to the gestational age.

### Maternal and Fetal Complications

If left untreated or unmonitored, an ovarian cyst can lead to severe complications affecting both the mother and the fetus.

*   **Torsion:** The most frequent complication. The rising pregnant [[uterus]] pulls the adnexa out of the pelvis, stretching the infundibulopelvic ligament and making the ovary prone to twisting. It is most common at the end of the first trimester (as the uterus becomes an abdominal organ) and during the puerperium (due to sudden uterine involution and abdominal laxity).
*   **Rupture and Hemorrhage:** Can mimic a ruptured ectopic pregnancy or [[abruptio placentae]], leading to hemoperitoneum and maternal shock.
*   **Infection:** Ischemia following torsion can lead to necrosis and subsequent infection.
*   **[[Obstructed Labor]]:** A large tumor may get impacted in the pouch of Douglas, physically blocking the descent of the fetal head during delivery.
*   **Malignant Transformation:** Though rare, any rapidly growing mass must be evaluated for ovarian malignancy.

### Diagnosis and Evaluation

Diagnostic modalities must be carefully chosen to ensure fetal safety while providing accurate information regarding the adnexal mass.

#### 1. Imaging Modalities
*   **Ultrasonography (USG):** The gold standard and first-line imaging modality. It safely determines the size, consistency (cystic, solid, or mixed), bilaterality, and presence of septations or papillary excrescences. 
    *   *Simple anechoic cysts <5 cm* are almost always physiological corpus luteum cysts.
    *   *Complex cysts* with echogenic spots and shadowing indicate a dermoid cyst.
*   **[[Magnetic Resonance Imaging#Magnetic Resonance Imaging|Magnetic Resonance Imaging]] (MRI):** Used if ultrasound findings are indeterminate. MRI provides excellent soft-tissue contrast without ionizing radiation and is highly accurate for evaluating complex pelvic masses and parametrial extension.

#### 2. [[Mucinous tumours of ovary#Tumor Markers|Tumor Markers]]
The use of tumor markers in pregnancy is limited because normal physiological changes of pregnancy can elevate their levels, leading to false positives:
*   **CA-125:** Naturally elevated in the first trimester and early puerperium. 
*   **[[Alpha Fetoprotein|Alpha-fetoprotein]] (AFP) and [[Human Chorionic Gonadotropin]] (hCG):** Produced by the normal fetus and placenta, limiting their utility for diagnosing germ cell tumors like endodermal sinus tumor or [[choriocarcinoma]].
*   **[[Lactate Dehydrogenase]] (LDH) and Placental Alkaline Phosphatase (PLAP):** Can be useful if dysgerminoma is highly suspected.

> [!warning] Diagram Alert
> Algorithm detailing the diagnostic workup and triaging of a pregnant patient presenting with an adnexal mass based on USG findings and gestational age

### Management Protocol

Management depends heavily on the gestational age, the size and characteristics of the cyst, and the presence of acute symptoms. 

#### General Principles
1.  **Asymptomatic simple cysts < 5-7 cm:** Usually functional cysts (e.g., corpus luteum cysts). Managed expectantly with wait and watch. They typically regress spontaneously by 12-14 weeks of gestation.
2.  **Surgical Intervention:** Indicated for any ovarian mass showing high-risk malignant features on USG, cysts > 7-10 cm that persist into the second trimester, or any acute complication.

#### Trimester-Wise Management

| Gestational Age | Management Strategy | Rationale |
| :--- | :--- | :--- |
| **First Trimester** | **Wait and watch** (Expectant management). Regular USG follow-up. | Surgery is avoided due to the high risk of inducing [[abortion]] and interfering with the [[corpus luteum]] which maintains the pregnancy until the placenta takes over. |
| **Second Trimester** (14-16 weeks) | **Surgical removal** (ovariotomy / cystectomy) if the cyst is >7 cm, persistent, or complex. | This is the *safest* period for surgery. The placenta has taken over progesterone production, the risk of abortion is lower, and the uterus is not yet large enough to obscure the surgical field. |
| **Third Trimester** | **Wait and watch** if asymptomatic. If surgery is unavoidable, it may trigger [[preterm labor]]. | The enlarged gravid uterus makes abdominal access difficult. Usually, the mass is removed at the time of [[cesarean section]] or postpartum. |
| **Puerperium** | **Immediate removal** if diagnosed or symptomatic. | There is a high incidence of torsion during the postpartum period due to the sudden decrease in uterine size and lax abdominal walls. |

#### Management of Surgical Emergencies
In cases of acute emergencies like **torsion**, **rupture**, or **severe hemorrhage**, immediate surgical intervention (laparoscopy or [[Septic Abortion#Laparotomy|laparotomy]]) is mandated **irrespective of the gestational age**. The primary goal is maternal stabilization and saving the ovarian tissue if possible via untwisting, while minimizing fetal hypoxia.

#### Management of Malignant Ovarian Tumors
*   If malignancy is strongly suspected or confirmed (e.g., dysgerminoma), a complete staging laparotomy may be required. 
*   In early-stage disease in young females desiring to continue the pregnancy, a conservative **unilateral salpingo-oophorectomy** is performed.
*   Postoperative [[Chemotherapy of Multi-bacillary Leprosy|chemotherapy]] (if indicated) can generally be administered safely during the second and third trimesters, avoiding the critical organogenesis period of the first trimester.

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
