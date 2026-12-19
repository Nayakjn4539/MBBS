---
status: pending
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 291
---

# Describe the diagnosis and management of a one

### Diagnosis and Management of Acute Respiratory Infection (ARI) in a 1-Year-Old Child

Under the **Integrated Management of Neonatal and Childhood Illness (IMNCI)** guidelines, a 1-year-old child falls into the **"2 months up to 5 years"** age category. The IMNCI strategy uses a syndromic approach to assess, classify, and manage the child based on a color-coded triage system.

#### 1. Clinical Assessment (Diagnosis)
When a 1-year-old child presents with a cough or difficult breathing, the assessment follows a strict **"Ask, Look, Listen, and Feel"** protocol.

*   **Ask:** How long has the child been having a cough or difficult breathing?
*   **Check for General Danger Signs:** 
    *   Is the child able to drink or breastfeed?
    *   Does the child vomit everything?
    *   Has the child had convulsions (fits)?
    *   Is the child lethargic or unconscious?
*   **Look, Listen, and Feel:** (The child must be calm)
    *   **Count the respiratory rate (RR)** for one full minute. *For a 1-year-old (12 months to 5 years), **fast breathing is defined as $\ge$ 40 breaths per minute***.
    *   **Look for chest indrawing:** Lower chest wall goes in during inspiration.
    *   **Look and listen for stridor:** A harsh noise during inspiration.
    *   **Look and listen for wheezing:** A high-pitched whistling sound during expiration.
    *   **Check for severe malnutrition:** This increases the case fatality rate.

> **Mnemonic for General Danger Signs:** 
> **"L-U-C-K-Y"**
> **L**ethargic or **U**nconscious
> **C**onvulsions (current or recent)
> **K**eeps vomiting everything
> **Y**ikes! Can't drink or breastfeed

> [!warning] Diagram Alert
> Flowchart of the IMNCI Assess and Classify Algorithm for Cough or Difficult Breathing in children aged 2 months to 5 years

#### 2. Classification and Management
Based on the revised IMNCI guidelines, the illness is classified into one of three color-coded categories to dictate the action required:

| Color Code | Classification | Diagnostic Signs | Management Plan |
| :--- | :--- | :--- | :--- |
| **<span style="color:red">PINK</span>** | **Severe Pneumonia or Very Severe Disease** | Any **General Danger Sign** <br> *OR* <br> **Stridor** in a calm child | **URGENT REFERRAL** to hospital.<br> $\bullet$ Give the first dose of an appropriate injectable antibiotic (Ampicillin/Penicillin + Gentamicin).<br> $\bullet$ Treat to prevent low blood sugar.<br> $\bullet$ Provide oxygen on the way if possible. |
| **<span style="color:#D4AF37">YELLOW</span>** | **Pneumonia** | **Fast breathing** ($\ge$ 40 breaths/min for a 1-yr-old) <br> *AND/OR* <br> **Chest indrawing** | **OUTPATIENT TREATMENT** <br> $\bullet$ Give oral **Amoxicillin** for 5 days (40 mg/kg/dose twice daily).<br> $\bullet$ Soothe the throat and relieve the cough with a safe remedy.<br> $\bullet$ Advise the mother when to return immediately.<br> $\bullet$ Follow up in 2-3 days. |
| **<span style="color:green">GREEN</span>** | **No Pneumonia: Cough or Cold** | No signs of pneumonia or very severe disease. | **HOME CARE** <br> $\bullet$ No antibiotics required (mostly viral etiology).<br> $\bullet$ Soothe the throat/relieve cough with safe home remedies.<br> $\bullet$ Continue feeding and fluids.<br> $\bullet$ Advise the mother when to return immediately.<br> $\bullet$ Follow up in 5 days if not improving. |

*Note: If wheezing is present with fast breathing/chest indrawing, a trial of rapid-acting inhaled bronchodilator (up to 3 times, 15-20 mins apart) is given before final classification*.

---

### Vaccines for the Prevention of ARI / Pneumonia
Immunization is a highly effective primary prevention strategy to reduce the burden of bacterial pneumonias and respiratory complications. The following vaccines provided under the Universal Immunization Programme (UIP) prevent ARI:

1.  **Pneumococcal Conjugate Vaccine (PCV):** 
    *   Protects against *Streptococcus pneumoniae*, the leading bacterial cause of severe childhood pneumonia. 
    *   *Schedule:* 2 primary doses at 6 and 14 weeks, with a booster at 9-12 months.
2.  **Pentavalent Vaccine:**
    *   Provides protection against **Haemophilus influenzae type b (Hib)**, **Diphtheria**, and **Pertussis** (whooping cough), all of which are major respiratory pathogens. 
    *   *Schedule:* Given at 6, 10, and 14 weeks of age.
3.  **Measles Vaccine (as MR or MMR):**
    *   Pneumonia is the most common fatal complication of measles. Preventing measles directly reduces secondary severe respiratory infections. 
    *   *Schedule:* 1st dose at 9-12 months, 2nd dose at 16-24 months.

> **Mnemonic for ARI-Preventing Vaccines:** 
> **"P-H-D in P-M"** (Imagine a smart doctor preventing pneumonia)
> **P**neumococcal (PCV)
> **H**ib (in Pentavalent)
> **D**iphtheria (in Pentavalent)
> **P**ertussis (in Pentavalent)
> **M**easles (MR/MMR)

**Clinical Relevance:** 
Always instruct mothers that cough syrups containing ephedrine, codeine, or alcohol are **strictly discouraged** in children with uncomplicated upper respiratory infections. Only saline nasal drops should be recommended for a blocked nose. Early recognition of fast breathing by the mother and timely seeking of care are the most critical factors in determining survival outcomes.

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
