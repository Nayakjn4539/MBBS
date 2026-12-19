---
status: pending
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 336
---

# Who are “at risk” pregnant women

### **Identification of "At Risk" Pregnant Women**

The central purpose of antenatal care is to identify "high-risk" cases from a large group of expectant mothers as early as possible. This strategy allows healthcare workers to arrange skilled care for those who need it most while continuing to provide appropriate primary care for all mothers. 

Here is the comprehensive list of high-risk criteria identifying an "at-risk" pregnant woman:

#### **1. Maternal Demographic Factors**
*   **Elderly Primigravida:** Women aged **30 years and over** experiencing their first pregnancy.
*   **Teenage/Young Primipara:** Mothers aged less than 16 years.
*   **Short Statured Primi:** Women with a height of **140 cm and below** (Some referral guidelines consider primiparas < 150 cm as high risk for institutional delivery).
*   **Elderly Grandmultiparas:** Women who have had 5 or more previous births.

#### **2. Current Obstetric Complications**
*   **Hypertensive Disorders:** Pre-eclampsia, eclampsia, or history of convulsions during the current pregnancy.
*   **Bleeding:** Antepartum haemorrhage (APH) or threatened abortion.
*   **Uterine Overdistension:** Multiple pregnancies (twins) and Hydramnios (polyhydramnios/oligohydramnios).
*   **Fetal Complications:** Malpresentations (e.g., breech, transverse lie).
*   **Prolonged Pregnancy:** Pregnancy extending 14 days beyond the expected date of delivery (EDD).

#### **3. Bad Obstetric History (BOH)**
*   History of previous caesarean section or instrumental delivery (forceps/vacuum extractor).
*   Previous stillbirth, intrauterine death (IUD), or recent neonatal death.
*   History of manual removal of the placenta in previous pregnancies (especially during 3 or more previous births).
*   Three or more spontaneous consecutive abortions/miscarriages. 

#### **4. Associated Medical Conditions**
*   **Anaemia:** Especially when haemoglobin levels are severely reduced (Hb 50% or less).
*   **Systemic Diseases:** Cardiovascular/heart disease, kidney disease, diabetes, tuberculosis, liver disease, asthma, epilepsy, and infectious diseases like HIV, RTI, or STIs. 
*   **Treatment for infertility** prior to the current conception.

---

### **Mnemonic to Remember "At-Risk" Mothers**
Here is a funny and easy mnemonic: **"PAPA HAS MET Twins"**

*   **P** - **P**rolonged pregnancy (> 14 days after EDD)
*   **A** - **A**naemia (Severe)
*   **P** - **P**re-eclampsia / Eclampsia
*   **A** - **A**ntepartum Haemorrhage
*   **H** - **H**istory of previous Caesarean, instrumental delivery, or manual placenta removal
*   **A** - **A**ge limits (Elderly primi > 30 yrs or < 16 yrs)
*   **S** - **S**hort stature (< 140 cm)
*   **M** - **M**alpresentations (Breech, Transverse) / **M**edical systemic diseases (TB, Heart disease, Diabetes)
*   **E** - **E**lderly grandmultipara (> 5 previous births)
*   **T** - **T**hree or more spontaneous abortions / **T**reatment for infertility
*   **Twins** - Twins / Multiple pregnancy & Hydramnios

---

### **Categorization for Referral and Management**
Pregnant women are triaged into risk categories to determine the appropriate level of intervention and referral:

| **Category** | **Action Required** | **Specific Risk Factors Involved** |
| :--- | :--- | :--- |
| **Category 1** | *Referral to Health Center Doctor* | Previous convulsions (outside pregnancy), excessive hunger/thirst/urination, pain during urination, active TB, chronic productive cough, severe anaemia (Hb $\le$ 50%). |
| **Category 2** | *Referral to an Obstetrician* | Maternal age > 35, > 5 previous births, recent stillbirth/neonatal death, $\ge$ 2 miscarriages, previous baby > 4000g, past/current hypertension, current convulsions, malpresentations, twins, hydramnios. |
| **Category 3** | *Referral for Hospital Delivery* | Previous instrumental delivery, history of PPH in $\ge$ 3 births, history of manual placenta removal in $\ge$ 3 births, primipara height < 150 cm, primipara age < 16 years. |

---

### **Clinical Relevance: The "Risk Approach" in MCH**
<u>*The Risk Approach*</u> is a vital managerial tool for improving MCH care. It advocates for *"something for all, but more for those in need—in proportion to the need"*. Because scarce resources make it impossible for every pregnant woman in developing settings to be seen by a specialist obstetrician, identifying "at-risk" women early allows health workers to triage effectively. This approach drastically minimizes maternal and perinatal mortality by ensuring those facing life-threatening obstetric emergencies reach First Referral Units (FRUs) or tertiary care in time.

> [!warning] Diagram Alert
> A flowchart showing the screening pathway of a pregnant woman at a primary health center, branching into "Normal Pregnancy" receiving routine ANC, and "High-Risk Pregnancy" showing criteria-based referral steps to Medical Officers, Obstetricians, or Tertiary Hospitals for institutional delivery.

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
