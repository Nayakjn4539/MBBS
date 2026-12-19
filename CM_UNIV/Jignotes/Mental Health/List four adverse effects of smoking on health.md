---
status: pending
tags: []
subject: Community medicine
topic: Mental Health
up: 552
---

# List four adverse effects of smoking on health

### Adverse Effects of Smoking on Health

**1. Cardiovascular Diseases (CVD)**
*   **Coronary Heart Disease (CHD):** Smoking is a major, modifiable risk factor for CHD and is responsible for a massive proportion of premature deaths. It raises myocardial oxygen demand and induces atherogenesis via carbon monoxide. 
*   **Synergistic Action:** It acts synergistically with other risk factors like hypertension and elevated serum cholesterol, exponentially increasing the risk of myocardial infarction (MI).
*   **Other Vascular Issues:** It leads to stroke, aortic aneurysm, arrhythmias, and peripheral vascular diseases like *Thromboangiitis obliterans* (Buerger's disease). 

**2. Respiratory System Disorders**
*   **Chronic Obstructive Pulmonary Disease (COPD):** Smoking is a primary trigger for chronic bronchitis and emphysema. 
*   **Airway Damage:** It impairs lung defenses, increases the severity of asthma, and significantly raises the risk of acquiring various acute respiratory infections. 
*   **Passive Smoking Impact:** Second-hand smoke exposure heavily predisposes children to colds, bronchitis, pneumonia, and impaired lung function.

**3. Malignancies (Cancers)**
*   **Lung Cancer:** Cigarette smoking is the most dominant cause of lung cancer, responsible for 80–90% of all cases in developed nations.
*   **Other Sites:** Tobacco smoke contains potent carcinogens (like benzpyrene and tar) that also cause cancers of the _oral cavity, larynx, esophagus, pancreas, urinary bladder, kidney, and cervix_.

**4. Adverse Obstetric and Reproductive Outcomes**
*   **Maternal & Fetal Risks:** In pregnant women, smoking induces placental insufficiency, leading to intrauterine growth retardation (IUGR) and low birth weight (infants weigh an average of 170g less than those of non-smokers). 
*   **Complications:** It escalates the risk of spontaneous miscarriage, prematurity, stillbirths, and Sudden Infant Death Syndrome (SIDS).
*   **Fertility:** Smoking decreases sperm motility and density in males, causes impotence, and leads to earlier menopause and infertility in females.

---

### Mnemonic to Remember the Adverse Effects
To easily recall the multisystem destruction caused by tobacco, remember the word **<u>S-M-O-K-E</u>**:

*   **S** – **S**trokes & **S**udden heart attacks (Cardiovascular)
*   **M** – **M**alignancies (Lung, Oral, Bladder, Cervix)
*   **O** – **O**bstetric complications (Low birth weight, Miscarriage, SIDS)
*   **K** – **K**ills the Lungs (COPD, Asthma exacerbation, Bronchitis)
*   **E** – **E**arly wrinkling & **E**rectile dysfunction (Skin and Reproductive effects)

---

### Summary of Target Organs & Pathologies

| **Body System** | **Specific Adverse Effects** |
| :--- | :--- |
| **Lungs** | Lung cancer, COPD, Asthma severity, Bronchitis |
| **Heart & Vessels** | CHD, Stroke, Aortic aneurysm, Buerger's disease |
| **Reproductive** | Miscarriage, Low birth weight, Decreased sperm motility |
| **Gastrointestinal** | Peptic ulcers, Esophageal/Pancreatic cancer |
| **Bones & Skin** | Osteoarthritis, Delayed fracture healing, Early wrinkling |

---

### 🩺 Clinical Relevance
*   **Reversibility of Risk:** The risk of death from coronary heart disease declines substantially within **1 year** of smoking cessation. After 10–20 years of quitting, the risk drops to that of a lifelong non-smoker. 
*   **Post-MI Management:** For patients who have already suffered a myocardial infarction, giving up smoking is the single most effective intervention, reducing the risk of a fatal recurrence by **50%**. 
*   **Drug Interactions:** Women over the age of 35 who smoke and use oral contraceptive pills (OCPs) face a dramatically multiplied risk of fatal heart attacks and thromboembolism. 

> [!warning] Diagram Alert
> Flowchart illustrating the systemic adverse effects of smoking from head to toe, highlighting the cardiovascular, respiratory, reproductive, and oncological impacts of tobacco toxins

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
