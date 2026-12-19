---
status: pending
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 316
---

# Discuss the health problems of Geriatric patients

### **Health Problems of Geriatric Patients**

The health issues affecting the geriatric population (aged 60 years and above) can be broadly classified into three major categories: problems due to the normal physiological ageing process, problems associated with long-term chronic illnesses, and psychological or emotional problems. 

> [!warning] Diagram Alert
> Flowchart categorizing the triad of Geriatric Health Problems: 1. Senescence (Ageing Process) -> 2. Chronic Diseases -> 3. Psychological & Social Problems

#### **1. Problems Due to the Ageing Process (Senescence)**
Biological age is often not identical to chronological age. Senescence is the deterioration in vitality or the lowering of biological efficiency that accompanies ageing. Common age-related physiological problems include:
*   **Sensory Impairment:** _Failure of special senses_ is extremely common, notably **senile cataract**, **glaucoma**, and **nerve deafness**. Vision fades as the pupil shrinks and the lens becomes hard and clouded.
*   **Musculoskeletal Changes:** Bones become dangerously thin and fragile (osteoporosis), muscles shrink leading to weakness, and there are bony changes affecting mobility.
*   **Respiratory Changes:** Loss of lung elasticity leads to age-related emphysema, with a 30 to 50 percent reduction in maximum breathing capacity between ages 30 and 80.
*   **Neurological and Reflex Changes:** Slowness of movements, unsteadiness of gait, and sluggishness of reflexes.
*   **Thermoregulatory Decline:** The heat-regulating mechanism deteriorates, severely adding to the risk of both hypothermia and hyperthermia (heatstroke).

#### **2. Problems Associated with Long-Term Illness**
The elderly are highly susceptible to chronic, degenerative diseases, which cause substantial morbidity and mortality. 
*   **Cardiovascular Diseases (CVD):** Degenerative diseases of the heart and blood vessels are the major cause of death. Atherosclerosis, hypertension, and coronary heart disease are highly prevalent.
*   **Cancers:** The danger of malignancy looms past middle life. The incidence rises rapidly after the age of 40, with **prostate cancer** becoming very common in men over the age of 65.
*   **Diabetes Mellitus:** A chronic metabolic illness where approximately 75% of diabetics are over 50 years of age.
*   **Accidents & Injuries:** Accidents are a major health problem in the elderly. Due to decalcification and fragile bones, a relatively minor fall at home can lead to severe consequences, with **fracture neck of femur** being a hallmark geriatric emergency.
*   **Diseases of the Locomotor System:** Conditions such as osteoarthritis, rheumatoid arthritis, gout, fibrositis, myositis, and spondylitis of the spine cause more discomfort and disability than any other chronic disease in the elderly.
*   **Respiratory Illnesses:** Chronic bronchitis, asthma, and emphysema are of major importance in the upper decades of life.
*   **Genitourinary System:** Enlargement of the prostate (BPH), dysuria, nocturia, and frequent urgency of micturition are prominent complaints.

#### **3. Psychological and Mental Problems**
Mental health issues are heavily precipitated by social isolation, loss of income, bereavement, and biological brain changes.
*   **Mental Changes:** Characterized by impaired memory, senile dementia, rigidity of outlook, and a strong dislike of change.
*   **Emotional Disorders:** Social maladjustment, retirement, and a feeling of futility lead to emotional instability. Failure to adapt can result in bitterness, inner withdrawal, **severe depression**, weariness of life, and even suicide.
*   **Sexual Adjustment:** Diminution of sexual activity in men and post-menopausal changes in women can cause severe physical and emotional disturbances, leading to irritability, jealousy, and despondency.

#### **4. Nutritional Problems**
Malnutrition is highly prevalent due to reduced food intake caused by a combination of age-related physiological changes. This includes a curbed appetite, early satiation, constipation, constricted senses (vision, smell, and taste), dental/mastication issues, and dementia. 

---

### **Summary Table: Geriatric Health Problems**

| **System/Category** | **Common Health Problems** |
| :--- | :--- |
| **Special Senses** | Senile cataract, Glaucoma, Presbycusis (Nerve deafness) |
| **Cardiovascular** | Atherosclerosis, Hypertension, Coronary Heart Disease |
| **Musculoskeletal** | Osteoporosis, Osteoarthritis, Rheumatoid arthritis, Gout, Fractures (Neck of femur) |
| **Metabolic/Endocrine**| Diabetes Mellitus (type II), Obesity |
| **Respiratory** | Chronic bronchitis, Emphysema, Asthma |
| **Genitourinary** | Enlarged prostate, Dysuria, Nocturia, Incontinence |
| **Psychiatric/Mental** | Senile dementia, Depression, Suicidal tendencies, Memory loss, Rigidity of outlook |

---

### **Mnemonic to Remember Geriatric Problems**
Remember the funny and useful mnemonic **"OLD CRANKS"** to recall the multi-system issues in the elderly:
*   **O** - **O**steoporosis & **O**steoarthritis
*   **L** - **L**oss of special senses (Cataract, Deafness)
*   **D** - **D**iabetes mellitus & **D**epression
*   **C** - **C**ardiovascular diseases & **C**ancers
*   **R** - **R**espiratory illnesses (Emphysema, Bronchitis)
*   **A** - **A**ccidents (Fracture neck of femur)
*   **N** - **N**utritional malnutrition 
*   **K** - **K**idney & Genitourinary issues (Prostate enlargement, Nocturia)
*   **S** - **S**enescence & **S**exual adjustment problems 

---

### **Clinical Relevance in Public Health**
Geriatric patients rarely present with a single disease; **multiple pathologies** are the rule rather than the exception. Because organs lose up to 50% of their functional capacity and the immune system progressively declines, elderly patients often have _atypical disease presentations_. Furthermore, polypharmacy for their various ailments significantly increases the risk of drug-induced complications (e.g., drug-induced depression from antihypertensives or steroids). Health in the elderly is therefore best measured in terms of **function and Activities of Daily Living (ADL)** rather than just the extent of pathology. Primary and secondary preventive interventions (like regular moderate exercise, balanced diet, calcium/vitamin D supplementation, and screening) dramatically improve their life quality.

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
