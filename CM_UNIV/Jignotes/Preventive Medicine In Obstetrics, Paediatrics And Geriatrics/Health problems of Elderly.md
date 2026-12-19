---
status: pending
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 313
---

# Health Problems of the Elderly

The health problems in the geriatric population are broadly classified into five main domains based on their etiology and manifestations. Ageing involves continuous involution and atrophy, and biological age often differs from chronological age. 

> [!warning] Diagram Alert
> Flowchart depicting the multifactorial classification of health problems in the elderly including Ageing, Pathological, Psychological, Nutritional, and Social domains

### Mnemonic to Remember the Broad Categories
**"<u>P</u>**lease **<u>P</u>**rotect **<u>P</u>**oor **<u>S</u>**enior **<u>N</u>**itizens**"**
*   **P**hysiological (Ageing Process)
*   **P**athological (Long-Term Illness)
*   **P**sychological
*   **S**ocial
*   **N**utritional

---

### 1. Problems Due to the Ageing Process (Senescence)
Senescence denotes the deterioration in vitality and biological efficiency that accompanies ageing. These physiological decrements include:
*   **Special Senses:** Senile cataract, glaucoma, nerve deafness, and overall failure of special senses.
*   **Musculoskeletal:** Osteoporosis affecting mobility, leading to bony changes and extreme fragility.
*   **Respiratory:** Emphysema and diminished breathing capacity.
*   **Neurological:** Sluggishness of reflexes, slowness of movements, and unsteadiness of gait.

---

### 2. Problems Associated with Long-Term (Chronic) Illness
The elderly are particularly susceptible to chronic morbidities.

**Mnemonic for Chronic Illnesses:** ***"CRAMPED"***

| System / Category | Description of the Health Problem |
| :--- | :--- |
| **C**ardiovascular | Degenerative diseases of the heart and blood vessels are the major cause of death (e.g., atherosclerosis, hypertension, ischemic heart disease). |
| **R**espiratory | Chronic illnesses such as chronic bronchitis, asthma, and emphysema are of major importance in upper decades of life. |
| **A**ccidents | High susceptibility to falls leading to fracture neck of femur due to decalcification of bones; accidents are more common at home. |
| **M**usculoskeletal | Articular and non-articular disorders like osteoarthritis, rheumatoid arthritis, gout, fibrositis, myositis, and spondylitis. |
| **P**rostate & Genitourinary | Enlargement of the prostate, dysuria, nocturia, and frequent urgency of micturition. |
| **E**ndocrine (Diabetes) | Diabetes is a leading cause of morbidity as the population ages; about 75% of diabetics are over 50 years of age. |
| **D**iseases (Malignancies) | The incidence of cancer rises rapidly after age 40; for example, prostate cancer is highly common after age 65. |

---

### 3. Psychological Problems
Mental changes are an inevitable accompaniment of old age, often exacerbated by isolation and cerebral atrophy.
*   **Mental Changes:** Impaired memory, senile dementia, rigidity of outlook, and a strong dislike for change.
*   **Emotional Disorders:** Arise mostly from social maladjustment or failure to adapt to ageing; features include bitterness, inner withdrawal, severe depression, weariness of life, and suicidal tendencies.
*   **Sexual Adjustment Issues:** Diminution of sexual activity in men and post-menopausal changes in women can lead to irritability, jealousy, and despondency.

---

### 4. Nutritional Problems
Poor nutritional status is highly prevalent in the elderly and is heavily correlated with decreased functionality and increased mortality.
*   **Deficiencies:** Iron deficiency anemia, protein-energy malnutrition (PEM), and essential vitamin deficiencies.
*   **Metabolic Issues:** Obesity is a significant risk factor predisposing the elderly to osteoarthritis (especially of the knees), diabetes, and cardiovascular diseases.
*   **Gastrointestinal:** Constipation, early satiation, and restricted diet due to age-related physiological changes (curbed appetite, loss of teeth, diminished taste/smell).

---

### 5. Social Problems
Social issues directly impact the mental and physical well-being of the geriatric population.
*   **Financial & Status Loss:** Retirement brings reduced income, poverty, loss of status, and high expenditure on health.
*   **Isolation:** The breakdown of the traditional joint family system leaves many elderly completely neglected, dealing with intense loneliness and a painful feeling of futility.
*   **Maladjustment:** Generation gaps lead to maladjustment with children and younger generations.
*   **Addictions:** Heightened vulnerability to smoking and alcoholism as coping mechanisms for isolation, which further worsens chronic illnesses like hypertension and osteoporosis.

---

### *Clinical Relevance*
In the clinical setting, geriatric care must focus not just on curing the disease but on **disability limitation and maintaining functional independence**. *Polypharmacy* is a major risk, as multiple chronic pathologies routinely coexist. Regular nutritional screening using the **Mini Nutritional Assessment (MNA)** tool is essential, because early detection of weight loss and frailty correlates directly with improved survival. Furthermore, a simple *home assessment and environmental modification* (e.g., anti-slip mats, adequate lighting) can drastically reduce the incidence of accidental falls, which are a leading cause of prolonged hospitalization and mortality (fracture neck of femur) in this age group.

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
