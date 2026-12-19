---
status: pending
tags: []
subject: Pediatrics
topic: Introduction To Paediatrics
up: 3
---

# Child Mortality and Morbidity Indicators

### Definitions of Key Mortality Indicators

The measurement of childhood mortality is essential for evaluating the overall health, well-being, and socioeconomic development of a population. The standard indicators are defined as follows:

*   **Under-5 mortality rate (U5MR)**: The number of deaths among children under the age of 5 years per 1,000 live births in a given year. It is considered the most reliable gauge of child well-being and a nation's health system outcome.
*   **Infant mortality rate (IMR)**: The number of deaths of infants under the age of 1 year per 1,000 live births in a given year. 
*   **Neonatal mortality rate (NMR)**: The number of deaths of babies during the first 28 days of life per 1,000 live births.
*   **Early neonatal mortality rate (ENMR)**: The number of deaths of infants under the age of 7 days per 1,000 live births.
*   **Late neonatal mortality rate (LNMR)**: The number of deaths of infants after completing 7 days of age but before 28 days per 1,000 live births.
*   **Perinatal mortality ratio (PNMR)**: The number of perinatal deaths (which includes [[Still births and Neonatal deaths#Stillbirths|stillbirths]] plus early neonatal deaths up to 7 days after birth) per 1,000 live births. It is designated as a ratio rather than a rate because the numerator (which includes stillbirths) is not a strict subset of the denominator (live births).
*   **Stillbirth rate**: Fetal death at a gestational age of $\ge$ 28 weeks or weighing $\ge$ 1000 g before or during birth, per 1,000 total births.

### Current Epidemiological Statistics and Trends

Globally, the child mortality rate has seen significant reductions, falling by over 50% since the 1990s. However, the burden remains disproportionately concentrated in low- and middle-income countries, particularly in sub-Saharan Africa and South Asia. India accounts for nearly one-fifth of the global birth cohort and carries a high absolute burden of child deaths. 

Currently, neonatal deaths account for approximately 46% of all under-5 deaths globally. In India, the proportion is even higher, with neonatal deaths accounting for 63% of under-5 deaths and 71% of infant deaths. 

**Child Mortality Indices in India (Sample Registration System, 2020 Data)**

| Indicator | Rate (per 1,000 live births) |
| :--- | :--- |
| **Under-5 mortality rate (U5MR)** | 32 |
| **Infant mortality rate (IMR)** | 28 |
| **Neonatal mortality rate (NMR)** | 20 |
| **Early neonatal mortality rate (ENMR)** | 15 |
| **Late neonatal mortality rate (LNMR)** | 5 |

### Major Causes of Child Mortality

The causes of childhood mortality vary significantly between the neonatal period and the post-neonatal/under-5 period. In developing nations, infectious diseases and perinatal complications dominate the mortality profile.

> [!warning] Diagram Alert
> Pie chart illustrating the percentage distribution of causes of under-5 mortality, highlighting prematurity, neonatal infections, birth asphyxia, pneumonia, and diarrheal diseases

#### Causes of Under-5 Mortality (India)
1.  **Prematurity**: 27% (Leading single cause)
2.  **Neonatal infections / [[Hospital Infection Control|Sepsis]]**: 13%
3.  **Birth asphyxia**: 11%
4.  **[[Pneumonia]] / Acute respiratory infections**: 11%
5.  **Diarrheal diseases**: 9%
6.  **[[Congenital anomalies]] / Birth defects**: 9%
7.  **Injuries**: 3%

> **Mnemonic for Causes of Under-5 Mortality:**
> **P**lease **N**ever **A**llow **P**ediatric **D**eaths **C**ontinue **I**ndefinitely
> **P**rematurity, **N**eonatal infections, **A**sphyxia, **P**neumonia, **D**iarrhea, **C**ongenital anomalies, **I**njuries.

#### Causes of Neonatal Mortality
The majority of neonatal deaths happen within the first week of life (early neonatal period), with nearly 40% occurring in the first 24 hours. The primary triad of neonatal mortality includes:
*   **Preterm birth complications** (44% of neonatal deaths)
*   **Bacterial infections** (including [[neonatal sepsis]], meningitis, and neonatal pneumonia) (20%)
*   **Intrapartum-related complications** (chiefly birth asphyxia and birth trauma) (19%)

### Determinants of Child Mortality and Morbidity

Childhood morbidity and mortality are rarely isolated events; they are the end result of overlapping clinical, social, and environmental factors.

*   **[[Undernutrition]]**: The most critical underlying intermediate risk factor. It is associated with up to 45% of all under-5 deaths. [[Integrated Child Development Services|Malnutrition]] creates a vicious cycle of mucosal damage, lowered immunity, and increased susceptibility to severe infections like pneumonia and diarrhea. 
*   **Low birth weight (LBW)**: Neonates born weighing less than 2,500 g comprise about one-third of the neonatal population in developing regions but account for three-fourths of neonatal deaths. LBW stems from either prematurity or intrauterine growth restriction (IUGR).
*   **Socioeconomic Factors**: Poverty, illiteracy (especially maternal education), rural habitat, and harmful cultural practices heavily influence child survival. 
*   **Environmental Factors**: Lack of access to clean water, poor sanitation, and indoor air pollution drastically increase the incidence of diarrheal diseases and respiratory tract infections.
*   **Maternal Health**: Maternal [[Definition and Classification of Anemia|anemia]], pregnancy-induced hypertension, inadequate [[antenatal care]], and adolescent pregnancies closely correlate with high infant and neonatal mortality.

### Interventions and National Health Targets

Child health is heavily reliant on preventive interventions across the continuum of care (prenatal, intrapartum, postnatal, and childhood). 

**Key High-Impact Interventions**:
*   **Prenatal/Intrapartum**: Tetanus toxoid vaccination, antenatal steroids for premature labor, skilled birth attendance, and neonatal resuscitation (e.g., *Helping Babies Breathe* initiative).
*   **Postnatal**: Early initiation and exclusive breastfeeding, [[kangaroo mother care]] for LBW infants, and strict thermal protection to prevent [[hypothermia]].
*   **Childhood**: The [[Universal Immunization Program and NIS|Universal Immunization Program]] (UIP), Integrated Management of Neonatal and Childhood Illness (IMNCI), [[Common homemade oral rehydration solution|oral rehydration solution]] (ORS) and zinc for diarrhea, and prompt antibiotic therapy for pneumonia.

**National Health Policy (2017) Targets for India**:
*   Reduce the **Under-5 mortality rate (U5MR)** to 23 per 1,000 live births by the year 2025.
*   Reduce the **Neonatal mortality rate (NMR)** to 16 per 1,000 live births by the year 2025.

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
