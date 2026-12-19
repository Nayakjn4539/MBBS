---
status: pending
tags: []
subject: Obstetrics
topic: Abnormalities Of The Puerperium
up: 211
---

# Subinvolution

### Subinvolution of the Uterus

**Definition**
Subinvolution is the impaired, delayed, or complete failure of the [[uterus]] to return to its normal non-pregnant size, tone, and anatomical state during the puerperium. Normal uterine involution involves a gradual reduction in uterine size following childbirth; when this physiological process is arrested, the uterus remains abnormally large and soft. 

> [!warning] Diagram Alert
> flowchart showing the normal timeline of uterine involution versus the arrested timeline in subinvolution leading to clinical symptoms

---

### Etiology and Risk Factors

The causes of subinvolution generally revolve around factors that prevent effective myometrial contraction or cause ongoing inflammation within the endometrial cavity. 

**Mnemonic to remember the causes: P-R-O-L-O-M-G**
*   **P** - **P**roducts of conception retained (e.g., placental fragments, fetal membranes)
*   **R** - **R**etroversion or [[uterine prolapse]]
*   **O** - **O**verdistension of the uterus (e.g., [[polyhydramnios]], multifetal gestation, fetal macrosomia)
*   **L** - **L**eiomyomas (uterine fibroids)
*   **O** - **O**bstetric infections ([[puerperal sepsis]], endometritis)
*   **M** - **M**ultiparity (grand multiparity) or severe maternal [[Definition and Classification of Anemia|anemia]]
*   **G** - **G**estational trophoblastic disease (e.g., [[hydatidiform mole]], [[invasive mole]], or [[choriocarcinoma]])

#### Detailed Breakdown of Causes
*   **Incomplete Emptying:** The most common local cause is the retention of retained products of conception. A placenta succenturiata (an accessory placental lobe) might be left behind, directly leading to both [[postpartum hemorrhage]] and subinvolution.
*   **Infections:** Puerperal sepsis interferes with normal tissue ischemia and sloughing, halting the reduction of the myometrium. 
*   **Uterine Overstretching:** Any condition that excessively stretches the uterine musculature before birth makes the muscle fibers prone to fatigue and diminished retractile capacity post-delivery.
*   **Anatomic/Structural Abnormalities:** Presence of uterine fibroids physically impedes uniform uterine contraction. Additionally, structural displacements such as a severely [[retroverted gravid uterus]] or uterine prolapse hinder venous drainage, leading to pelvic congestion and poor involution.
*   **Maternal Debility:** Conditions like severe anemia weaken maternal tissue recovery and muscle tone.
*   **Malignancy:** Abnormal trophoblastic proliferation, specifically [[gestational trophoblastic neoplasia]] or an invasive mole, prevents normal healing and can cause aggressive subinvolution and myometrium perforation.

---

### Clinical Features

The clinical presentation usually surfaces a few days to weeks after delivery.

*   **Abnormal Lochia:** The most prominent feature. The patient presents with persistent, heavy, or prolonged lochia rubra (fresh red bleeding) beyond the normal timeframe. If associated with endometritis, the [[lochia]] will be purulent and highly malodorous.
*   **Uterine Palpation:** On abdominal or bimanual examination, the fundal height is significantly higher than expected for the specific postpartum day. The uterus feels soft, heavy, and enlarged (a boggy uterus).
*   **Pelvic Symptoms:** The patient frequently complains of a bearing-down sensation, pelvic heaviness, or chronic backache.
*   **Systemic Signs:** If sepsis is the underlying cause, the patient may exhibit fever, tachycardia, chills, and lower abdominal tenderness. If anemia is a factor or consequence, pallor and fatigue will be apparent.

---

### Diagnosis and Investigations

A comprehensive clinical assessment is crucial to narrow down the exact underlying cause of the condition.

| Investigation | Rationale and Expected Findings |
| :--- | :--- |
| **Pelvic Ultrasonography** | The gold standard to evaluate the uterine cavity. It reliably identifies retained placental tissue, blood clots, uterine fibroids, or signs of [[gestational trophoblastic disease]]. |
| **Complete Blood Count** | Assesses the degree of blood loss ([[hemoglobin]] and hematocrit for anemia) and checks for systemic infection (elevated leukocyte count). |
| **High Vaginal Swab / Endocervical Swab** | Performed for culture and sensitivity to identify the causative organism if puerperal sepsis is suspected. |
| **Serum beta-hCG** | Recommended if gestational trophoblastic disease (like an invasive mole) is suspected due to persistent bleeding and abnormal sonographic appearance. |

---

### Management Strategy

Treatment directly targets the identified underlying etiology. General supportive care, infection control, and mechanical/surgical interventions are employed as necessary.

#### 1. Medical Management
*   **Uterotonics:** Drugs that promote uterine contraction are administered to facilitate involution and control bleeding. Methylergometrine or other [[ergot alkaloids]] (if not contraindicated by hypertension) and [[oxytocin]] are standard therapies. 
*   **Antibiotic Therapy:** If endometritis or puerperal sepsis is present, broad-spectrum intravenous antibiotics must be initiated promptly, tailored later by culture results.
*   **Hematinics:** Since anemia is both a cause and a consequence, oral or parenteral iron supplementation (or [[Cross Matching and Principles of Blood Transfusion|blood transfusion]] in severe cases) is mandatory to restore normal homeostatic and cellular metabolism.

#### 2. Surgical Management
*   **Suction and Evacuation (D&E):** If [[ultrasonography]] confirms retained products of conception, surgical evacuation of the uterus is required. This is usually done gently with a blunt uterine curette or suction to avoid [[uterine perforation]], which is highly soft and vascular during the puerperium.

#### 3. Mechanical Support
*   **Ring Pessary:** In specific cases where subinvolution is driven by pronounced uterine prolapse or severe retroversion (where the mass remains displaced downward), a ring pessary may be inserted. It provides mechanical support and relieves venous congestion, being kept in place until uterine involution is successfully completed. Prophylactic antibiotics are often co-administered.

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
