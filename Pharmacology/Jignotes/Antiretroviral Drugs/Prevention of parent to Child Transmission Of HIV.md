---
status: pending
tags: []
subject: Pharmacology
topic: Antiretroviral Drugs
up: 1158
---

# Prevention of parent to Child Transmission Of HIV

### Prevention of Parent to Child Transmission of HIV (PPTCT)

The prevention of vertical transmission of [[human immunodeficiency virus]] (HIV) from an infected mother to her child involves a comprehensive approach spanning pregnancy, labour, delivery, and the postpartum period. 

> [!warning] Diagram Alert
> flowchart showing the step-by-step management of pregnant women with hiv from antenatal screening to infant prophylaxis and feeding choices

#### 1. Maternal Antiretroviral Therapy (ART)
The cornerstone of PPTCT is maximizing viral suppression in the mother. 
*   **Initiation:** All pregnant and lactating women diagnosed with [[HIV  AIDS\|HIV infection]] must be initiated on lifelong Antiretroviral Therapy (Antiretroviral Drugs) regardless of their [[Antiretroviral Drugs\|CD4 count]], WHO clinical stage, or age.
*   **Preferred Regimens:** A standard first-line regimen often utilized to protect the offspring includes the combination of [[Tenofovir]], [[Lamivudine]], and [[Efavirenz]]. 
*   **Mechanism of Protection:** The use of concomitant maternal ART decreases the maternal viral load and crosses the placenta to provide effective [[Rabies#Pre-Exposure Prophylaxis|pre-exposure prophylaxis]] to the infant, preventing replication of any transmitted virions during pregnancy, delivery, and breastfeeding.
*   **Historical Context:** Previously, single-dose Nevirapine was widely used to prevent mother-to-child transmission, but this practice is declining as more pregnant women are placed on highly effective permanent multidrug regimens.

#### 2. Safe Delivery Practices
Obstetrical practices are modified to minimize the infant's exposure to infected maternal blood and cervicovaginal secretions.
*   **Mode of Delivery:** Delivery by elective Caesarean section is strongly advised if the HIV-RNA viral load is > 1000 copies/µL near the time of delivery.
*   **Immediate Neonatal Care:** 
    *   The baby's mouth and nostrils should be wiped as soon as the head is delivered.
    *   Infants must be handled with gloves until all maternal blood and secretions are washed off.
    *   The umbilical cord should be clamped soon after birth, and milking of the cord should be avoided. To avoid blood splattering, the cord should be covered with a gloved hand and gauze before cutting.

#### 3. Infant ARV Prophylaxis
Following delivery, the HIV-exposed infant must receive prophylactic antiretroviral drugs to further reduce transmission risk. The choice and duration depend on the mother's viral load and ART adherence.

| Infant Risk Category | Criteria | Prophylactic Regimen | Duration |
| :--- | :--- | :--- | :--- |
| **Low Risk** | Mother on continuous ART with optimal viral suppression. | Single drug prophylaxis: Syrup Nevirapine. | 6 weeks. |
| **High Risk** | Mother is ART naive, has newly started ART late in pregnancy, or lacks optimal viral suppression. | Dual ARV prophylaxis: Syrup Nevirapine (once daily) + Syrup Zidovudine (twice daily). | 12 weeks. |

*Note: In special circumstances where Syrup Zidovudine or [[Lopinavir]]/[[Ritonavir]] are unavailable for high-risk infants, pediatric [[Zidovudine]]/Lamivudine/Nevirapine (ZLN FDC tablets) can be administered twice daily based on weight bands up to 12 weeks of age.*

#### 4. Infant Feeding Guidelines
*   **Standard Recommendation:** Exclusive breastfeeding for the first 6 months is the recommended feeding strategy for HIV-exposed infants in settings where maternal ART is provided.
*   **Rationale:** Breastfeeding combined with concurrent maternal ARV intervention offers these infants the greatest chance of HIV-free survival while providing essential nutrients and immunological factors to protect against common childhood infections.
*   **Important Precautions:** Mixed feeding must be strictly avoided, as it increases the risk of transmission. Caregivers should receive nutritional counselling and advice on the proper care of the breast and nipples to prevent infections or bleeding.

#### 5. Post-Partum Follow-Up & Diagnosis
*   **Early Infant Diagnosis (EID):** For infants <18 months of age, diagnosis relies on [[Recombinant DNA technology and polymerase chain reaction|Polymerase Chain Reaction]] ([[PCR]]) testing to detect HIV nucleic acid, as maternal HIV antibodies may persist, yielding false positives on standard antibody tests.
*   **Continued Support:** Effective [[HIV  AIDS|PPTCT]] requires ongoing psychosocial support, treatment adherence counselling, and ensuring the mother remains engaged in the ART program.

**Mnemonic to remember the core pillars of PPTCT:**
***P-P-T-C-T***
*   **P**regnancy ART (lifelong multidrug regimen)
*   **P**revent blood exposure at delivery (wipe mouth/nose, clamp cord safely, C-section if VL >1000)
*   **T**reat infant with prophylaxis (Nevirapine ± Zidovudine)
*   **C**hoose exclusive breastfeeding (no mixed feeding)
*   **T**est infant using PCR (Early Infant Diagnosis)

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
