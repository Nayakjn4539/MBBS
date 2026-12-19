---
status: pending
tags: []
subject: Microbiology
topic: Miscellaneous
up: 625
---

# Congenital Rubella Syndrome

### Congenital Rubella Syndrome (CRS)

#### 1. Etiology and Microbiology
*   **Causative Agent:** [[Rubella virus]]
*   **Family & Genus:** Togaviridae family, genus Rubivirus.
*   **Viral Structure:** It is a single-stranded positive-sense RNA virus (+ssRNA). It possesses an icosahedral capsid and is an enveloped virus.
*   **Common Name:** Infection by this agent is commonly known as German measles.

#### 2. Pathogenesis and Transmission
*   **Mode of Transmission:** The virus is primarily transmitted via respiratory secretions and respiratory droplets from an infected individual.
*   **Pathogenesis in Pregnancy:** Following inhalation, the virus replicates and causes maternal viremia. If a non-immune pregnant woman is infected, the virus crosses the placenta (transplacental transmission), leading to severe damage to the developing fetus.
*   **High-Risk Period:** The risk of severe congenital malformations is highest when maternal infection occurs during the **first trimester** of pregnancy.

#### 3. Clinical Manifestations
The clinical presentation differs significantly depending on whether the infection is acquired postnatally (maternal) or congenitally (fetal).

**Maternal Infection (German measles)**
*   Often a mild clinical syndrome; many cases are completely subclinical.
*   **Classic Signs:**
    *   Generalized maculopapular rash.
    *   Prominent occipital lymphadenopathy.
    *   **Forchheimer spots:** Petechial lesions characteristically seen on the soft palate.

**Fetal Infection (Congenital Rubella Syndrome)**
The classic clinical presentation in an affected neonate consists of a specific triad of developmental anomalies.

> **Mnemonic for CRS Triad:** Think of the **CDC**
> *   **C**ataracts
> *   **D**eafness
> *   **C**ardiac defects

*   **Ocular Defects:** Cataracts are the most common ocular abnormality. 
*   **Auditory Defects:** [[Sensorineural hearing loss]] (SNHL).
*   **Cardiac Abnormalities:** The most characteristic heart defect is [[patent ductus arteriosus]] (PDA).

> [!warning] Diagram Alert
> visual representation of the classic triad of congenital rubella syndrome showing cataracts in the eye, a heart with patent ductus arteriosus, and the inner ear indicating deafness

#### 4. Comparison of Postnatal vs. Congenital Infection

| Feature | Postnatal/Maternal Rubella | Congenital Rubella Syndrome |
| :--- | :--- | :--- |
| **Nature of Illness** | Mild, often unnoticed | Severe, systemic developmental defects |
| **Hallmark Signs** | Maculopapular rash, occipital lymphadenopathy, Forchheimer spots | Cataracts, sensorineural hearing loss, cardiac abnormalities |
| **Prognosis** | Self-limiting with full recovery | Permanent lifelong congenital disabilities |

#### 5. Laboratory Diagnosis
*   **Serology:** Demonstration of anti-rubella IgM antibodies via [[enzyme-linked immunosorbent assay]] (ELISA) in the neonate's blood confirms acute or congenital infection.
*   **Maternal Screening:** Checking for rubella IgG antibodies is routinely done to determine the immune status of women of childbearing age. A fourfold rise in antibody titers between acute and convalescent sera can also indicate recent maternal infection.
*   **Molecular Detection:** [[Molecular Diagnostics|Polymerase chain reaction]] (PCR) can be utilized to detect viral RNA in clinical specimens.

#### 6. Prevention and Vaccination
Because there is no specific antiviral therapy for rubella, prevention through vaccination is the absolute mainstay of management.

*   **Vaccine Type:** [[Combined Vaccines\|Live attenuated vaccine]] usually administered as part of the MMR vaccine (Measles, Mumps, Rubella).
*   **Specific Strain:** The rubella component utilizes the RA-27/3 strain.
*   **Important Contraindications and Precautions:**
    1.  **Pregnancy:** The vaccine is **strictly contraindicated** in pregnant women due to the theoretical risk of teratogenicity from the live virus. 
    2.  **Conception Avoidance:** Women must be counseled to avoid pregnancy for at least **4 weeks (28 days)** following vaccination.
    3.  **Infants < 1 Year:** Vaccination is not recommended for infants below 1 year of age due to potential interference from persisting circulating maternal antibodies.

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
