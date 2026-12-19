---
status: pending
tags: []
subject: Community medicine
topic: Nutrition And Health
up: 393
---

# Iodine Deficiency Disorders with reference to pregnancy and

### **Iodine Deficiency Disorders (IDD) in Pregnancy and Infancy**

**Agent and Etiological Factors**
*   **Nutritional Agent:** Iodine is a highly volatile trace element essential for the synthesis of thyroid hormones (T3 and T4).
*   **Environmental Factors:** Iodine deficiency in the soil (washed away by rains, glaciers, and floods) leads to low iodine content in drinking water and locally grown foods. 
*   **Goitrogens:** Dietary substances like cyanoglycosides, thiocyanates, cabbage, cauliflower, and sweet potatoes interfere with the uptake and utilization of iodine by the thyroid gland. 

**Daily Requirements (RDA)**
Adequate iodine intake is profoundly critical during the gestational and infant stages to avoid permanent developmental delays.

| Age Group / Physiological State | Recommended Daily Intake |
| :--- | :--- |
| **Infants (0 – 59 months)** | 90 mcg |
| **School children (6 – 12 years)** | 120 mcg |
| **Adults (> 12 years)** | 150 mcg |
| **Pregnancy** | 250 mcg |
| **Lactation** | 250 – 280 mcg |

---

### **Clinical Relevance & Pathophysiology**
*   **The Crucial Window:** Thyroid hormones are vital for the growth and development of the brain and central nervous system from the **15th week of gestation up to 3 years of age**.
*   **Placental Transfer:** A pregnant mother transfers minimal thyroid hormones to the fetus. Instead, inorganic iodine from the maternal diet crosses the placenta, allowing the fetus to synthesize its own thyroid hormones starting from the first trimester.
*   **Irreversible Damage:** Insufficient maternal iodine supply during this critical window leads to permanent psychomotor deficits and an average intelligence quotient (IQ) drop of **13.5 points**. 

---

### **Clinical Picture: Spectrum of IDD**
Iodine deficiency is no longer equated simply with goiter. It manifests as a wide spectrum of disorders, predominantly affecting the developing fetus and the neonate. 

> [!warning] Diagram Alert
> Flowchart demonstrating the Spectrum of Iodine Deficiency Disorders across different life stages (Fetus, Neonate, Child, Adult)

**1. In the Fetus (Pregnancy Complications)**
*   Spontaneous abortions and miscarriages.
*   Stillbirths.
*   Congenital anomalies.
*   Increased perinatal and infant mortality.

**2. In the Neonate and Infant**
*   Neonatal goiter.
*   Neonatal hypothyroidism.
*   **Endemic Cretinism:** Usually observed when severe iodine deficiency is present. It occurs in two classic polar forms:
    *   <u>*Neurological Cretinism:*</u> Characterized by mental retardation, deaf-mutism, squint, and spastic diplegia (proximal spasticity mostly in lower limbs).
    *   <u>*Myxedematous Cretinism:*</u> Characterized by dwarfism, severe mental deficiency, coarse facial features, and myxedema without deaf-mutism.

> **Mnemonic Alert!** 💡
> To remember the severe effects of IDD during pregnancy and infancy, just remember that a lack of iodine makes fetal development **CRASH**:
> **C** - **C**retinism (Neurological and Myxedematous)
> **R** - **R**etarded IQ (loss of ~13.5 points)
> **A** - **A**bortions
> **S** - **S**tillbirths & Squint
> **H** - **H**ypothyroidism (Neonatal)

---

### **Diagnosis and Screening**
**1. Neonatal Screening**
*   **Most sensitive indicator** of environmental iodine deficiency is **Neonatal Hypothyroidism**.
*   *Method:* Heel-prick blood sample or umbilical cord blood collected to measure **TSH and T4 levels**. Elevated TSH or diminished T4 confirms congenital hypothyroidism requiring immediate intervention.

**2. Community Epidemiological Assessment**
*   **Urinary Iodine Excretion (UIE):** The *principal impact indicator* for assessing the recent iodine status of a population. UIE below 50 mcg/L in more than 20% of the population indicates severe deficiency.
*   **Goiter Prevalence:** Done via palpation or ultrasound in school-age children (6-12 years).

---

### **Prevention and Control (NIDDCP)**
The *National Iodine Deficiency Disorders Control Programme (NIDDCP)* encompasses salt iodization, surveillance, manpower training, and mass communication.

**1. Iodized Salt (Universal Salt Iodization)**
*   The most economical, convenient, and effective method of mass prophylaxis.
*   Under the Prevention of Food Adulteration (PFA) Act, the strict standards for salt iodization are:
    *   **Production Level:** Not less than **30 ppm** (parts per million).
    *   **Consumer Level:** Not less than **15 ppm** (to account for transit/storage losses).
*   *Double Fortified Salt (DFS):* Developed by the National Institute of Nutrition (NIN), it contains both **Iodine (40 mcg/g) and Iron (1 mg/g)** to simultaneously tackle IDD and anemia.

**2. Iodized Oil**
*   Used in highly endemic areas where iodized salt distribution is logistically difficult.
*   **Intramuscular Injection:** A 1 ml dose of poppy-seed oil provides protection for **4 years**.
*   **Oral Administration:** A 2 ml dose provides protection for **2 years**. 

**3. Health Education & Communication**
*   Creating public awareness about the necessity of consuming iodized salt regularly, especially highlighting the critical needs of pregnant and lactating mothers.
*   **Global IDD Prevention Day** is observed on **21st October** every year to emphasize daily consumption of iodized salt.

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
