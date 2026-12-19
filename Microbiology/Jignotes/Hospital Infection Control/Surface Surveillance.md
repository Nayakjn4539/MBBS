---
status: pending
tags: []
subject: Microbiology
topic: Hospital Infection Control
up: 460
---

# Surface Surveillance

### Role of the Hospital Infection Control Committee (HICC)
The [[Hospital Infection Control Committee]] (HICC) is responsible for the administration and implementation of the hospital infection control programme. Surface and environmental surveillance falls under its core mandates to minimize cross-infections.

*   **[[HAI surveillance]]**: The HICC continuously monitors hospital acquired infections. While major parameters include CA-UTI (catheter-associated urinary tract infection), CLABSI (central line-associated bloodstream infection), VAP (ventilator-associated pneumonia), and SSI (surgical site infections), environmental monitoring is crucial to preventing these outbreaks.
*   **Formulating Policies**: Develops, reviews, and updates policies regarding environmental cleaning, disinfection, and sterilization from time to time.
*   **Outbreak Investigation**: Rapidly investigates the source of infections, tracing cross-infections derived from the hospital environment.

### Target Sites for Surface Surveillance
Surfaces in the hospital are classified according to the risk they pose in transmitting infections. Environmental surfaces primarily fall into the lowest-risk category but serve as major reservoirs for resistant pathogens.

#### Spaulding's Classification of Medical Devices and Surfaces
| Category | Definition | Examples | Recommended Processing |
| :--- | :--- | :--- | :--- |
| **Critical** | Enters a normally sterile site or vasculature | Surgical instruments, implants, cardiac catheters | Heat sterilization / High-level disinfection |
| **Semi-critical** | Comes in contact with mucous membranes or non-intact skin | Endoscopes, respiratory therapy equipment, endotracheal tubes | High-level disinfection |
| **Non-critical devices** | Comes in contact with intact skin | BP cuffs, stethoscopes, thermometers | Low to Intermediate level disinfection |
| **Non-critical environmental surfaces** | Less direct contact with patient; heavily touched surfaces | Surfaces of medical equipments, examination tables, computers, bed rails, bed side tables, floors, handles, sinks, and toilets | Low to Intermediate level disinfection |

### Pathogens Associated with Environmental Surfaces
Certain microorganisms are notorious for persisting in the hospital environment and require stringent surface surveillance and environmental decontamination.

*   ***[[Gram Negative Bacilli infections#Acinetobacter baumannii|Acinetobacter baumannii]]***: The hospital environment is frequently heavily contaminated with this organism. It is a highly resilient saprophyte. Warm hospital environments and unhygienic practices promote colonization, leading to severe nosocomial outbreaks (e.g., VAP, wound infections).
*   ***[[Pseudomonas aeruginosa]]***: A saprophyte that persists and multiplies efficiently in moist environments. Common environmental reservoirs include hospital wards, sinks, respiratory equipments, and even antiseptic solutions.
*   ***[[Clostridium difficile]]***: Produces highly resistant spores that contaminate the patient's immediate surroundings (e.g., rooms, electronic thermometers). Requires targeted decontamination using a hypochlorite solution (bleach).
*   ***Methicillin-resistant Staphylococcus aureus* ([[Staphylococcal infections|MRSA]])**: Readily spreads via colonized hospital staff, contaminated fomites, and environmental surfaces.

**Mnemonic to remember Common Environmental Pathogens:**
**CAMP**
**C** - *Clostridium difficile*
**A** - *Acinetobacter baumannii*
**M** - *Methicillin-resistant Staphylococcus aureus* (MRSA)
**P** - *Pseudomonas aeruginosa*

### Environmental Cleaning and Disinfection Protocols
Surface surveillance is incomplete without enforcing and monitoring appropriate cleaning strategies as part of [[Standard Precautions]].

*   **Routine Cleaning**: Regular and scheduled cleaning of environmental surfaces (floors, bed rails, sinks, toilets) must be strictly followed.
*   **Spillage Management**: Spills of infective material (blood, body fluids, pus) must be cleaned up promptly. A **1% Sodium hypochlorite** solution is the standard agent for blood spill decontamination.
*   **Contact Precautions**: For patients infected with MDROs (Multi-drug resistant organisms), strict isolation or cohorting is applied. Surfaces and equipment must undergo meticulous disinfection between patient uses.

### Quality Control: Testing of Disinfectants
To ensure that the chemical agents utilized for surface disinfection are functional, the microbiology laboratory conducts specific regulatory tests on the disinfectants:

| Disinfectant Test | Parameter Evaluated |
| :--- | :--- |
| **Rideal Walker test** | Tests efficacy (Calculates Phenol Coefficient) |
| **Chick Martin test** | Tests efficacy in the presence of organic matter |
| **Kelsey-Sykes test** | Tests the capacity of the disinfectant |
| **Maurer's In-use test** | Tests for the contamination of the disinfectant used in clean & dirty conditions |

### Related Environmental Surveillance Methods
Besides solid surfaces, the hospital environment encompasses air and water, which undergo periodic microbiological evaluation:

*   **Air Surveillance**: Evaluates the quality of air, especially in Operation Theaters (OTs).
    1.  Settle plate method
    2.  Slit sampler (*Best method*)
    3.  Air centrifuge
    4.  Impingement sampler
*   **Water Surveillance**: Tests hospital water supplies to rule out fecal pollution or the presence of specific pathogens.
    1.  Presumptive coliform test
    2.  Screening for *[[Gram Negative Bacilli infections#Legionella pneumophila|Legionella pneumophila]]* (commonly colonizes cooling towers, humidifiers, and hospital water distribution systems).

> [!warning] Diagram Alert
> Flowchart depicting the workflow of the Hospital Infection Control Committee overseeing surface surveillance, from identifying critical/non-critical areas, selecting appropriate disinfectants, to performing in-use tests and monitoring HAI reduction.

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
