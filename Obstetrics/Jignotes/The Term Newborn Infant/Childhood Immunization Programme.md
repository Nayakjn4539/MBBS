---
status: pending
tags: []
subject: Obstetrics
topic: The Term Newborn Infant
up: 226
---

# Childhood Immunization Programme

The Childhood Immunization Programme is essential for protecting the newborn infant and young children from severe infectious diseases. The schedule provides a structured timeline for administering various vaccines starting immediately after birth.

#### Immunization at Birth
The administration of vaccines typically begins before the mother and the newborn baby are discharged from the hospital. The immediate postnatal period is a critical window for establishing baseline immunity.

*   **[[BCG vaccine]]** (Bacillus Calmette Guerin): Administered to prevent severe forms of childhood tuberculosis.
*   **OPV0** ([[Poliomyelitis|Oral Polio Vaccine]]): The zero dose of the polio vaccine is given at birth.
*   **[[Hepatitis B vaccine]]** (Hep B1): The first dose of the hepatitis B series.

**Management of Infants Born to HBsAg-Positive Mothers:**
If a newborn is delivered to an HBsAg positive mother, targeted immediate care is required to prevent vertical transmission:
*   The baby must receive hepatitis B immunoglobulin (0.5 ml intramuscularly) within 12 hours after birth.
*   Simultaneously, the first dose of the hepatitis B recombinant vaccine is administered.
*   Subsequent doses of the Hepatitis B vaccine are then given at 1 month and 6 months of age.

> **Mnemonic for Birth Vaccines:**
> Remember **BOH** for the vaccines given at birth:
> **B** – BCG vaccine
> **O** – Oral Polio Vaccine (OPV0)
> **H** – Hepatitis B vaccine (Hep B1)

#### Recommended Vaccine Schedule (IAP Guidelines)
The following schedule is based on the recommendations by the Indian Academy of Paediatrics (IAP - 2012) for the progressive immunization of infants and children.

| Age | Vaccines Administered |
| :--- | :--- |
| **At Birth** | BCG vaccine, OPV0, Hep B1 |
| **6 weeks** | DTwP1/DTaP1, IPV1, Hib1, Hep B2, RV1, PCV1 |
| **10 weeks** | DTwP2/DTaP2, IPV2, Hib2, RV2, PCV2 |
| **14 weeks** | DTwP3/DTaP3, IPV3, Hib3, RV3, PCV3 |
| **6 months** | OPV1, Hep B3 |
| **9 months** | OPV2, Measles vaccine |
| **12 Months** | Hep A1 |
| **15 Months** | MMR1, [[Varicella vaccine]] 1, PCV booster |
| **16-18 Months** | DTwP B1/DTaP B1, IPV B1, Hib B1 |

> [!warning] Diagram Alert
> immunization schedule flowchart mapping the chronological age of the infant to the respective required vaccines

#### Understanding Vaccine Terminology
To effectively counsel parents and understand the [[immunization schedule]], the following abbreviations refer to specific vaccine formulations:
*   **BCG**: Bacillus Calmette Guerin (Tuberculosis)
*   **Hep B**: Hepatitis B
*   **DTaP**: Diphtheria, Tetanus, Acellular Pertussis (causes fewer systemic side effects compared to whole-cell)
*   **DTwP**: Diphtheria, Tetanus, Whole-cell Pertussis
*   **[[Childhood Immunization Programme|Hib]]**: Haemophilus influenzae type B
*   **MMR**: Measles, Mumps, Rubella
*   **[[OPV]]**: Oral Polio Vaccine (Live attenuated)
*   **IPV**: Inactivated Polio Vaccine (Injectable)
*   **RV**: Rotavirus
*   **PCV**: Pneumococcal Conjugate Vaccine
*   **Hep A**: Hepatitis A

#### Parental Counseling and Postnatal Care
*   **Education**: Parents must be thoroughly counseled regarding the importance of the immunization schedule before discharge.
*   **Documentation**: The exact dates and administered doses must be recorded in the infant's antenatal case record and pediatric health card.
*   **Adverse Effects**: Parents should be educated on mild, expected side effects (such as low-grade fever or local injection site pain) and when to seek immediate medical attention.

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
