---
status: pending
tags: []
subject: Pediatrics
topic: Immunization
up: 186
---

# Immunization during illness

### General Principles of Immunization During Illness

The decision to administer vaccines to a sick child requires balancing the risk of vaccine-preventable diseases against the theoretical risks of adverse events. A very common and detrimental practice is the deferral of immunization due to minor illnesses, which leads to missed opportunities and leaves the child susceptible to deadly diseases like [[measles]], [[diphtheria]], and [[pertussis]].

The fundamental rule to follow is: ***There are no contraindications to immunization of a sick child if the child is well enough to go home.***

### Minor Illnesses
Children presenting with minor illnesses should **always** be immunized if their scheduled vaccines are due. Withholding vaccines in these scenarios is an obsolete and incorrect practice. 

The following conditions are **NOT** contraindications for administering vaccines:
*   Upper respiratory tract infection (URTI) with or without low-grade fever
*   Mild [[Epidemiology & control of acute diarrheal disease|diarrhea]] or vomiting
*   [[Integrated Child Development Services|Malnutrition]] (including [[severe acute malnutrition]])
*   Localized skin infections
*   Concurrent antibiotic therapy

### Severe Acute Illnesses and Hospital Referral
If a child presents with a severe acute illness requiring immediate hospitalization or **urgent referral**, the primary focus must be on stabilization and prompt transfer.
*   **Do not immunize the child before referral.** Administering vaccines prior to transfer can unnecessarily delay life-saving referral and treatment.
*   The decision to immunize should be made by the attending staff at the referral hospital once the child's condition allows for it.

### Specific Clinical Scenarios and Guidelines

#### Diarrhea and Oral Polio Vaccine (OPV)
Children with diarrhea can and should receive their vaccines. However, the rapid transit time and altered gut mucosa during a diarrheal episode can impair the mucosal immune response to oral vaccines.
*   **Action:** If a child with diarrhea is due for their [[Poliomyelitis|Oral Polio Vaccine]] (OPV), administer the dose during the visit.
*   **Crucial Caveat:** **Do not count this dose** toward the primary immunization schedule.
*   **Follow-up:** Instruct the caregiver to bring the child back in 4 weeks to receive an extra (replacement) dose of [[OPV]].

#### Active Neurological Disease
The whole-cell pertussis component of the [[DPT vaccine]] has specific contraindications related to the [[central nervous system]].
*   **Contraindications:** Do not administer DPT vaccine to a child with an active or progressive neurological disease, or a history of recurrent convulsions. 
*   **Alternative:** In these situations, omit the pertussis component and administer the DT vaccine (Diphtheria and Tetanus toxoids) instead.

#### Immunocompromised States
Children with weakened immune systems due to underlying diseases or medications require careful evaluation before vaccination.
*   **[[Live attenuated vaccines]]** (such as [[BCG vaccine]], Oral Polio Vaccine, Measles vaccine, and [[Varicella vaccine]]) are strictly contraindicated in children with:
    *   Known symptomatic [[HIV  AIDS|HIV infection]] or [[AIDS]] (Specifically, do not give BCG to a child known to have AIDS).
    *   Underlying malignant disease (e.g., [[leukemia]], [[lymphoma]]).
    *   Treatment with high-dose [[Topical and Systemic Corticosteroids|corticosteroids]] (e.g., >2 mg/kg/day of prednisolone for >14 days) or other immunosuppressive drugs.
*   **Timing:** Live vaccines should be postponed until at least 3 months after stopping immunosuppressive therapy, and 6 months after stopping [[Chemotherapy of Multi-bacillary Leprosy|chemotherapy]].
*   **Passive Immunity:** If an immunocompromised child is exposed to a vaccine-preventable disease (e.g., measles, varicella), they should receive specific [[Immunoglobulins|immunoglobulin]] for protection.

#### Malnutrition
Children with protein-energy malnutrition or severe acute malnutrition (SAM) are at an exceptionally high risk of mortality from infectious diseases.
*   Malnutrition is a strong **indication** (not a contraindication) for immunization.
*   A child with SAM who is older than 6 months and unimmunized (or >9 months and immunized before 9 months of age) must receive the Measles vaccine upon admission, provided the child is not in shock.

### Summary of Actions Based on Illness Status

| Clinical Condition | Immunization Action |
| :--- | :--- |
| Mild illness (e.g., coryza, low-grade fever) | **Vaccinate** normally. |
| Severe illness requiring immediate hospital referral | **Defer vaccination.** Refer immediately; hospital staff will decide on immunization. |
| Acute diarrhea | **Vaccinate.** Give OPV but *do not count the dose*; repeat OPV after 4 weeks. |
| Evolving neurological disease or recurrent seizures | **Withhold DPT.** Give DT vaccine instead. |
| Severe [[Acquired Immunodeficiency Syndrome\|immunodeficiency]] (e.g., AIDS, high-dose steroids) | **Withhold live vaccines** (BCG, OPV, MMR, Varicella). Killed vaccines are safe. |

**Mnemonic to remember True Contraindications:**
Use the **"SAND"** criteria to recall when to pause or alter vaccination:
*   **S**evere acute illness requiring referral
*   **A**naphylaxis to a previous vaccine dose
*   **N**eurological progressive disease (avoid DPT)
*   **D**eficient immunity (avoid live vaccines)

> [!warning] Diagram Alert
> Flowchart showing decision-making pathway for immunizing a sick child at a primary care clinic, branching by illness severity, presence of diarrhea, neurological signs, and immune status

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
