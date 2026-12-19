---
status: pending
tags: []
subject: Pediatrics
topic: Infections And Infestations
up: 242
---

# Congenital Rubella

### Etiology and Pathogenesis
[[Congenital Rubella Syndrome]] (CRS) is caused by the [[Rubella virus]], a human-specific RNA virus belonging to the Togaviridae family. The infection is primarily transmitted via droplet infection from an infected individual to a susceptible pregnant woman, followed by hematogenous transplacental spread to the developing fetus.

### Risk and Timing of Infection
The severity of fetal damage is inversely proportional to the gestational age at the time of maternal infection:
*   **First Trimester (<12 weeks)**: Carries the highest risk of transmission (up to 90%) and results in the most devastating teratogenic effects and multiple congenital anomalies.
*   **16 to 20 Weeks**: The risk of transmission and severe multi-organ defects decreases, but isolated [[sensorineural hearing loss]] remains a significant possibility.
*   **>20 Weeks**: There is little to no risk of teratogenic effects to the fetus.

### Clinical Manifestations
The manifestations of Congenital Rubella Syndrome are widespread and affect multiple organ systems. 

**Mnemonic for the Classic Triad of CRS:**
Remember **C-H-D** 
*   **C**ataracts (and other eye anomalies)
*   **H**eart defects
*   **D**eafness (Sensorineural)

#### The Classic Triad
1.  **Sensorineural hearing loss**: This is the most common single defect and may be the only manifestation if infection occurs later in the second trimester.
2.  **Ocular Abnormalities**: Patients typically present with nuclear cataracts, microphthalmia, [[glaucoma]], and a characteristic "salt and pepper" retinopathy that can mimic pseudoretinitis pigmentosa.
3.  **[[Congenital heart disease]] (CHD)**: The most frequently encountered defects are [[patent ductus arteriosus]] (PDA) and pulmonary artery stenosis.

#### Systemic Features
| System | Clinical Findings |
| :--- | :--- |
| **General** | Intrauterine growth retardation (IUGR) |
| **Central Nervous System** | [[Acute Bacterial Meningitis\|Meningoencephalitis]], [[Congenital Toxoplasmosis\|microcephaly]], mental retardation, [[Lower Motor Neurons\|hypotonia]], and spasticity |
| **Dermatological** | Thrombocytopenic purpura presenting classically as a **blueberry muffin rash** |
| **Hepatic & Gastrointestinal** | Hepatitis, [[Chronic Liver Disease\|hepatosplenomegaly]], and prolonged neonatal [[jaundice]] |
| **Hematological** | [[Definition and Classification of Anemia\|Anemia]] and [[Drug Induced Thrombocytopenia\|thrombocytopenia]] |
| **Endocrine** | Late-onset [[diabetes mellitus]] and thyroid dysfunction |
| **Respiratory** | Interstitial pneumonitis or congenital pneumonia |

### Diagnosis
#### Antenatal Diagnosis
*   **Maternal Screening**: A high index of suspicion is required if a pregnant female develops fever, maculopapular rash, and posterior cervical lymphadenopathy. Maternal infection is confirmed by a fourfold rise in specific IgG antibodies over 2 weeks or positive IgM antibodies. 
*   **Fetal Testing**: Diagnosis can be established via [[Recombinant DNA technology and polymerase chain reaction|polymerase chain reaction]] (PCR) of the amniotic fluid (preferred method), detection of specific IgM through percutaneous umbilical blood sampling (PUBS), or specific antigen detection via chorionic villus sampling (CVS).

#### Postnatal Diagnosis
*   **Serology**: Detection of rubella-specific IgM antibodies in neonatal or cord blood is diagnostic. Alternatively, the persistence of rubella-specific IgG antibodies over time (failure of the expected decline of transplacentally acquired maternal IgG) confirms congenital infection.
*   **Viral Isolation**: The Rubella virus can be isolated from the oropharynx, nasopharynx, or urine. 
*   *Note on Infectivity*: Infants with CRS act as reservoirs and can shed the virus in their urine and respiratory secretions for up to 1 year or more, posing a severe transmission risk to susceptible individuals.

> [!warning] Diagram Alert
> Flowchart detailing the diagnostic workup for a neonate suspected of Congenital Rubella Syndrome, including the optimal timing for serological tests, viral cultures, and PCR based assays

### Management and Treatment
*   **Specific Therapy**: There is no specific antiviral treatment or cure for Congenital Rubella Syndrome.
*   **Pregnancy Management**: If primary maternal infection is diagnosed within the first 5 months of pregnancy, the parents should be extensively counseled regarding the high risk of severe fetal anomalies and termination options.
*   **Postnatal Care**: Management is primarily supportive and multidisciplinary:
    *   Surgical intervention is indicated for correctable anomalies like congenital heart disease and cataracts.
    *   Early audiological and ophthalmological interventions (e.g., hearing aids, specialized schooling) are crucial to maximize developmental potential.
    *   Strict contact isolation is required for infected infants to prevent the spread of the virus to healthcare workers and other patients.

### Prevention
*   **Immunization**: Universal administration of live-attenuated virus vaccines (MMR vaccine or MR vaccine) to all children older than 1 year is the most effective preventive strategy.
*   **Antenatal Care**: All pregnant women must be screened for rubella immunity (IgG positive). Women who are IgG negative must strictly avoid exposure to individuals with suspected rubella.
*   **Postpartum Vaccination**: Susceptible (non-immune) mothers should be immunized immediately in the postpartum period. *Note: Pregnancy must be strictly avoided for 3 months following vaccination due to the theoretical risk of vaccine-induced CRS*.

### Prognosis
While structural defects like patent ductus arteriosus and cataracts can be surgically corrected, the overall prognosis remains highly unfavorable. The neurological damage, including mental retardation and sensorineural hearing loss, is permanent, and patients may experience ongoing disease progression even after birth.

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
