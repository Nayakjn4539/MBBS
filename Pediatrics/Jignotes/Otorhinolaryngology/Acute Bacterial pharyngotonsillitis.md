---
status: pending
tags: []
subject: Pediatrics
topic: Otorhinolaryngology
up: 312
---

# Acute Bacterial pharyngotonsillitis

### Etiology of Acute Bacterial Pharyngotonsillitis

Acute bacterial pharyngotonsillitis is a common upper respiratory tract infection in the pediatric population. 
*   **Most Common Pathogen:** Group A beta-hemolytic streptococci (GABHS), responsible for the majority of bacterial cases.
*   **Less Common Pathogens:** Non-group A streptococci, [[Staphylococcus aureus]], Hemophilus influenzae, [[Moraxella catarrhalis]], [[Corynebacterium diphtheriae]], [[Neisseria gonorrhoeae]], Chlamydia species, and Mycoplasma species.

### Clinical Features

The clinical presentation of streptococcal pharyngotonsillitis is typically more acute and toxic compared to viral etiologies.
*   **Onset:** Abrupt onset of high [[fever]], severe throat pain, [[dysphagia]], and odynophagia (painful swallowing).
*   **Associated Symptoms:** Headache, [[Chronic abdominal pain|abdominal pain]], nausea, and vomiting (especially common in children).
*   **Oropharyngeal Examination:** Enlarged, erythematous bilateral tonsils often studded with yellow follicles. Severe cases exhibit purulent exudation with or without membrane formation over the tonsils.
*   **Lymph Nodes:** Swollen, tender anterior cervical lymphadenopathy.
*   *Key Differentiating Feature:* The absence of rhinorrhea (nasal discharge), cough, and [[conjunctivitis]] strongly points towards a bacterial cause rather than a viral infection.

### Diagnosis 

Differentiating bacterial from viral pharyngitis solely on clinical grounds can be challenging. A structured approach is essential.

#### Modified Centor Score
The Modified Centor Score is a highly effective clinical tool used to estimate the probability that pharyngitis is streptococcal, guiding both testing and empiric treatment.

**Mnemonic to remember Centor Criteria: C-E-N-T-OR**
*   **C** - **C**ough absent
*   **E** - **E**xudates on tonsils
*   **N** - **N**odes (tender anterior cervical)
*   **T** - **T**emperature (Fever)
*   **OR** - **OR** age modifier

| Criteria | Points |
| :--- | :--- |
| **Absence of cough** | 1 |
| **Swollen, tender anterior cervical nodes** | 1 |
| **Temperature > 100.4°F (38°C)** | 1 |
| **Tonsillar exudates or swelling** | 1 |
| **Age 3–14 years** | 1 |
| **Age 15–44 years** | 0 |
| **Age 45 years or older** | -1 |

**Interpretation of the Score:**
*   **Score 0–1 (Low Risk):** Risk of GABHS is low. No further testing or antibiotics indicated.
*   **Score 2–3 (Moderate Risk):** Obtain a throat culture or perform a rapid antigen test. If positive, treat with antibiotics.
*   **Score $\ge$ 4 (High Risk):** Empiric treatment with antibiotics is justified. 

> [!warning] Diagram Alert
> flowchart showing the stepwise management of a patient with sore throat based on the modified centor score

#### Investigations
*   **Rapid strep test:** Provides results within 10 minutes. A positive test confirms GABHS.
*   **Throat swab culture:** The gold standard. Must be performed if the rapid test is negative but clinical suspicion remains high.
*   **Complete blood count:** Often reveals an elevated neutrophil count (leukocytosis).

### Differential Diagnosis

*   **Viral pharyngitis:** Gradual onset, marked by cough, hoarseness, and rhinitis.
*   **[[Infectious mononucleosis]]:** Caused by [[Epstein-Barr virus]]. Presents with fatigue, massive tonsillar enlargement, generalized lymphadenopathy, [[Chronic Liver Disease|hepatosplenomegaly]], and atypical lymphocytes on smear. Ampicillin administration characteristically causes an itchy maculopapular rash.
*   **[[Diphtheria]]:** Presents with a thick, grayish-white pseudomembrane that bleeds upon peeling, accompanied by severe toxemia and a "bull neck" appearance.
*   **[[Enteroviruses#Herpangina|Herpangina]]:** Caused by [[Coxsackie virus]]. Papulovesicular lesions with erythematous halos on the soft palate and anterior tonsillar pillars.
*   **Pharyngoconjunctival fever:** Caused by adenovirus type III. Triad of fever, pharyngitis, and conjunctivitis.

### Complications

Timely antibiotic initiation is crucial to prevent the following complications:
*   **Suppurative Complications:** Bacteremia, [[peritonsillar abscess]] (quinsy), [[parapharyngeal abscess]], and [[retropharyngeal abscess]].
*   **Non-Suppurative Complications:** [[Streptococcal infections|Scarlet fever]], [[acute rheumatic fever]], and poststreptococcal glomerulonephritis.

### Management 

#### Symptomatic Therapy
*   **Warm saline gargles:** Provides local soothing in older children.
*   **Analgesics/Antipyretics:** [[Paracetamol]] for fever and pain relief.
*   **Diet and Rest:** Soft diet (custard, rice, lentil gruel) due to painful swallowing. Ensure adequate hydration and bed rest.

#### Specific Antimicrobial Therapy
The goal is to eradicate the streptococcal infection completely, which requires a full **10-day course** of antibiotics regardless of early symptomatic improvement.

*   **First-line therapy:** Oral [[Amoxicillin]] or Penicillin V for 10 days.
*   **If compliance is an issue:** A single intramuscular injection of Benzathine penicillin.
*   **In Penicillin allergy:** Macrolides such as [[Erythromycin]], [[Azithromycin]], or [[Clarithromycin]].
*   **Refractory cases/Carrier states:** Often due to beta-lactamase producing bacteria. Use Amoxicillin-clavulanic acid (Co-amoxiclav), [[Clindamycin]], or third-generation cephalosporins (Cefdinir, Cefpodoxime). *Note: [[Cotrimoxazole]] should not be used for streptococcal sore throat.*

### Surgical Management: Tonsillectomy

[[Tonsillectomy]] does not prevent all future pharyngeal infections but is indicated under specific strict criteria:
*   **Recurrent Acute Tonsillitis:** Defined as $>7$ documented attacks in the preceding year, $\ge 5$ episodes per year for 2 consecutive years, or $\ge 3$ episodes per year for 3 consecutive years.
*   **Other indications:** 
    *   Recurrent peritonsillar abscess.
    *   Adenotonsillar hypertrophy causing obstructive sleep apnea, cor pulmonale, speech defects, or failure to thrive.
    *   Recurrent tonsillitis associated with [[valvular heart disease]] or recurrent febrile seizures.
    *   Suspected tonsillar neoplasia.
    *   Diphtheria carriers or symptomatic tonsilloliths.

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
