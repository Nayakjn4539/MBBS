---
status: pending
tags: []
subject: Microbiology
topic: Hospital Infection Control
up: 422
---

# Hospital Infection Control Committee

### Hospital Infection Control Committee (HICC)

The `Hospital Infection Control Committee (HICC) is a highly organized, multidisciplinary body established within a hospital to implement, supervise, and advise on the hospital infection control programme. It acts as a primary advisory board to the `Medical Superintendent regarding all matters of infection prevention and control.

> [!warning] Diagram Alert
> organizational flowchart showing the hierarchy of the hospital infection control committee from the medical superintendent down to various departmental heads

#### Constitution and Composition

The `Medical Superintendent` constitutes the HICC to ensure wide representation from all relevant clinical, diagnostic, and administrative health sectors. This multidisciplinary input is vital for effective information sharing and protocol execution.

| Committee Role                   | Typical Designated Personnel                                                                                                                                                             |
| :------------------------------- | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Chairperson**                  | `Medical Superintendent` (MS)                                                                                                                                                            |
| **Secretary**                    | Head of the `Department of Microbiology                                                                                                                                                  |
| **Infection Control Officer**    | Hospital Infection Control Officer (HICO) - usually a representative from Microbiology                                                                                               |
| **Nursing Representatives**      | Hospital Infection Control Nurses (HICN), `Nursing Superintendent                                                                                                                    |
| **Clinical Representatives**     | Heads of all clinical (medical and surgical) departments                                                                                                                                 |
| **Administrative/Support Heads** | In-charge of `Central Sterile Supplies Department (CSSD), In-charge of pharmacy, In-charge of hospital linen/laundry, In-charge of hospital kitchen, In-charge of engineering department |
| **Specialized Roles**            | `Epidemiologist, Head of the Staff clinic, Operation Room Supervisor                                                                                                                     |

#### Terms of Reference (Key Functions)

The functions of the HICC ensure that Healthcare-Associated Infections (HAIs) are monitored, controlled, and prevented effectively.

**1. Surveillance of Hospital-Acquired Infections (HAIs)**
The committee maintains strict surveillance of HAIs. They establish systems for identifying, reporting, analyzing, and investigating infections.

_The four key parameters used for HAI surveillance are:_

| Abbreviation | Full Name                                         | Description                                                                 |
| :----------- | :------------------------------------------------ | :-------------------------------------------------------------------------- |
| **CA-UTI**   | Catheter-associated urinary tract infection   | Infections occurring due to prolonged or improper use of urinary catheters. |
| **CLABSI**   | Central line-associated bloodstream infection | Bloodstream infections introduced via central venous catheters.             |
| **VAP**      | `Ventilator-associated pneumonia                  | Respiratory infections developing in patients on mechanical ventilation.    |
| **SSI**      | Surgical site infections                      | Infections occurring at the site of a surgical intervention.                |

**2. Outbreak Management**

- Formulates strategies to identify `infectious outbreaks.
- Traces the source of the outbreak.
- Implements immediate preventive and corrective measures to contain the spread.

**3. Antibiotic Usage and Stewardship**

- Develops `antibiotic policies for the hospital.
- Monitors the overall antimicrobial usage to prevent misuse.
- Advises the `Medical Superintendent` on proper antibiotic administration.
- Recommends remedial actions when `antibiotic-resistant strains (e.g., MRSA, VRSA) are detected.

**4. Policy Development and Review**

- Continuously reviews and updates hospital infection control policies and protocols.
- Evaluates the infectious risks associated with new technologies, medical devices, and products _prior_ to their approval for hospital use.

**5. Staff Health and Education**

- **Education:** Conducts routine teaching and training sessions for all healthcare workers on matters related to HAIs and hygiene.
- **Staff Health Monitoring:** Oversees employee health activities, particularly those related to occupational hazards. This includes managing [[needle stick injury]] prevention programs and ensuring staff compliance with the `Hepatitis B vaccination.

**6. Inter-departmental Cooperation**
Communicates and cooperates with various operational and safety departments to ensure a cohesive safety environment, including:

- `Central Sterile Supplies Department` (CSSD)
- Pharmacy
- Linen and laundry departments
- `Antimicrobial Usage Committee
- `Biomedical Safety Committee
- `Blood Transfusion Committee

#### HICC Meetings

- **Routine Meetings:** The HICC must meet regularly, **not less than once a month**.
- **Emergency Meetings:** The committee must be capable of convening promptly in the event of an emergency, such as an unexpected `infectious outbreak.

---

**Mnemonic for HICC Functions: SPORES**

- **S**urveillance of HAIs (CA-UTI, CLABSI, VAP, SSI)
- **P**olicies & Protocols formulation
- **O**utbreak management
- **R**eview of new technologies & devices
- **E**ducation of healthcare workers
- **S**taff health (vaccinations & needle stick injuries) / **S**tewardship of antibiotics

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
