---
status: pending
tags: []
subject: Pediatrics
topic: Nutrition
up: 82
---

# Overnutrition adn Obsesity

### Overnutrition and Obesity

**Overnutrition** implies an excessive intake of nutrients, primarily calories, leading to increased body fat accumulation. In the pediatric population, obesity is a major public health concern due to its long-term metabolic, cardiovascular, and psychosocial consequences. 

#### Diagnostic Criteria and Anthropometry
The assessment of obesity is primarily based on the calculation of the Body Mass Index ([[Obesity|BMI]]).
*   **Formula**: BMI = Weight (kg) / Height (m2).
*   **Indian Academy of Pediatrics (IAP) 2015 Guidelines**: To identify children at risk for metabolic complications, lower BMI cutoffs are recommended for the Indian population.
    *   *Overweight*: Extrapolated to the 23rd adult equivalent centile. This corresponds to approximately 0.55 SDS (71st centile) for males and 0.67 SDS (75th centile) for females.
    *   *Obesity*: Extrapolated to the 27th adult equivalent centile. This corresponds to 1.33 SDS (90th centile) in males and 1.63 SDS (95th centile) in females.

#### Etiology and Risk Factors
While most cases are attributed to exogenous or simple obesity (caloric excess and sedentary lifestyle), specific secondary causes must be ruled out, especially if the child presents with [[short stature]], severe early-onset obesity, or syndromic features. Interestingly, child poverty and lower socioeconomic status are also strongly associated with the development of obesity.

**Mnemonic for Syndromic Causes of Obesity**: **P**udgy **P**eople **B**ear **H**eavy **G**irth
*   **P** - [[Prader-Willi syndrome]]
*   **P** - [[Pseudohypoparathyroidism]]
*   **B** - Bardet-Biedl syndrome
*   **H** - Hypothalamic syndrome
*   **G** - Glucocorticoid excess (Cushing's syndrome)

#### Clinical Complications
Childhood obesity affects nearly every major organ system. Identifying these complications is a critical part of the clinical evaluation.

| System | Associated Complications |
| :--- | :--- |
| **Gastrointestinal** | [[Non-alcoholic fatty liver disease]], gallstones, gastroesophageal reflux. |
| **Skeletal** | Blount's disease (tibia vara), [[slipped capital femoral epiphysis]], increased risk of bone fractures. |
| **Respiratory** | Obstructive sleep apnea, hypoventilation syndrome. |
| **Neurological** | Benign intracranial hypertension (pseudotumor cerebri). |
| **Psychological** | Mood disorders, low self-esteem, high risk of being bullied, depression. |

**Mnemonic for Complications**: **O-B-E-S-I-T-Y**
*   **O** - **O**bstructive sleep apnea
*   **B** - **B**lount's disease 
*   **E** - **E**motional (depression, low self-esteem)
*   **S** - **S**lipped capital femoral epiphysis
*   **I** - **I**ntracranial hypertension (benign)
*   **T** - **T**riglycerides / Fatty liver (NAFLD)
*   **Y** - **Y**es to Gallstones and GERD

#### Evaluation and Approach
> [!warning] Diagram Alert
> flowchart for the clinical approach and management of childhood obesity
1.  **Detailed History**: Focus on dietary habits, physical activity, screen time (TV and computer games), and family history of obesity or [[metabolic syndrome]].
2.  **Physical Examination**: Calculate BMI, measure blood pressure, and plot on appropriate centile charts. Look for dysmorphic features, short stature (suggestive of endocrine/syndromic causes), and markers of insulin resistance like [[acanthosis nigricans]].
3.  **Screening for Comorbidities**: If early-onset or syndromic features are present, prompt investigations are warranted to exclude pathological causes. 

#### Management Strategies
Management is stepped up gradually depending on the severity, presence of complications, and response to initial interventions.

1.  **Lifestyle and Dietary Modifications** (First-line)
    *   Focus on healthy eating habits, decreasing consumption of high-calorie/low-nutrient foods, and portion control.
    *   Encourage increased physical activity and limit sedentary behaviors (like TV and computer games).
    *   Provide continuous psychological support by a multi-disciplinary team comprising a pediatrician, dietitian, exercise physiologist, and psychologist.
2.  **Pharmacotherapy**
    *   Restricted to the most severe cases of obesity that are associated with significant medical complications.
    *   Approved options may include Sibutramine, Acarbose, and Orlistat.
3.  **Surgical Intervention**
    *   Bariatric surgery is increasingly considered for adolescents with morbid obesity and severe life-threatening complications.
    *   Common procedures include Roux-en-Y gastric bypass and adjustable gastric banding.

#### Prevention
Preventive strategies must be implemented at the population level and require commitment from families, schools, and communities.
*   **School-based Programs**: Schools can combat the epidemic through health education, providing healthy meals and snacks, and encouraging physical fitness.
*   **Community Level**: Promote environments that encourage physical activity and limit the marketing of unhealthy foods to children.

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
