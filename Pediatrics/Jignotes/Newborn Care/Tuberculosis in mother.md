---
status: pending
tags: []
subject: Pediatrics
topic: Newborn Care
up: 153
---

# Tuberculosis in mother

### Infant Born to a Mother with Tuberculosis

When a neonate is born to a mother diagnosed with [[Tuberculosis]] (TB) during pregnancy or the peripartum period, careful evaluation is mandatory to rule out Congenital tuberculosis and to prevent postnatal transmission. The management depends on the mother's treatment status, infectivity, and the clinical condition of the neonate.

#### Routes of Transmission
Transmission of [[Mycobacterium tuberculosis]] from an infected mother to the fetus or neonate can occur via three primary routes:
*   **Transplacental (Hematogenous) spread**: The bacilli cross the placenta through the umbilical vein. This classically results in a primary complex in the fetal liver or abdomen, with involvement of the porta hepatis lymph nodes.
*   **Inhalation or Ingestion of infected amniotic fluid**: Aspiration of infected fluid during delivery or in utero leads to primary respiratory or gastrointestinal infection.
*   **Postnatal exposure**: Inhalation of infected respiratory droplets from a mother or household contact with active, sputum-positive [[Tuberculosis#Pulmonary Tuberculosis|Pulmonary tuberculosis]].

#### Clinical Features of Congenital Tuberculosis
Neonates with Congenital tuberculosis may be asymptomatic at birth but typically develop signs of illness within the first few weeks of life. The clinical presentation is often nonspecific and can mimic [[Neonatal sepsis]] or other [[Congenital infections]] (TORCH).

**Major Clinical Signs and Symptoms:**
*   **Respiratory**: Respiratory distress, tachypnea, apnea, and acute pneumonia.
*   **Gastrointestinal/Systemic**: Hepatosplenomegaly (very common due to primary hepatic focus), poor feeding, failure to thrive, and poor weight gain.
*   **Reticuloendothelial**: Generalized Lymphadenopathy.
*   **Neurological**: Occasional progression to [[Tuberculous meningitis]], which may present with lethargy, irritability, or seizures.
*   **General**: Unexplained [[Fever]] or temperature instability.

**Mnemonic to remember signs of Congenital TB:** 
**FRESH**
*   **F**ever
*   **R**espiratory distress
*   **E**nlarged liver and spleen (Hepatosplenomegaly)
*   **S**low weight gain / poor feeding
*   **H**ypertrophied lymph nodes (Lymphadenopathy)

> [!warning] Diagram Alert
> flowchart for the clinical assessment and management protocol of a neonate born to a mother with active tuberculosis

#### Evaluation of the Neonate
*All* infants born to mothers who had TB during pregnancy (whether currently receiving Anti-tubercular therapy, noncompliant, or completed treatment before delivery) require a thorough assessment:
1.  **Detailed Clinical Examination**: Specifically looking for the FRESH signs mentioned above.
2.  **Diagnostic Workup (if symptomatic)**: 
    *   Chest X-ray to evaluate for pulmonary infiltrates or miliary pattern.
    *   Gastric aspirate or endotracheal secretions for Acid-Fast Bacilli (AFB) smear, culture, and [[Molecular Diagnostics|Polymerase chain reaction]] (PCR) testing like GeneXpert.
    *   [[Lumbar puncture]] for [[Haemophilus Influenzae Meningitis#Cerebrospinal Fluid Analysis|Cerebrospinal fluid analysis]] if CNS involvement is suspected.
    *   [[Ultrasonography]] of the abdomen to check for hepatic granulomas or enlarged porta hepatis nodes.

#### Management Protocol

**1. Symptomatic Neonate (Active Congenital TB Confirmed or Highly Suspected):**
*   Initiate full Anti-tubercular therapy (ATT) immediately following national or WHO pediatric TB guidelines.
*   Typically includes an intensive phase of [[Isoniazid]], [[Rifampicin]], [[Pyrazinamide]], and [[Ethambutol]], followed by a continuation phase.

**2. Asymptomatic Neonate (Active TB Ruled Out):**
*   **Chemoprophylaxis**: Initiate TB Preventive Treatment using Isoniazid at a dose of 10 mg/kg/day for 6 months.
*   **Follow-up**: Close monitoring of the infant's growth and clinical status. If the infant becomes symptomatic at any point, full diagnostic workup and treatment for active TB should be instituted.

#### Breastfeeding and Mother-Baby Separation
The general rule is to **promote and continue breastfeeding** while ensuring adequate maternal and infant treatment.

*   **Breastfeeding**: 
    *   The mother should be encouraged to continue Breastfeeding. 
    *   First-line ATT drugs cross into breast milk in minimal amounts that are not toxic to the infant and do not replace the need for infant prophylaxis/treatment.
    *   The mother should practice respiratory hygiene (e.g., wearing a surgical mask) while feeding or caring for the infant if she is still considered infectious.
*   **Criteria for Separation**:
    Routine separation is *not* recommended. Mother and baby should only be separated under the following strict conditions:
    1.  The mother is severely ill and medically unstable to care for the infant.
    2.  The mother is highly noncompliant with her Anti-tubercular therapy.
    3.  The mother is persistently sputum-positive despite treatment.
    4.  The mother is infected with Multidrug-resistant TB ([[National Tuberculosis Elimination Program\|MDR-TB]]) or Extensively drug-resistant TB ([[National Tuberculosis Elimination Program|XDR-TB]]).

#### Immunization
*   **[[BCG Vaccine]]**: Guidelines state that the Bacillus Calmette-Guérin vaccine can be administered to the neonate even if the infant is receiving Isoniazid prophylaxis. It is crucial to monitor the infant for any adverse local or systemic reactions.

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
