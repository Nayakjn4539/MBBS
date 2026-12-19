---
status: pending
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 292
---

# Define the objectives of Antenatal care. Enumerate the

### **Objectives of Antenatal Care**

The primary aim of antenatal care (ANC) is to ensure a healthy mother and a healthy baby at the end of a pregnancy. The core objectives include:

1.  **To promote, protect, and maintain** the physical and mental health of the mother during pregnancy.
2.  **To detect "high-risk" cases** early and provide them with special attention and skilled care.
3.  **To foresee complications** and prevent them before they become life-threatening.
4.  **To remove anxiety and dread** associated with delivery through proper psychological preparation.
5.  **To reduce maternal and infant mortality** and morbidity.
6.  **To teach the mother** the elements of child care, nutrition, personal hygiene, and environmental sanitation (Mothercraft).
7.  **To sensitize the mother** to the need for family planning and provide advice to those seeking medical termination of pregnancy (MTP).
8.  **To attend to the under-fives** accompanying the mother to the clinic.

> **💡 Mnemonic to remember ANC Objectives:** 
> **"PRAMS C**an **H**elp **F**amilies**"**
> *   **P**romote and protect maternal health
> *   **R**educe mortality & morbidity (maternal and infant)
> *   **A**ttend to under-fives accompanying the mother
> *   **M**othercraft teaching (nutrition, hygiene, child care)
> *   **S**ensitize for family planning
> *   **C**omplications (foresee and prevent)
> *   **H**igh-risk case detection
> *   **F**ear and anxiety removal 

***

### **Health Education of Antenatal Women (First to Third Trimester)**

Health education (prenatal advice) is a critical component of ANC because a pregnant woman is highly receptive to advice concerning herself and her baby. 

| Category | Educational Advice & Interventions |
| :--- | :--- |
| **<u>Diet & Nutrition</u>** | • Eat a balanced diet of choice, salted to taste.<br>• Need an **extra 350 kcal/day** during pregnancy.<br>• Increase intake of green leafy vegetables, fruits, eggs, nuts, and non-veg diet.<br>• Start **Iron and Folic Acid (IFA)** supplementation (100 mg elemental iron + 500 mcg FA) *after the first trimester* to avoid aggravating nausea, continuing for at least 100-180 days. |
| **<u>Rest & Sleep</u>** | • Sleep for at least **8 hours at night** and **2 hours during the day**.<br>• Advise the mother to sleep in the **left lateral position** to prevent supine hypotension. |
| **<u>Personal Hygiene</u>** | • Bathe twice daily, cut nails, wear clean clothes, and ensure proper hand washing.<br>• Pay special attention to **dental care** and oral hygiene. |
| **<u>Physical Activity</u>** | • Perform at least 30 minutes of mild household activities, moderate aerobics, or prenatal yoga daily (150 mins/week).<br>• Avoid heavy manual labour, especially in late pregnancy, as it may adversely affect the fetus. |
| **<u>Bowel Habits</u>** | • Prevent constipation (common due to prolonged transit time and uterine compression) by consuming high-fiber diets, green leafy vegetables, and plenty of fluids. |
| **<u>Addictions</u>** | • **Smoking:** Must be stopped. Nicotine causes vasoconstriction leading to placental insufficiency, low birth weight (LBW), and increased perinatal mortality.<br>• **Alcohol:** Avoid completely. It causes Fetal Alcohol Syndrome (FAS), intrauterine growth retardation, and spontaneous abortions. |
| **<u>Drugs & Radiation</u>** | • Avoid non-essential drugs (e.g., thalidomide, streptomycin, corticosteroids), especially in the 1st trimester during embryogenesis, to prevent teratogenic effects.<br>• Avoid abdominal X-rays and radiation exposure. |
| **<u>Sexual Intercourse</u>** | • Avoid during the **1st trimester** (especially if there is a history of previous abortions).<br>• Avoid from the **36th week** of pregnancy until 6 weeks post-delivery to prevent infections. |
| **<u>Birth Preparedness</u>** | • Identify the hospital, arrange transport, prepare a clean delivery kit, and identify a potential blood donor in advance. |

*Clinical Relevance:* Folic acid supplementation should ideally begin *pre-conceptionally* and continue through the 1st trimester to prevent Neural Tube Defects (NTDs). Iron is withheld in the first trimester to prevent exacerbation of pregnancy-induced hyperemesis. 

***

### **Danger Signs in Pregnancy (Immediate Hospital Referral)**

Mothers must be clearly educated to report to the hospital *immediately* if they experience any of the following warning signals:

1.  **Bleeding per Vaginum:** Indicates conditions like Placenta Previa, Abruptio Placentae, or threatened abortion.
2.  **Escape of fluid from vagina (Leaking PV):** Indicates Premature Rupture of Membranes (PROM).
3.  **Severe Headache & Blurring / Dimness of Vision:** Classic impending signs of Eclampsia.
4.  **Fits or Convulsions:** Indicates Eclampsia, a medical emergency.
5.  **Swelling (Edema) of the face, hands, and all over the body:** While mild pedal edema can be physiological, facial or generalized edema points towards Pregnancy-Induced Hypertension (PIH) / Pre-eclampsia.
6.  **Severe Abdominal or Epigastric Pain:** Associated with HELLP syndrome, severe Pre-eclampsia, or placental abruption.
7.  **High Fever:** Could indicate maternal infections which threaten both maternal and fetal life.
8.  **Decreased or Absent Fetal Movements:** A direct indicator of fetal distress or intrauterine death.
9.  **Persistent Vomiting (Hyperemesis):** Can lead to severe dehydration and electrolyte imbalance.
10. **Labour pains lasting > 12 hours:** Indicates prolonged/obstructed labour.

> **💡 Mnemonic to remember Danger Signs:**
> **"BLEEDING"**
> *   **B**leeding per vaginum 
> *   **L**eaking fluid (Premature rupture of membranes)
> *   **E**dema (Generalized, face, and hands)
> *   **E**pigastric pain / Extreme headache
> *   **D**ecreased fetal movements
> *   **I**mpaired vision (blurring)
> *   **N**ausea & persistent vomiting
> *   **G**eneralized fits (Convulsions) & Great fever

> [!warning] Diagram Alert
> Flowchart illustrating the Triage of Antenatal Danger Signs leading to Immediate Obstetric Referral versus Routine Care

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
