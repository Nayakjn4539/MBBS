---
status: pending
tags: []
subject: Pediatrics
topic: Disorders Of Growth
up: 14
---

# Failure to Thrive

### Definition
Failure to thrive (FTT), also referred to as faltering growth, is a condition used to describe infants and children (typically up to 5 years of age) whose physical growth is significantly less than that of their peers of the same age and sex. 

The standardized diagnostic criteria include:
*   Body weight consistently below the 3rd percentile for age and sex.
*   Failure to gain weight at the expected rate over a specified period.
*   A downward crossing of two major percentile lines on a standardized growth chart.

### Epidemiology
*   **Non-organic FTT (Psychosocial FTT)**: Accounts for the vast majority (**~80%**) of cases. It primarily stems from environmental, psychosocial, or nutritional deprivation without an underlying medical condition.
*   **Organic FTT**: Accounts for the remaining **~20%** of cases and is driven by an identifiable underlying medical illness. 
*   *Note*: Organic and non-organic factors often coexist. For example, a child with [[cerebral palsy]] (organic) may also suffer from inadequate caloric intake due to severe feeding difficulties or emotional neglect (non-organic).

### Differential Diagnosis and Specific Etiologies

> [!warning] Diagram Alert
> Flowchart illustrating the algorithmic approach to categorizing Failure to Thrive into Non-organic, Organic, and Mixed etiologies based on history and physical examination findings

**Mnemonic for Organic Causes of FTT:** **"GREAT CINC"**
*   **G**astrointestinal
*   **R**enal
*   **E**ndocrine
*   **A**irway / Respiratory
*   **T**oxins / Miscellaneous
*   **C**ardiovascular
*   **I**nfections
*   **N**eurological
*   **C**hromosomal / Genetic

| Category | Specific Etiologies |
| :--- | :--- |
| **Non-organic (80%)** | Poverty, lack of knowledge regarding proper diet/feeding, inadequate breastfeeding, feeding diluted formula milks, delayed complementary feeding, dysfunctional parent-child relationship, emotional deprivation, child abuse, child neglect. |
| **Gastrointestinal** | [[Gastro-oesophageal reflux Disease\|Gastroesophageal reflux disease]] (GERD), malabsorption (e.g., [[celiac disease]], [[cystic fibrosis]]), [[inflammatory bowel disease]], [[pyloric stenosis]], cleft palate, milk protein intolerance. |
| **Respiratory** | Severe [[bronchial asthma]], bronchopulmonary dysplasia, chronic respiratory infections. |
| **Cardiovascular** | [[Congenital heart disease]] (CHD), [[Heart failure\|congestive heart failure]] (CHF). |
| **Renal** | Recurrent [[Treatment of Urinary Tract Infections\|urinary tract infections]] (UTI), [[chronic kidney disease]] (CKD), renal tubular acidosis (RTA). |
| **Neurological** | Mental retardation, cerebral palsy, various CNS anomalies. |
| **Endocrine** |[[Physiology/Jignotes/Thyroid Gland/Hypothyroidism]]], [[diabetes mellitus]], [[adrenal insufficiency]], [[growth hormone deficiency]]. |
| **Infections** | [[Tuberculosis]], [[human immunodeficiency virus]] (HIV), chronic parasitic infections / worm infestation, perinatal infections (TORCH). |
| **Genetic / Constitutional** | Chromosomal anomalies (e.g., [[Down syndrome]], [[Turner syndrome]]), [[inborn errors of metabolism]] (IEM). |
| **Miscellaneous** | Immunodeficiency disorders, underlying malignancy, [[lead poisoning]], collagen vascular disorders. |

### Steps in Assessment

**1. Detailed History**
*   **Feeding and Dietary History**: Calculate total caloric intake. Ask about breastfeeding positioning/attachment, formula preparation (to rule out diluted formula), and weaning practices.
*   **Medical History**: Screen for symptoms of organic disease (e.g., chronic cough, persistent diarrhea, recurrent vomiting, polyuria). 
*   **Birth History**: Check for low birth weight or intrauterine growth restriction (IUGR). 
*   **Psychosocial & Family History**: Evaluate family dynamics, parental mental health (e.g., maternal postnatal depression), financial status, and living environment. 

**2. Physical Examination**
*   **Anthropometry**: Accurately measure weight, supine length (or standing height), and head circumference. Plot on the appropriate growth chart.
*   **General Examination**: Assess for loss of subcutaneous fat, poor muscle bulk (e.g., wasting of gluteal muscles often seen in celiac disease), and signs of systemic disease (pallor, jaundice, clubbing). 
*   **Dysmorphic Features**: Look for signs suggesting a genetic syndrome.
*   **Behavioral Observation**: Directly observe a feeding session. Note the parent-child interaction for subtle interactive difficulties, maternal apathy, or child food refusal.

**3. Investigations**
Routine extensive laboratory testing is not recommended unless indicated by history and physical examination. In suspected organic FTT, the first-line evaluations include:
*   Complete blood count (CBC) with ESR (ESR).
*   [[urine examination#Urine Microscopy|Urine microscopy]] and urine culture (to rule out silent UTI or RTA).
*   Stool microscopy and stool culture (to rule out malabsorption or parasitic infection).
*   [[Liver function tests]] (LFT) and [[kidney function tests]] (KFT).
*   Serum electrolytes and [[Diagnosis of Respiratory Illness#Blood Gas Analysis|blood gas analysis]]. 
*   *Diagnostic pearl*: Rapid weight gain in response to adequate caloric feeding during a brief hospital admission strongly confirms a diagnosis of psychosocial FTT (non-organic).

### Management

**1. Nutritional Rehabilitation**
*   The primary goal is achieving catch-up growth.
*   Provide diets rich in adequate calories and proteins (150% of the recommended daily allowance for the child's expected weight).
*   Correct feeding misconceptions: Establish proper breastfeeding techniques or proper introduction of complementary foods. 
*   In severe cases, temporary nasogastric tube feeding or enteral supplementation may be required.

**2. Treatment of Organic Causes**
*   Implement specific disease-modifying therapies if an organic cause is identified (e.g., a strict gluten-free diet for celiac disease, thyroxine for hypothyroidism, or surgical repair for cleft palate).

**3. Psychosocial Management**
*   Provide intensive parental counseling and education.
*   Involve medical social workers for resolution of family issues, financial assistance, or when child abuse/neglect is suspected.
*   Treat maternal depression if present.

**4. Indications for Hospitalization**
Admission is generally reserved for severe cases or diagnostic dilemmas:
*   Presence of [[severe acute malnutrition]] or hemodynamic instability.
*   Need for controlled observation of feeding and parent-child interaction.
*   Lack of catch-up growth despite adequate outpatient management.
*   When a complex organic workup is needed.
*   Strong suspicion of child abuse, fabrication of illness, or severe neglect where the child needs immediate protection.

**5. Prognosis**
*   If recognized and managed early, the physical growth recovery is generally excellent.
*   However, the long-term prognosis for cognitive, emotional, and neurodevelopmental outcomes is variable; prolonged periods of malnutrition in infancy can cause permanent deficits. Regular long-term monitoring of developmental milestones is mandatory.

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
