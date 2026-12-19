---
status: pending
tags: []
subject: Pediatrics
topic: Immunization
up: 176
---

### Hepatitis A Vaccine

#### Vaccine Types and Composition
*   Both **live-attenuated** and **killed (inactivated)** vaccines are available.
*   The **killed vaccine** is generally preferred.
*   **Content**: Contains 720 ELU (units)/dose for individuals up to 19 years of age.

#### Schedule and Administration
*   **Minimum Age**: Administered from **1 year of age** onwards.
*   **Dose**: 0.5 mL per dose.
*   **Route**: **Intramuscular (IM)** or **Subcutaneous (SC)** injection.
*   **Schedule** (as per IAP Immunization Schedule):
    *   **Live Vaccine**: Requires a single dose given at 1 year (12 months).
    *   **Killed Vaccine**: Requires 2 doses administered 6 months apart (e.g., first dose at 12 months and second dose at 18 months).

#### Efficacy and Storage
*   **Efficacy**: Highly effective, offering a 90–100% seroconversion rate and protection.
*   **Storage**: Must be stored within the **cold chain** at temperatures between **2–8°C**.

#### Indications and Special Considerations
*   The vaccine is currently **not included** in the **[[Universal Immunization Program and NIS|Universal Immunization Programme]] (UIP)** of India, but is recommended by the Indian Academy of Pediatrics (IAP). 
*   **High-Risk Indications**:
    *   Children suffering from **[[chronic liver disease]]** (including those with chronic [[hepatitis B]] or [[hepatitis C]] infections).
    *   Recommended for travelers visiting high-risk endemic areas. It is effective even if administered shortly before departure.
*   **Post-exposure Prophylaxis**: Can be given for the prevention of secondary cases in close family contacts of confirmed [[hepatitis A]] cases, provided it is administered within **7 days** of the onset of disease in the primary case.
*   *Note*: For travelers who are immunocompromised and whose antibody response to the vaccine may be inadequate, normal intramuscular [[Immunoglobulins|immunoglobulin]] may be indicated instead.

#### Side Effects and Contraindications
*   **Side Effects**: Very safe; major side effects are absent. Minor reactions may include transient local pain or redness at the injection site.
*   **Contraindications**: Serious hypersensitivity or allergic reaction to a previous dose or any component of the vaccine.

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
