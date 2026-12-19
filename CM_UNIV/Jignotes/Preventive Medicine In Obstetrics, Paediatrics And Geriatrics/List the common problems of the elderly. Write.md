---
status: pending
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 302
---

# List the common problems of the elderly. Write

### **Common Problems of the Elderly**

The health and well-being of the elderly are influenced by a complex interplay of physical, psychological, social, and economic factors. The problems faced by the geriatric population can be broadly classified into four major categories.

> [!warning] Diagram Alert
> Flowchart classifying the problems of the elderly into four branches: Physical/Ageing Process, Chronic Illnesses, Psychological/Mental, and Socio-Economic Problems

#### **1. Problems Due to the Ageing Process (Senescence)**
Biological ageing brings about a progressive decline in organ function and vitality.
*   **Special Senses:** Senile cataract, glaucoma, nerve deafness, and general failure of special senses.
*   **Musculoskeletal:** Osteoporosis leading to brittle bones, decreased mobility, and muscle weakness.
*   **Respiratory:** Emphysema and reduced breathing capacity.
*   **Nervous System:** Slowness of movements, unsteadiness of gait, sluggish reflexes, and changes in mental outlook.

#### **2. Problems Associated with Long-Term (Chronic) Illnesses**
Chronic diseases are significantly more prevalent in the elderly due to prolonged exposure to risk factors and physiological decline.
*   **Cardiovascular Diseases:** Atherosclerosis, hypertension, coronary heart disease, and stroke are major causes of mortality.
*   **Cancer:** Risk increases rapidly past middle life (e.g., prostate cancer in men over 65).
*   **Accidents and Injuries:** High susceptibility to falls at home, commonly leading to fracture of the neck of the femur due to decalcification.
*   **Locomotor Disorders:** Osteoarthritis, rheumatoid arthritis, gout, spondylitis, fibrositis, and myositis cause severe discomfort and disability.
*   **Metabolic:** Diabetes mellitus (majority of type-II diabetics are over 50) and obesity.
*   **Genitourinary:** Prostate enlargement, dysuria, nocturia, and urgency of micturition.

#### **3. Psychological and Mental Problems**
*   **Cognitive Decline:** Impaired memory, senile dementia (including Alzheimer's), and rigidity of outlook.
*   **Depression:** Triggered by retirement, economic deprivation, social isolation, bereavement, or adverse drug reactions (e.g., antihypertensives). 
*   **Emotional Disorders:** Feelings of uselessness, bitterness, inner withdrawal, and in extreme cases, suicide.
*   **Sexual Adjustment:** Diminished sexual activity or cessation of reproduction leading to irritability, jealousy, and despondency.

#### **4. Socio-Economic Problems**
*   **Social:** Loss of status post-retirement, extreme loneliness due to the breakdown of the traditional joint family system, and neglect by children.
*   **Economic:** Sudden reduction in income, exhaustion of savings on housing or children's marriages, and heavy expenditure on medical care.

---

**Mnemonic to remember Elderly Problems: *FRAGILE***
*   **F**alls and Fractures (Accidents/Osteoporosis)
*   **R**espiratory and Rheumatological (Emphysema, Osteoarthritis)
*   **A**therosclerosis (Cardiovascular/Stroke)
*   **G**enitourinary & Glaucoma (Prostate issues, Cataract)
*   **I**solation and Income loss (Social/Economic)
*   **L**oss of memory (Dementia/Depression)
*   **E**ndocrine (Diabetes mellitus)

---

### **Summary of Geriatric Morbidities**

| **Category** | **Common Manifestations** |
| :--- | :--- |
| **Sensory** | Senile cataract, Glaucoma, Nerve deafness, Diminished taste/smell |
| **Locomotor** | Osteoarthritis, Osteoporosis, Rheumatoid arthritis, Fractures (femur neck) |
| **Cardio-Metabolic** | Hypertension, Coronary heart disease, Diabetes mellitus, Obesity |
| **Psychiatric** | Senile dementia, Depression, Isolation-induced anxiety, Suicide |
| **Genitourinary** | Prostatic hypertrophy, Nocturia, Urinary incontinence |

---

### **Social Security Measures for the Elderly in India**

The Indian government and various non-governmental organizations have implemented multiple welfare and legislative measures to ensure healthy, dignified, and secure ageing.

#### **1. National Policies and Healthcare Programmes**
*   **National Policy on Older Persons (1999):** Provides a comprehensive framework for state intervention in financial security, healthcare, nutrition, shelter, and protection of life and property. It established the *National Council for Older Persons (NCOP)*.
*   **National Programme for Health Care of the Elderly (NPHCE):** Launched to provide dedicated, specialized, and comprehensive healthcare.
    *   *Sub-centre:* Domiciliary visits by ANMs, provision of walking callipers/supportive devices.
    *   *PHC:* Weekly geriatric clinics.
    *   *CHC:* Dedicated health clinics twice a week and rehabilitation/physiotherapy units.
    *   *District Hospital:* 10-bedded dedicated geriatric wards.
    *   *Regional/Tertiary:* Regional Geriatric Centres with 30-bedded facilities and research wings.

#### **2. Financial Security and Pension Schemes**
*   **Indira Gandhi National Old Age Pension Scheme (IGNOAPS):** Launched in 2007, it provides a monthly pension (e.g., Rs. 200 from the center, matched by states) to destitute elderly over 65 years living below the poverty line (BPL).
*   **OASIS Project:** The *Old Age Social and Income Security* project examines policy frameworks to guarantee income security for the elderly.
*   **Annapurna Scheme:** Provides 10 kg of free food grains per month to eligible, destitute senior citizens.

#### **3. Legal Protection**
*   **Maintenance and Welfare of Parents and Senior Citizens Act (2007):** A landmark legislation that makes it legally imperative and binding for adult children or heirs to provide maintenance and look after their elderly parents, ensuring they lead a dignified life.

#### **4. Concessions and Insurance**
*   **Travel and Tax Concessions:** Substantial travel concessions provided by Indian Railways, Airlines, and State Transport Corporations. Income tax rebates are also exclusively tailored for senior citizens.
*   **Health Insurance:** Schemes like *Bhavishya Arogya Mediclaim* and *Rural Group Life Insurance* offer financial protection against catastrophic health expenditures.

#### **5. Role of Non-Governmental Organizations (NGOs)**
*   **HelpAge India:** The largest voluntary organization in India working for the elderly. It supports initiatives like free cataract surgeries, mobile medicare units, income generation (micro-credit), old-age homes, and the *"Adopt-a-Gran"* program.
*   **Age Care India:** Focuses on establishing and managing old-age homes in urban centers.

---

**Clinical Relevance:** 
*Elderly patients frequently suffer from "Polypharmacy" (taking multiple medications simultaneously) due to overlapping morbidities. This exponentially increases the risk of adverse drug reactions, particularly drug-induced depression from antihypertensives or steroids. A **Comprehensive Geriatric Assessment (CGA)** focusing on the *Activities of Daily Living (ADL)* index—such as dressing, bathing, continence, and feeding—must be routinely performed to assess functional independence rather than just pathological extent.*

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
