---
status: pending
tags: []
subject: Microbiology
topic: Ssti
up: 584
---

# Rubella

### Rubella (German Measles)

Rubella is a mild, highly contagious viral infection that presents primarily with dermatological and systemic manifestations. While typically benign in children and adults, it is highly teratogenic and poses a severe threat to a developing fetus.

#### Virology and Classification
*   **Family:** Togaviridae.
*   **Genus:** Rubivirus (it is the sole member of this genus).
*   **Genome:** Positive-strand RNA virus, single-stranded, enveloped, and icosahedral.

#### Transmission
*   **Primary Route:** Spread directly from person to person via contact with respiratory secretions and respiratory droplets.
*   **Vertical Transmission:** Transplacental spread from an infected mother to the fetus, particularly dangerous during the first trimester of pregnancy.

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of Rubella, starting from inhalation of respiratory droplets -> replication in nasopharynx/lymph nodes -> viremia -> placental crossing -> fetal infection.

#### Clinical Manifestations

**1. Postnatal Rubella (Childhood/Adult Infection)**
Infection in children and adults is often subclinical or presents as a very mild clinical syndrome. 
*   **Prodrome:** Mild fever and malaise.
*   **Enanthem (Mucosal Rash):** Presence of Forchheimer spots, which are pinpoint petechial lesions located on the soft palate.
*   **Exanthem (Skin Rash):** Characterized by a generalized maculopapular rash.
*   **Lymph node involvement:** Prominent occipital lymphadenopathy is a classic hallmark of the disease.

**2. Congenital Rubella Syndrome (CRS)**
If a pregnant woman is infected with the [[Rubella virus]] during the first trimester, it can cause devastating teratogenic effects leading to [[congenital rubella syndrome]]. 

*Mnemonic to remember the classic triad of CRS:* **"Rubella's 3 C's"** 
*   **C**ataracts (Abnormal vision)
*   **C**ardiac abnormalities (specifically [[Patent ductus arteriosus]] or PDA)
*   **C**ochlear defects ([[Sensorineural hearing loss]] or SNHL)

#### Laboratory Diagnosis
Because the clinical symptoms are often mild and can mimic other viral exanthems, laboratory confirmation is essential.
*   **Serology:** Diagnosis is primarily established by demonstrating the presence of antirubella antibodies. 
*   **Specific Test:** Ab-ELISA (Enzyme-Linked Immunosorbent Assay for antibody detection) is the most reliable method to confirm immunity or acute infection.

#### Prevention and Vaccination

Prevention of primary infection through immunization is critical, primarily to protect women of childbearing age and eliminate the risk of congenital rubella syndrome.

| Vaccine Characteristic | Description |
| :--- | :--- |
| **Vaccine Type** | [[Combined Vaccines\|Live attenuated vaccine]]. |
| **Viral Strain Used** | RA-27/3 strain. |
| **Formulation** | Usually administered as a combined MMR vaccine (Measles, Mumps, and Rubella). |
| **Schedule** | First dose at 12 to 18 months; second dose at 4 to 6 years of age. |
| **Contraindications** | Strictly contraindicated in pregnancy due to the theoretical risk of teratogenicity from the live virus. |
| **Precautions** | Women must avoid pregnancy for at least 4 weeks (28 days) following vaccination. |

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
