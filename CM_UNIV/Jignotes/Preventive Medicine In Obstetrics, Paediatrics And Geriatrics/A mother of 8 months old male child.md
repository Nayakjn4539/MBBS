---
status: Exam
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 286
---

# A mother of 8 months old male child

### **a) Classification as per IMNCI Guidelines**

**Step 1: Analyze the Clinical Data**
*   **Age of the child:** 8 months (Falls under the IMNCI category of *2 months up to 5 years*).
*   **Major Symptom:** Cough and breathlessness.
*   **Respiratory Rate (RR):** 64 breaths/minute. 
*   **Chest indrawing:** Absent. 
*   **General Danger Signs:** Absent (no history of convulsions, lethargy, or inability to feed mentioned).

**Step 2: Apply IMNCI Cut-offs for Fast Breathing**

| Age Group | Fast Breathing Cut-off |
| :--- | :--- |
| < 2 months | $\ge$ 60 breaths/min |
| **2 months up to 12 months** | **$\ge$ 50 breaths/min** |
| 12 months up to 5 years | $\ge$ 40 breaths/min |

*Since the 8-month-old child has an RR of 64/min, **Fast Breathing is PRESENT**.*

**Step 3: Final Classification**
Because the child has fast breathing but **NO** chest indrawing and **NO** general danger signs, the child is classified as:
*   **Classification:** **<u>PNEUMONIA</u>**
*   **Color Code:** **Yellow** (Requires specific medical treatment and advice at the outpatient health facility/home).

---

### **b) Treatment and Follow-up Protocol as per IMNCI**

**1. Out-Patient / Home Treatment**
*   **Antibiotic Therapy:** Give an appropriate oral antibiotic. The first-line drug of choice is **Oral Amoxicillin** (at least 40 mg/kg/dose twice daily for 5 days). *Give the first dose at the clinic and teach the mother how to administer the rest.* 
*   **Symptomatic Relief:** 
    *   Soothe the throat and relieve the cough with a safe, home remedy (e.g., warm sweet drink).
    *   Avoid commercial cough syrups containing codeine, ephedrine, or alcohol.
    *   Relieve fever with **Paracetamol** (since the child's temperature is 101˚F, calculate dose at 10-15 mg/kg).
*   **Counsel the Mother:** 
    *   Advise the mother to continue feeding and breastfeeding to prevent malnutrition.
    *   Clear nasal secretions using a cloth soaked in water if it interferes with feeding.
*   **When to Return Immediately:** Educate the mother to bring the child back *immediately* if the child develops any danger signs: becomes sicker, is not able to drink/breastfeed, develops fast/difficult breathing, or chest indrawing.

**2. Follow-Up Protocol**
*   **Schedule:** Ask the mother to return for a follow-up assessment in **<u>2 days</u>**.
*   **Reassessment at Follow-up:**
    *   **If Improving:** (Breathing is slower, less fever, eating better) $\rightarrow$ Tell the mother to complete the 5-day course of the oral antibiotic.
    *   **If Same or Worse:** (Breathing is still fast, chest indrawing develops, or danger signs appear) $\rightarrow$ Give a dose of second-line/injectable antibiotic and **Refer urgently to the hospital**.

---

### **c) Prevention of Acute Respiratory Tract Infection (ARI)**

Preventing ARI involves modifying environmental, nutritional, and host-immunity factors.

**1. Specific Protection (Immunization)**
*   **Vaccines:** Protect the child against vaccine-preventable respiratory pathogens by ensuring adherence to the National Immunization Schedule (NIS).
    *   **Measles Vaccine:** Post-measles pneumonia is a highly fatal complication. 
    *   **Pentavalent/DPT Vaccine:** Protects against Diphtheria, Pertussis (Whooping cough), and *Haemophilus influenzae type B* (Hib).
    *   **Pneumococcal Conjugate Vaccine (PCV):** Specifically protects against *Streptococcus pneumoniae*, the leading cause of bacterial pneumonia.

**2. Nutritional Interventions**
*   **Exclusive Breastfeeding:** Promoted for the first 6 months. Human milk contains immunoglobulins (IgA) and other humoral factors that directly protect the respiratory mucosa.
*   **Vitamin A Supplementation:** Essential for maintaining the functional integrity of the respiratory epithelium. Administer routinely starting at 9 months of age.
*   **Appropriate Weaning:** Introducing timely, hygienic, and nutritious complementary foods after 6 months to prevent protein-energy malnutrition, which severely compromises immunity.

**3. Environmental and Social Modifications**
*   **Reduce Indoor Air Pollution:** Avoid the use of biomass fuels (like chulhas/wood) indoors. 
*   **Prevent Passive Smoking:** Exposure to tobacco smoke paralyzes respiratory cilia and severely predisposes infants to ARIs.
*   **Housing Sanitation:** Prevent overcrowding in houses and ensure adequate cross-ventilation. 

> **Mnemonic for ARI Prevention: "BREATH"**
> *   **B** - **B**reastfeeding (exclusive for 6 months)
> *   **R** - **R**educe overcrowding & passive smoking
> *   **E** - **E**nvironmental hygiene (reduce indoor biomass smoke)
> *   **A** - **A**dequate nutrition & Vitamin A
> *   **T** - **T**imely immunization (PCV, Hib, Measles, DPT)
> *   **H** - **H**and washing & personal hygiene

---

> [!warning] Diagram Alert
> A flowchart depicting the IMNCI classification of a child (2 months to 5 years) presenting with cough/difficult breathing. It branches out into Pink (Very Severe Disease/Severe Pneumonia), Yellow (Pneumonia), and Green (No Pneumonia: Cough or Cold) based on danger signs, chest indrawing, and fast breathing.

---

**🌟 Clinical Relevance:**
In the community setting, accurately counting the respiratory rate for a full 60 seconds when the child is calm is the *most crucial* clinical skill for a medical officer. Differentiating simple "No Pneumonia (Cough/Cold)" from "Pneumonia" saves children from unnecessary broad-spectrum antibiotic abuse, while catching "chest indrawing" early dramatically drops the mortality rate from hypoxemia and sepsis.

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
