---
status: pending
tags: []
subject: Pediatrics
topic: Immunization
up: 168
---

# Pneumococcal Vaccine

### Organism and Disease Burden

`Pneumococcal vaccine is administered to protect against infections caused by `Streptococcus pneumoniae (`Pneumococcus).

**Disease Spectrum**
The clinical manifestations of [[pneumococcal infections]] are broadly divided into two categories:

- **Noninvasive diseases**: [[Acute otitis media]] and `Sinusitis.
- **Invasive pneumococcal disease (IPD)**: [[Acute Bacterial Meningitis|Meningitis]], [[Pneumonia]], `Bacteremia, `Empyema, and Deep abscess.

**Epidemiology and Mortality**

- `Pneumonia` caused by this organism has a 40–50% mortality rate and often leads to restrictive lung disease.
- `Meningitis` accounts for 50,000–75,000 cases per year, carrying a 40–59% mortality rate, and leaves 25–50% of survivors with sequelae such as [[Somatotropes|intellectual disability]], seizure disorder, and [[blindness]].
- Pneumococcal sepsis has a mortality rate of 20%.
- The most common isolated serotypes in India are 1, 6, 19, and 5.

> **Mnemonic:** To remember the manifestations of Invasive pneumococcal disease, use the mnemonic **M**y **P**oor **B**edridden **E**maciated **D**ad: **M**eningitis, **P**neumonia, **B**acteremia, **E**mpyema, **D**eep abscess.

### Types of Pneumococcal Vaccines

There are two major categories of vaccines available: Pneumococcal polysaccharide vaccine (PPV) and `Pneumococcal conjugate vaccine (PCV).

#### 1. Pneumococcal Polysaccharide Vaccine (PPV23)

- **Composition**: A 23-valent vaccine containing 25 mcg of each serotype per dose.
- **Dose and Route**: 0.5 mL administered via `intramuscular injection (IM) or `subcutaneous injection (SC).
- **Indications**: High-risk children >2 years of age, including those with `asplenia, chronic [[central nervous system diseases]], chronic respiratory diseases, [[diabetes mellitus]], `cerebrospinal fluid leak, and [[HIV  AIDS|HIV infection]] (immunosuppressed).
- **Schedule**: A single dose for children >2 years. A maximum of 2 doses is allowed, with the second revaccination dose given >5 years after the first dose in high-risk patients.
- **Limitations**:
  - Not effective in children <2 years of age (the most vulnerable group) due to the immaturity of marginal zones.
  - Administering more than 2 doses can cause hyporesponsiveness.
  - It does not reduce mucosal Streptococcus pneumoniae carriage, making it less effective against [[otitis media]].
  - Provides only 60% protection against `Invasive pneumococcal disease`.

#### 2. Pneumococcal Conjugate Vaccine (PCV)

PCV acts as a `subunit vaccine conjugated to a carrier protein, allowing it to stimulate T-cell dependent immune responses.

- **Advantages over PPV23**: Induces prolonged and strong immunological responses with boosting upon subsequent vaccination, can be administered to children <2 years of age, and induces local [[B Cells#Mucosal Immunity|mucosal immunity]] which significantly decreases the `nasopharyngeal carriage of various serotypes.
- **Dose and Route**: 0.5 mL via IM or SC route.
- **Efficacy**: Achieves 97% overall efficacy against IPD, 78% `herd immunity, and reduces carriage by 50%.

**Table: Comparison of Available PCVs in India**
| Feature | PCV13 | PCV10 |
| :--- | :--- | :--- |
| **Brand Name** | Prevenar | Synflorix |
| **Serotypes Included** | 13 serotypes (contains 3, 6A, and 19A additionally compared to PCV10) | 10 serotypes |
| **Antigen Dose** | 2 mg of each serotype | 1, 5, 6B: 1 mg; 4, 18C, 19F: 3 mg/dose |
| **Conjugation Carrier** | `Diphtheria toxoid protein carrier | `Haemophilus influenzae B |
| **IPD Coverage** | 70–74% worldwide (2-8% specific benefit over PCV10) | 74–80% worldwide |
| **Licensed in adults >50 yrs** | Yes | No |
| **Cost** | Higher | Less, cost-effective |

### Immunization Schedules

**National Immunization Schedule (NIS)**

- **Primary Doses**: Fractional [[Poliomyelitis vaccine\|Inactivated Polio Vaccine]] (fIPV) and [[Childhood Immunization Programme|PCV]] are given concurrently with Pentavalent and [[Rotavirus vaccine]] at 6 weeks and 14 weeks of age.
- **Booster**: A PCV booster is administered at 9–12 months alongside `Measles-rubella vaccine.

**Indian Academy of Pediatrics (IAP) Schedule**

- **Primary Series**: 3 doses given at 6, 10, and 14 weeks of age.
- **Booster**: 1 booster dose given at 15 months of age.

**Catch-Up Schedule in Previously Unvaccinated Children (PCV)**
The number of recommended PCV doses decreases as the child's age at the first dose increases:
| Age at 1st Dose | Primary Doses | Booster Dose |
| :--- | :--- | :--- |
| **6 weeks – 6 months** | 3 doses (6–8 weeks apart) | 1 dose at 12–15 months |
| **7 – 11 months** | 2 doses | 1 dose at 12–15 months |
| **1 – 2 years** | 2 doses | Not Applicable |
| **2 – 5 years (Healthy)** | 1 dose | Not Applicable |

> [!warning] Diagram Alert
> flowchart for pneumococcal vaccine administration schedule in high-risk children

**Schedules for High-Risk Children (Combination PCV + PPV23)**
High-risk conditions (e.g., [[Acquired Immunodeficiency Syndrome|immunodeficiency]], `asplenia`) require expanded protection utilizing both vaccines:

- **Children < 2 years**: Standard PCV schedule + 1 dose of PPV23 at 2 years of age (ensure a minimum gap of 2 months between PCV and PPV23) + 1 revaccination dose of PPV23 after 5 years.
- **Children 2–5 years (Incomplete PCV schedule)**: 1 dose of PCV + 1 dose of PPV23 after 2 months + 2nd dose of PPV23 after 5 years.
- **Children 2–5 years (No prior PCV)**: 2 doses of PCV (8 weeks apart) followed by 1 dose of PPV23 after 8 weeks + 1 dose of PPV23 after 5 years.

### Adverse Effects

- **Local Reactions**: Pain and redness occur more frequently with PPV (30%) compared to PCV (10%).
- **Systemic Reactions**: [[Fever]] and `myalgia are noted in <1% of PPV recipients but in up to 15% of PCV recipients. Severe adverse reactions are rare.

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
