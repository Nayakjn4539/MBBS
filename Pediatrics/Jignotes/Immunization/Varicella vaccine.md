---
status: pending
tags: []
subject: Pediatrics
topic: Immunization
up: 173
---

### Varicella Vaccine

**Vaccine Characteristics**
*   **Type:** [[Combined Vaccines\|Live attenuated vaccine]]
*   **Strain:** Oka strain ($1000 PFU$ or $10^{3.3} PFU$).
*   **Preparation:** Available as a lyophilized powder.
*   **Diluent:** Sterile water.

**Dosage and Administration**
*   **Dose:** 0.5 mL.
*   **Route:** Subcutaneous (SC route) injection.
*   **Site:** Anterolateral aspect of the thigh.

**Storage**
*   Stored at temperatures between **2–8°C**.

**Immunization Schedule**
*   **Indian Academy of Pediatrics (IAP) Schedule:**
    *   **First dose:** 15–18 months of age.
    *   **Second dose:** 4–6 years of age.
*   **Older Children and Adolescents:** 
    *   Children aged 1 to 13 years generally require a single dose. 
    *   For individuals >13 years of age, 2 doses are recommended, administered 1 month apart (or a single dose as per some alternative guidelines).

**Combination Vaccines**
*   The varicella vaccine is also available as a part of the MMR-V vaccine (protecting against [[Measles]], [[Mumps]], [[Rubella]], and [[HSV Infection|Varicella]]). 
*   **Brand Name Example:** Priorix-Tetra.
*   The IAP advocates using the MMR-V vaccine primarily for the second doses of [[Childhood Immunization Programme|MMR]] and varicella at 4–6 years of age.

**Efficacy**
*   Provides **95–100% efficacy** following a complete two-dose schedule.

**Adverse Effects**
*   Mild [[fever]].
*   A mild, transient varicella-like rash at the injection site.

**Contraindications**
*   Pregnancy.
*   Severe immunocompromised state.

**Postexposure Prophylaxis**
*   Varicella Zoster Immunoglobulin (VZIG) is utilized for postexposure prophylaxis in high-risk groups.
*   **Dose:** 1.25 U/10 kg (1 cc/kg) given via intramuscular injection (IM route).
*   **Indication:** Must be administered within 96 hours after exposure in susceptible individuals who have had significant contact.

*Mnemonic to remember key Varicella Vaccine facts:* **"Oka is LIVE at 2-8°C"**
*   **Oka**: Oka strain
*   **LIVE**: Live attenuated vaccine
*   **2-8°C**: Storage temperature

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
