---
status: pending
tags: []
subject: Obstetrics
topic: Population Dynamics And Control Of Conception
up: 257
---

# Maternal Mortality

### Definitions and Metrics

**Maternal Death**
The [[World Health Organization#World Health Organization|World Health Organization]] defines a maternal death as the death of a woman while pregnant or within 42 days of the termination of pregnancy, irrespective of the duration and the site of the pregnancy. The death must be from any cause related to or aggravated by the pregnancy or its management, but *not* from accidental or incidental causes.

**[[Indicators of Health|Maternal Mortality Ratio]] (MMR)**
This is the most sensitive index reflecting the quality of the [[health care delivery system]] of a country. 
*   **Formula**: (Number of maternal deaths / Number of live births) × 100,000.
*   **Global Burden**: Developed countries typically have an MMR of 4–40 per 100,000 live births, whereas developing countries range from 100–700. 

---

### Classification of Maternal Deaths

> [!warning] Diagram Alert
> Flowchart illustrating the classification of maternal deaths into Direct, Indirect, and Non-obstetric (Fortuitous) causes

Maternal deaths are broadly classified into three major categories:

#### 1. Direct Obstetric Deaths
These account for approximately 75% of all maternal deaths. They result directly from obstetric complications of the pregnancy state (pregnancy, labor, and puerperium), from interventions, omissions, incorrect treatment, or from a chain of events resulting from any of the above.

#### 2. Indirect Obstetric Deaths
These result from previously existing diseases or diseases that developed during pregnancy, which were not due to direct obstetric causes but were aggravated by the physiological effects of pregnancy.

#### 3. Non-Obstetric Deaths (Fortuitous)
Deaths resulting from accidental or incidental causes entirely unrelated to the pregnancy (e.g., road traffic accidents, malignancies).

---

### Major Causes of Maternal Mortality

| Category | Specific Causes | Estimated Contribution (%) |
| :--- | :--- | :--- |
| **Direct Causes** | Obstetric Hemorrhage ([[Antepartum Hemorrhage]], [[Postpartum Hemorrhage]]) | 20–25% |
| | [[Hypertensive Disorders in Pregnancy\|Hypertensive Disorders of Pregnancy]] ([[Pre-eclampsia]], [[Eclampsia]]) | 20–25% |
| | [[Puerperal Sepsis]] and Pelvic Infections | 15–20% |
| | Unsafe Abortion | 10–13% |
| | [[Obstructed Labor]] and Ruptured Uterus | 8% |
| | Ectopic Gestation, [[Amniotic Fluid Embolism]], Anesthetic Accidents | < 5% |
| **Indirect Causes** | Severe Anemia | 15–20% |
| | Viral Hepatitis | 5–10% |
| | Cardiac Disease | Variable |

*Mnemonic to remember the major direct causes of maternal mortality:*
**HHOPS**
*   **H**emorrhage
*   **H**ypertension
*   **O**bstructed labor
*   **P**uerperal sepsis
*   **S**afe abortion lacking (Unsafe Abortion)

---

### Role of Population Dynamics and Control of Conception

The intersection of population dynamics and maternal mortality is critical. High maternal mortality in developing nations is deeply rooted in unregulated fertility, inadequate family planning services, and socio-demographic barriers.

*   **Unregulated Fertility**: Frequent and closely spaced pregnancies deplete maternal nutrient stores (leading to maternal depletion syndrome and severe anemia), drastically increasing the risk of obstetric hemorrhage and [[maternal morbidity]].
*   **Unwanted Pregnancies and Unsafe Abortions**: Lack of access to effective [[Human Immunodeficiency Virus#Contraception|contraception]] directly increases the incidence of unwanted pregnancies. A significant proportion of these culminate in unsafe abortions performed by untrained personnel in unhygienic conditions, contributing to 10-13% of all maternal deaths globally.
*   **Extremes of Reproductive Age**: Adolescent pregnancies (age < 19) and elderly primigravidas (age > 35) are associated with higher risks of pre-eclampsia, obstructed labor, and [[perinatal mortality]]. Effective [[family planning]] prevents pregnancies in these high-risk age groups.
*   **Grand Multiparity**: Women with a parity of four or more face exponentially higher risks of uterine atony, [[placenta previa]], and [[uterine rupture]]. [[Epilation Forceps#Sterilization|Sterilization]] and long-acting reversible contraceptives (LARCs) directly mitigate this risk.

---

### Preventive Measures and Obstetric Interventions

The majority (80%) of maternal deaths are preventable through evidence-based interventions and systemic improvements.

#### 1. Preconceptional Care and Family Planning
*   Educating the community to utilize family planning services to space births and curb unwanted pregnancies.
*   Screening and optimizing existing medical conditions (e.g., [[diabetes mellitus]], heart disease, [[Definition and Classification of Anemia|anemia]]) prior to conception.

#### 2. [[Grand multipara#Antenatal Care|Antenatal Care]]
*   Early registration and regular [[antenatal visits]] for high-risk screening.
*   Routine iron and folic acid supplementation to eradicate nutritional anemia.
*   Early detection and management of pregnancy-induced hypertension.

#### 3. Safe Abortion Services
*   Expansion of [[Medical Termination of Pregnancy (MTP)]] (MTP) services.
*   Enforcement of legalized abortion practices and provisions for effective post-abortion care to eliminate mortality from [[septic abortion]] and [[uterine perforation]].

#### 4. Intranatal Care and Emergency Obstetric Care (EmOC)
*   **Skilled Birth Attendants (SBA)**: Ensuring 100% institutional deliveries conducted by trained personnel.
*   **[[Levels of Health Care\|First Referral Units]] (FRUs)**: Upgrading community health centers to provide comprehensive EmOC.
*   **Life-saving Interventions**: Availability of blood transfusion facilities, cesarean delivery, manual removal of placenta, and assisted vaginal delivery (forceps/vacuum).
*   **Life-saving Drugs**: Routine use of [[oxytocin]] and [[misoprostol]] for the active management of the third stage of labor (AMTSL) to prevent postpartum hemorrhage; administration of [[magnesium sulfate]] for eclampsia; and broad-spectrum antibiotics for puerperal sepsis.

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
