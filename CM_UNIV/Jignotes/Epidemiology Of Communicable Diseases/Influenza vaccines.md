---
status: pending
tags: []
subject: Community medicine
topic: Epidemiology Of Communicable Diseases
up: 148
---

# INFLUENZA VACCINES

Influenza viruses undergo frequent antigenic changes (primarily **antigenic drift**), which necessitates the annual updating of influenza vaccines to match the circulating strains. Currently, vaccines are designed to protect against human influenza A (H1N1 and H3N2) and influenza B viruses.

### **1. Classification & Types of Influenza Vaccines**
Influenza vaccines are broadly classified into **Inactivated** and **Live Attenuated** vaccines. Recent advancements also include recombinant and cell-cultured technologies. 

Depending on the number of strains covered, they are:
*   **Trivalent Vaccines:** Contain three viruses (Type A H1N1, Type A H3N2, and one Type B).
*   **Quadrivalent Vaccines:** Contain four viruses (Two Type A and Two Type B strains) to increase the likelihood of adequate protection.

#### **A. Inactivated Influenza Vaccines (IIVs)**
IIVs are the most commonly used influenza vaccines worldwide. They are prepared by growing the virus in embryonated chicken eggs, followed by inactivation and detergent solubilization.

*   **Sub-types:** 
    *   *Whole virus vaccines:* Inactivated intact viruses.
    *   *Split-virus vaccines:* Highly purified, disrupted virus particles. Lesser side effects; useful for children.
    *   *Subunit vaccines:* Contain only Hemagglutinin (HA) and Neuraminidase (NA) proteins.
    *   *Virosomal/Adjuvanted vaccines:* HA and NA antigens carried by an oil-in-water liposome-like particle.
*   **Dose & Route:** 0.5 ml for adults; 0.25 ml for paediatrics. Administered via **Intramuscular (IM)** (deltoid) or **Intradermal (ID)** route. For infants, the anterolateral aspect of the thigh is preferred.
*   **Schedule:** 
    *   Single annual dose for persons $\ge$ 9 years.
    *   Children (6 months to 8 years) receiving the vaccine for the *first time* require **two doses** administered at least 28 days apart.
*   **Efficacy:** ~60% effective in healthy individuals <65 years. In the elderly, it is 50-60% effective in preventing hospitalization and 80% effective in preventing death. Immunity lasts for 6-12 months.
*   **Adverse Effects:** Local pain/redness, transient fever, myalgia, headache. Rarely, Guillain-Barré syndrome (GBS).

#### **B. Live Attenuated Influenza Vaccine (LAIV)**
Approved in 2003, this vaccine uses cold-adapted, live attenuated viruses that replicate effectively in the relatively cooler mucosa of the nasopharynx.

*   **Dose & Route:** Administered via **Intranasal spray** (half of the dose is sprayed into each nostril).
*   **Schedule:** Single dose annually. 
*   **Target Group:** Approved *only* for healthy, non-pregnant persons aged **2 to 49 years**.
*   **Efficacy:** 87% against culture-confirmed influenza in children.
*   **Adverse Effects:** Runny nose, nasal congestion, cough, low-grade fever. 

#### **C. Newer Technologies**
*   **Cell-cultured vaccines:** Grown in animal cells instead of eggs. Faster manufacturing, though trace egg proteins may still be present.
*   **Recombinant flu vaccine:** Isolates HA genes/proteins grown in insect cell cultures. Contains 3x the standard HA amount. **100% egg-free**.

---

### **2. Comparison of IIV vs. LAIV**

| Feature | Inactivated Influenza Vaccine (IIV) | Live Attenuated Influenza Vaccine (LAIV) |
| :--- | :--- | :--- |
| **Type of Immunity** | Systemic (IgG) | Local mucosal (IgA) + Systemic (IgG) |
| **Route** | Intramuscular / Intradermal | Intranasal spray |
| **Approved Age** | $\ge$ 6 months | 2 to 49 years |
| **Use in Pregnancy** | **Highly Recommended** | **Contraindicated** |
| **Use in Immunocompromised**| Safe | **Contraindicated** |
| **Egg Allergy Risk** | High (except recombinant) | High |

---

### **3. Contraindications to Influenza Vaccines**

*   **For IIV:** 
    *   Infants $<6$ months of age.
    *   Severe allergy to chicken eggs (except for recombinant vaccines).
    *   History of severe allergic/anaphylactic reaction to a previous dose.
    *   History of Guillain-Barré Syndrome (GBS) within 6 weeks of a previous flu vaccine.
    *   Moderate-to-severe acute illness with fever (postpone until recovery).

*   **For LAIV (Strict Contraindications):**
    *   Pregnant women.
    *   Immunosuppressed individuals (e.g., HIV, malignancies).
    *   Extremes of age ($<2$ years or $\ge50$ years).
    *   Children/adolescents on long-term **aspirin therapy**.
    *   Persons with chronic medical conditions (asthma, COPD, diabetes, renal failure).

> **Clinical Relevance:** 
> Why avoid LAIV in children taking aspirin? Due to the risk of triggering **Reye's Syndrome** (a rapidly progressive hepatic failure and encephalopathy associated with viral infections and aspirin use in children).

---

### **4. Priority Groups for Vaccination (WHO Guidelines)**

Because influenza vaccines are often in limited supply during outbreaks, WHO recommends prioritizing vulnerable populations.

> **Mnemonic to remember Priority Groups: "PHARMA"**
> *   **P**regnant women (First priority!)
> *   **H**ealthcare workers (To protect infrastructure and prevent nosocomial spread)
> *   **A**ged individuals (>65 years)
> *   **R**isk groups (Persons >6 months with chronic cardiac, pulmonary, metabolic, or renal conditions)
> *   **M**inors (Healthy children)
> *   **A**dults (Healthy adults 15-49 years, then 49-65 years)

---

### **5. Special Influenza Vaccines (Pandemic/Avian/Swine Flu)**

*   **Swine Flu (Pandemic H1N1 2009):** 
    *   *PANENZA* is a split-virus, inactivated, non-adjuvanted monovalent vaccine containing the A/California/7/2009 (H1N1) strain. 
    *   Dose is 0.5 ml IM. Stored at +2°C to +8°C.
*   **Bird Flu (Avian H5N1):**
    *   An inactivated vaccine was licensed in 2007 for people 18–64 years. Given in 2 doses, 28 days apart. However, rapid mutation of the H5N1 strain makes stockpiling challenging.

---

### **6. Storage and Cold Chain**
*   **Temperature:** Store between **+2°C to +8°C** in the Ice Lined Refrigerator (ILR). 
*   **Freeze Sensitivity:** Influenza vaccines are **highly freeze-sensitive**. They must *never* be frozen. Freezing destroys the antigen structure.
*   **Shake Test:** Applicable to check if the vaccine has been accidentally frozen and damaged.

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
