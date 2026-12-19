---
status: pending
tags: []
subject: Pediatrics
topic: Immunization
up: 171
---

# Japanese encephalitis b vaccine

### Japanese Encephalitis Vaccine

[[Japanese encephalitis]] (JE) is a severe form of viral encephalitis caused by the Japanese B virus, an RNA virus belonging to the family Flaviviridae. It is transmitted primarily by the bite of the Culex mosquito (especially *Culex tritaeniorhynchus*). Because the disease is associated with a high case fatality rate (25–45%) and significant permanent neurodevelopmental sequelae, and because no specific antiviral treatment exists, administration of the [[Japanese encephalitis b vaccine#Japanese Encephalitis Vaccine|Japanese encephalitis vaccine]] is a critical preventive strategy.

Vaccination of humans is the mainstay of prevention; however, it protects only the immunized individual. It does not interrupt the natural zoonotic cycle of the JE virus (which involves pigs and Ardeid birds) and therefore does not provide herd immunity.

> [!warning] Diagram Alert
> flowchart showing the types of Japanese encephalitis vaccines and their respective dosing schedules

#### Types of Japanese Encephalitis Vaccines
Presently, there are primarily two categories of vaccines utilized for the prevention of Japanese encephalitis (a third, the Mouse brain killed vaccine, was the first manufactured but is now obsolete and no longer used). 

**1. Live Attenuated Vaccine**
*   **Strain:** Live attenuated SA-14-14-2 strain vaccine.
*   **Origin:** Produced initially by Chengdu Biologicals and widely used in the public sectors of China, Nepal, and India.
*   **Efficacy:** Highly effective, with studies showing an efficacy of 99.3% in the first year, 98.5% after one year, and maintaining 96.2% efficacy after 5 years.
*   **Dose and Route:** 0.5 mL administered via the subcutaneous route.

**2. Inactivated Vaccines (Vero Cell-Derived)**
These are newer generation, formalin-inactivated vaccines grown in Vero cells.
*   **IC51 Vaccine–Ixiaro (JEEV):** 
    *   Prepared from the SA-14-14-2 strain.
    *   It is the only JE vaccine approved by the US FDA for use in adults and children beyond 2 months of age.
    *   **Schedule:** 2 doses given 28 days apart, followed by a booster after one year.
    *   **Dose:** 0.25 mL for children below 3 years of age, and 0.5 mL for those above 3 years.
*   **Indian strain vaccine (JENVAC):** 
    *   A purified inactivated vaccine developed from an Indian strain of the virus (821564 XZ) isolated in Kolar, Karnataka. 

#### Immunization Schedule in India
In India, the Japanese encephalitis vaccine is incorporated into the [[Universal Immunization Program and NIS|Universal Immunization Program]] (UIP) and the [[National Immunization Schedule]] specifically for endemic states and districts.

| Dose | Age of Administration | Route | Co-administered Vaccines (NIS) |
| :--- | :--- | :--- | :--- |
| **JE-1 (First Dose)** | 9 to 12 months | Subcutaneous | Measles-rubella vaccine (MR-1), Pneumococcal conjugate vaccine (PCV booster) |
| **JE-2 (Second Dose)** | 16 to 24 months | Subcutaneous | Measles-rubella vaccine (MR-2), DPT booster, OPV booster |

*Note: For adolescents (13–18 years), the JE vaccine is recommended only for specific high-risk groups.*

#### Mnemonic for Japanese Encephalitis Vaccines
To remember the currently used strains and cell cultures for JE vaccines, use **"SAVE"**:
*   **S**A-14-14-2 strain (Used in both live attenuated and IC51 inactivated forms)
*   **A**rdeid birds / **A**siatic regions (The primary hosts and endemic zones)
*   **V**ero cells (Culture medium for inactivated vaccines)
*   **E**ncephalitis prevention (Primary goal, no herd immunity)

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
