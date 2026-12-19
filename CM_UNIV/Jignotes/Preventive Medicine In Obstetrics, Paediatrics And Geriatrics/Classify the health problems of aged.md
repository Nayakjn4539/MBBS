---
status: pending
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 314
---

# Classify the health problems of aged

### **Classification of Health Problems of the Aged**

The health problems in the geriatric population can be broadly classified into three main categories based on their etiology and manifestations.

> [!warning] Diagram Alert
> Flowchart illustrating the three main categories of geriatric health problems: 1. Problems due to the Ageing Process, 2. Problems associated with Long-Term Illness, and 3. Psychological Problems

#### **Mnemonic to Remember the Broad Categories**
Think of old people trekking up the **ALP**s!
*   **<u>A</u>**geing process
*   **<u>L</u>**ong-term illness (Chronic diseases)
*   **<u>P</u>**sychological problems

---

### **1. Problems Due to the Ageing Process (Senescence)**
These are structural and functional deteriorations that occur naturally and inevitably with advancing age. They are often degenerative and progressive.
*   **Visual impairments:** Senile cataract and Glaucoma.
*   **Auditory impairments:** Nerve deafness.
*   **Musculoskeletal changes:** Osteoporosis and bony changes severely affecting mobility.
*   **Respiratory decline:** Emphysema.
*   **Sensory and Cognitive decline:** Failure of special senses and generalized changes in mental outlook.

### **2. Problems Associated with Long-Term Illness (Chronic Diseases)**
The elderly are highly susceptible to chronic diseases, which are the leading causes of mortality and morbidity in this age group.

**Mnemonic for Long-Term Illnesses:**
_**C**razy **C**ats **A**lways **D**emand **L**arge **R**oasted **G**erboas_
*   **<u>C</u>**ardiovascular diseases: Degenerative diseases of the heart and blood vessels, including atherosclerosis, hypertension, and coronary heart disease.
*   **<u>C</u>**ancer: Incidence rises rapidly after middle age; prostate cancer is particularly common in males after the age of 65.
*   **<u>A</u>**ccidents: Due to fragile, decalcified bones (osteoporosis), poor vision, and unsteady gait. *Fracture neck of femur* is an extremely common geriatric problem, with accidents happening more often at home than outside.
*   **<u>D</u>**iabetes: Faulty carbohydrate metabolism is highly prevalent, with about 75% of all diabetics being over 50 years of age.
*   **<u>L</u>**ocomotor system diseases: A wide range of articular and non-articular disorders such as osteoarthritis, rheumatoid arthritis, gout, fibrositis, myositis, neuritis, and spondylitis of the spine. These cause the maximum discomfort and disability.
*   **<u>R</u>**espiratory illnesses: Chronic bronchitis, asthma, and emphysema.
*   **<u>G</u>**enitourinary system problems: Enlargement of the prostate (BPH), dysuria, nocturia, and frequency/urgency of micturition.

### **3. Psychological Problems**
Mental health is heavily compromised due to social isolation, retirement, financial dependency, and the loss of loved ones.
*   **Mental changes:** Characterized by impaired memory, rigidity of outlook, and a strong dislike for change.
*   **Sexual adjustment:** Cessation of reproduction (menopause) and diminished sexual activity can lead to severe irritability, jealousy, and despondency.
*   **Emotional disorders:** Social maladjustment and failure to adapt to the reality of ageing can result in bitterness, inner withdrawal, severe depression, weariness of life, and even suicide.

---

### **Summary Table of Geriatric Health Problems**

| **Broad Category** | **Specific Health Conditions** |
| :--- | :--- |
| **Problems of Ageing** | Senile cataract, glaucoma, nerve deafness, emphysema, osteoporosis |
| **Long-term Illnesses** | Atherosclerosis, prostate cancer, diabetes, osteoarthritis, chronic bronchitis, benign prostatic hyperplasia |
| **Psychological Problems** | Impaired memory, depression, social withdrawal, emotional instability, sexual maladjustment |

---

### **Clinical Relevance in Community Medicine**
*   **Atypical Presentation:** The elderly frequently present with atypical symptoms for common diseases (e.g., myocardial infarction without chest pain, or severe infections without fever or elevated leukocyte counts), which often delays accurate diagnosis.
*   **Multiple Pathology (Co-morbidity):** It is extremely rare to find an elderly patient presenting with a single isolated pathology. They usually suffer from multiple, compounding chronic conditions simultaneously.
*   **Polypharmacy:** Because of multiple morbidities, the elderly are often prescribed numerous drugs, which significantly increases the risk of adverse drug reactions, drug-drug interactions, and medication non-compliance. 
*   **Functional Assessment over Pathology:** In geriatrics, health is best measured in terms of *function* rather than just the extent of pathology. Comprehensive Geriatric Assessment (CGA) focuses on the Activities of Daily Living (ADL) to maintain independence and prevent the transition from mere impairment to a full handicap.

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
