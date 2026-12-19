---
status: pending
tags: []
subject: Pediatrics
topic: Immunization
up: 161
---

# Indian Academy of paediatrics schedule

### Indian Academy of Pediatrics (IAP) Immunization Schedule

> [!warning] Diagram Alert
> Flowchart summarizing the complete IAP Immunization Schedule categorized by age groups from birth through 18 years

The Indian Academy of Pediatrics (IAP) provides a comprehensive [[immunization schedule]] that outlines the recommended vaccines for children from birth through adolescence. The schedule is designed to optimize herd immunity and protect children against a variety of vaccine-preventable diseases.

#### Primary Series: Birth to 14 Weeks

During the first few months of life, infants receive the primary series of vaccines to build early immunological memory.

| Age | Vaccines | Clinical Comments & Recommendations |
| :--- | :--- | :--- |
| **Birth** | [[BCG vaccine\|BCG]], OPV-0, Hepatitis B1 | [[Hepatitis B vaccine]] must be administered within 24 hours after birth. 4 doses of [[Hepatitis B]] are permissible if administered as a combination vaccine. |
| **6 weeks** | DTwP1 or DTaP1 + Hepatitis B2 + Hib1 + IPV1, Rotavirus 1, PCV1 | Bivalent OPV can be used if [[Childhood Immunization Programme\|IPV]] is not available. For [[Rotavirus vaccine]], RV1-2 doses (10–14 weeks) can be used. |
| **10 weeks** | DTwP2 + IPV2 + Hib2, Hepatitis B3, Rotavirus 2, PCV | Ensures boosting of the primary immune response. |
| **14 weeks** | DTwP3 + IPV3 + Hib3, Hepatitis B4, Rotavirus 3, PCV3 | Completes the standard primary infant series. |

> **Mnemonic for 6, 10, and 14 weeks vaccines:** 
> **"DR. PHIP"** 
> **D** = [[Childhood Immunization Programme|DPT]] (DTwP/DTaP)
> **R** = Rotavirus vaccine
> **P** = PCV (Pneumococcal conjugate vaccine)
> **H** = Hib & Hepatitis B
> **I** = IPV (Inactivated Poliovirus Vaccine)
> **P** = [[Poliomyelitis|Polio]] ([[OPV]])

#### Infants and Toddlers: 6 Months to 12 Months

| Age | Vaccines | Clinical Comments & Recommendations |
| :--- | :--- | :--- |
| **6 months** | TCV (Typhoid conjugate vaccine) | Administered as a single dose. Can also be given at 9 months alongside the MMR vaccine. |
| **6 months to 5 years** | [[Influenza vaccine]] | Should be administered annually. |
| **9 months** | MMR1 / MR vaccine | Given as part of the MR campaign vaccination irrespective of previous immunization status. |
| **1 year** | Hepatitis A1 | Single dose if a live-attenuated vaccine is used. If a killed vaccine is used, 2 doses are better. |

#### Early Childhood Boosters: 15 Months to 18 Months

This phase focuses on early booster doses to sustain long-term efficacy.

| Age | Vaccines | Clinical Comments & Recommendations |
| :--- | :--- | :--- |
| **15 months** | MMR2, Varicella 1, PCV booster | Provides vital boosters for [[measles]], [[mumps]], [[rubella]], and pneumococcal disease. |
| **16–18 months** | DTwP-B1 / DTaP-B1, IPV-B1, Hib-B1 | DTwP is preferably recommended over DTaP due to superior long-term immunogenicity. |
| **18 months** | Hepatitis A2 | Only required if a killed Hepatitis A vaccine was utilized for the first dose. |

#### Preschool Boosters: 4 to 6 Years

| Age | Vaccines | Clinical Comments & Recommendations |
| :--- | :--- | :--- |
| **4–6 years** | DTwP-B2 / DTaP-B2, Varicella 2, MMR3 / MMRV | MMRV vaccine (combining MMR and [[HSV Infection\|Varicella]]) can be used for these 2nd doses. |
| **4–6 years** | [[Typhoid vaccine]] | Indicated if the VI polysaccharide vaccine is being used. |

#### Adolescent Immunization: 9 to 18 Years

Adolescent immunization is critical to boost waning immunity and protect against specific diseases like [[Carcinoma of Cervix|cervical cancer]] and hepatitis B.

| Age | Vaccines | Clinical Comments & Recommendations |
| :--- | :--- | :--- |
| **9–14 years** | Tdap / Td, HPV 1 and HPV 2 | Tdap is preferred. Td vaccine is recommended every 10 years. [[HPV vaccine]] requires 2 doses administered 6 months apart. |
| **15–18 years** | Td, HPV 1, HPV 2, and HPV 3 | If HPV vaccination is initiated >15 years of age, 3 doses are required at 0, 1, and 6 months. |

#### Immunization in High-Risk Groups and Special Circumstances

*   **[[Meningococcal vaccine]]:** Recommended for high-risk children. Administered between 9 months to 23 months (2 doses given 3 months apart) or from 2 years to 55 years (single dose).
*   **[[Japanese encephalitis b vaccine#Japanese Encephalitis Vaccine|Japanese Encephalitis vaccine]] ([[JE vaccine]]):** Indicated strictly for individuals living in endemic areas.
*   **[[Rabies vaccine]]:** Indicated as [[Rabies#Pre-Exposure Prophylaxis|pre-exposure prophylaxis]] for children exposed to pets at home or facing high-risk exposure.
*   **[[Yellow fever vaccine]]:** 1 dose required 10 days before travel to the African continent or other endemic countries.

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
