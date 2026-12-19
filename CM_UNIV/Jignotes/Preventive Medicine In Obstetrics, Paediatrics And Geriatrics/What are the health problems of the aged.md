---
status: pending
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 343
---

# What are the health problems of the aged

### Health Problems of the Aged

The health problems of the elderly population are multifactorial and can be broadly classified into four major categories: physical problems due to the ageing process, long-term chronic illnesses, psychological issues, and socio-economic problems. 

> [!warning] Diagram Alert
> Flowchart illustrating the vicious cycle of ageing: connecting physical decline, chronic diseases, psychological isolation, and socio-economic deprivation.

#### 1. Problems Due to the Ageing Process (Senescence)
With advancing age, physiological involution and atrophy predominate, leading to a natural decline in biological efficiency. 
*   **Special Senses:** Senile cataract, glaucoma, and nerve deafness are extremely common. Vision fades as the lens becomes hard and clouded, and the pupil shrinks.
*   **Musculoskeletal Changes:** Brittleness of bones (osteoporosis) affecting mobility, weakness of muscles, slowness of movements, and unsteadiness of gait.
*   **Respiratory Changes:** Loss of lung elasticity leading to senile emphysema. Lungs can lose 30 to 50 percent of their maximum breathing capacity.
*   **Systemic Changes:** Loss of skin elasticity, thinning and loss of hair, and sluggish reflexes. The body's heat-regulating mechanism deteriorates, severely increasing the risk of hypothermia or heat stress.

#### 2. Problems Associated with Long-Term Illness
Certain chronic and degenerative diseases are exceptionally frequent among older populations.
*   **Cardiovascular System:** Degenerative diseases of the heart and blood vessels are major causes of death. Atherosclerosis, narrowing of blood vessels, hypertension, and coronary heart disease are highly prevalent.
*   **Locomotor System:** A wide range of articular and non-articular disorders cause extreme discomfort and disability. These include osteoarthritis, rheumatoid arthritis, gout, fibrositis, myositis, neuritis, and spondylitis of the spine. 
*   **Accidents & Injuries:** Fragile and decalcified bones make the elderly highly prone to fractures, particularly *fracture neck of femur* following minor falls at home. 
*   **Genitourinary System:** Enlargement of the prostate, dysuria, nocturia, and urgency/frequency of micturition.
*   **Endocrine System:** Diabetes mellitus is a leading cause of morbidity and death, with about 75% of diabetics being over 50 years of age. Obesity is also increasingly common.
*   **Respiratory Illnesses:** Chronic bronchitis, asthma, and emphysema dominate the upper decades of life.
*   **Cancer:** The risk rises rapidly after age 40, with cancer of the prostate being particularly common after age 65.

#### 3. Psychological and Mental Problems
Mental changes are an inevitable accompaniment of old age, often worsened by cerebral atrophy and slowed reflexes.
*   **Mental Changes:** Impaired memory, rigidity of outlook, and a strong dislike for change.
*   **Emotional Disorders:** Social maladjustment and failure to adapt to ageing can result in severe depression, inner withdrawal, bitterness, weariness of life, and suicidal tendencies.
*   **Senile Dementia:** Cognitive decline and Alzheimer's disease heavily impact the elderly.
*   **Sexual Adjustment:** Diminution of sexual activity and menopause can lead to profound physical and emotional disturbances, including irritability, jealousy, and despondency.

#### 4. Socio-Economic Problems
Old age is heavily intertwined with social and economic hardships.
*   **Economic Deprivation:** Retirement leads to a sudden reduction in income, making it difficult to afford basic amenities and healthcare. 
*   **Social Isolation & Loneliness:** Loss of status, death of a spouse and friends, and the breakdown of the traditional joint family system lead to a painful feeling of futility and genuine loneliness.

---

### Summary of Geriatric Health Problems

| **Category** | **Key Conditions & Problems** |
| :--- | :--- |
| **Ageing Process** | Cataract, glaucoma, nerve deafness, osteoporosis, emphysema, failing senses, skin/hair changes, sluggish reflexes. |
| **Chronic Illnesses** | Atherosclerosis, hypertension, osteoarthritis, rheumatoid arthritis, enlarged prostate, diabetes, chronic bronchitis, cancer (prostate). |
| **Psychological** | Impaired memory, rigid outlook, depression, senile dementia, irritability, suicidal tendencies. |
| **Socio-Economic** | Reduced income, loss of social status, loneliness, breakdown of joint family support. |

---

### 🧠 Mnemonic to Remember the Health Problems of the Aged

Think of the funny phrase: **"GRAND CAPS"** (Imagine a grandfather wearing multiple large caps to cover all his problems!)

*   **G** - **G**laucoma / **G**enitourinary issues (Enlarged prostate)
*   **R** - **R**espiratory illnesses (Asthma, Emphysema, Chronic bronchitis)
*   **A** - **A**rthritis / **A**ccidents (Fracture neck of femur)
*   **N** - **N**erve deafness / **N**utritional issues
*   **D** - **D**ementia / **D**iabetes / **D**epression
*   **C** - **C**ataract / **C**ancer / **C**ardiovascular diseases
*   **A** - **A**therosclerosis
*   **P** - **P**overty / **P**sychological problems (Rigidity of outlook)
*   **S** - **S**ocial isolation / **S**exual adjustment issues

---

### 🩺 Clinical Relevance
*   **The "Geriatric Giants":** Immobility, Instability, Incontinence, and Intellectual impairment. Recognizing these is critical because elderly patients often present with atypical symptoms. For example, a minor urinary tract infection might present simply as acute confusion or a sudden fall rather than dysuria. 
*   **Polypharmacy Risk:** Because the elderly suffer from *multiple* co-existing pathologies (e.g., osteoarthritis, hypertension, and diabetes concurrently), they are frequently prescribed numerous medications, drastically increasing the risk of adverse drug reactions and drug-induced depression. Evaluation of **Activities of Daily Living (ADL)** is the most crucial functional assessment in clinical geriatrics.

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
