---
status: pending
tags: []
subject: Pediatrics
topic: Immunization
up: 164
---

# DPT vaccine

### DPT Vaccine (Diphtheria, Pertussis, and Tetanus Vaccine)

The **DPT vaccine** is a combined active immunization agent designed to protect against three highly contagious and potentially fatal bacterial diseases: **[[Diphtheria]]**, **[[Pertussis]]** (whooping cough), and **[[Tetanus]]**. 

#### Vaccine Classification and Types
The DPT vaccine falls under the category of **killed vaccines** (inactivated and toxoid). It is available in two main formulations based on the pertussis component:
*   **DTwP vaccine (Whole-cell Pertussis)**: Contains killed whole cells of *[[Bordetella pertussis]]*. It is highly immunogenic with superior long-term efficacy (>10 years) but is more reactogenic. 
*   **DTaP vaccine (Acellular Pertussis)**: Contains purified components of the pertussis bacillus (e.g., pertussis toxin (PT), filamentous hemagglutinin (FHA), and pertactin (PRN)). It was synthesized to decrease reactogenicity; it causes fewer local and systemic reactions but provides slightly lower long-term immunity and is more expensive. 

**Note on [[Combination vaccines]]**: In the current [[National Immunization Schedule]] (NIS) of India, DTwP is predominantly administered as part of the **[[Pentavalent vaccine]]** (DTwP + [[Hepatitis B vaccine]] + Hib vaccine) during the primary series.

#### Composition and Efficacy
*   **Contents per 0.5 mL dose**: 
    *   **Diphtheria toxoid**: 20–30 Lf (Limits of flocculation)
    *   **Tetanus toxoid**: 5–10 Lf
    *   **Pertussis antigen**: 20 million killed bacilli (in DTwP) OR 25 mg PT + 25 mg FHA (in DTaP)
*   **Efficacy**: 
    *   Diphtheria and Tetanus components: >95% to 100%.
    *   Pertussis component: 70–90%.
*   **Storage**: Must be stored strictly at **2–8°C** in the cold chain. It is highly cold-sensitive and must *never* be frozen. Freeze watch indicators are used to monitor cold injury.

#### Dosage, Route, and Administration
*   **Dose Volume**: 0.5 mL.
*   **Route of Administration**: Deep **intramuscular injection** (IM).
*   **Site**: Anterolateral aspect of the thigh in infants and toddlers.

#### Immunization Schedule
The vaccine is given in a multidose series to ensure proper immunological memory. *Never administer primary DPT vaccines to children >7 years of age* due to the high risk of severe adverse reactions to the full-dose diphtheria and pertussis antigens.

*   **Primary Series** (Usually given as Pentavalent vaccine):
    *   1st dose: 6 weeks
    *   2nd dose: 10 weeks
    *   3rd dose: 14 weeks
*   **Booster Doses** (Given as standalone DPT or combination DTaP/IPV/Hib):
    *   1st Booster: 15–18 months (or 16–24 months as per NIS)
    *   2nd Booster: 4–6 years of age (Preschool booster)

#### Catch-up Vaccination Guidelines
*   **Children < 7 years**: Administer 3 doses of DTwP/DTaP at 0, 1, and 6-month intervals.
*   **Children > 7 years**: Do NOT use DTwP or DTaP. Use **Tdap vaccine** (Tetanus + reduced diphtheria toxoid + acellular pertussis) followed by **Td vaccine** for subsequent doses (Schedule: 0, 1, and 6 months).

> [!warning] Diagram Alert
> Flowchart illustrating the decision tree for DPT administration based on age cut-offs (before 7 years vs. after 7 years) and previous severe vaccine reactions

#### Tdap and TT Vaccines (Adolescents & Adults)
Immunity against tetanus, diphtheria, and pertussis wanes over 5–10 years. Therefore, modified vaccines with reduced antigen concentrations are used for older populations to prevent them from becoming reservoirs of infection.
*   **Tdap vaccine**: Replaces the 10-year TT booster. Administered as a single dose to adolescents (10–18 years). 
*   **Pregnancy**: A single dose of Tdap is recommended in *every* pregnancy between 27 and 36 weeks of gestation (preferable over TT) to provide maternal antibodies to the newborn. 
*   **Tetanus Toxoid (TT)**: Part of the traditional national schedule given at 10 and 16 years, though Td/Tdap is now highly preferred.

#### Adverse Effects and Complications
Reactions are significantly more common with the whole-cell variant (DTwP) than the acellular variant (DTaP).

**Common and Mild Side Effects**:
*   Local reactions: Pain, erythema, induration, and swelling at the injection site.
*   Systemic: Mild to moderate fever, irritability, soreness. *Parents should be counseled that fever indicates the vaccine is working; [[paracetamol]] can be used for symptomatic relief.*

**Severe Complications (Red Flags)**:
1.  **[[Seizures|Convulsions]]**: Occurring within 72 hours of administration.
2.  **Encephalopathy**: Occurring within 7 days of administration.
3.  **[[Anaphylaxis]]**: Severe allergic reaction.
4.  **Hypotonic hyporesponsive episode (HHE)**: A shock-like state.
5.  **Hyperpyrexia**: Fever ≥ 105°F (40.5°C).
6.  Persistent, inconsolable, high-pitched crying lasting > 3 hours.

#### Contraindications
*   **Absolute Contraindications**: 
    *   Any of the severe complications listed above (especially encephalopathy, anaphylaxis, or shock-like state) occurring after a previous DPT dose. *Action*: Discontinue the pertussis component; subsequent doses should be given as the **DT vaccine** (Diphtheria-Tetanus).
*   **Relative Contraindications / Precautions**: 
    *   Progressive neurological disease.
    *   Unstable central nervous system (CNS) disorder or recurrent, uncontrolled seizure disorder until the condition is stabilized.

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
