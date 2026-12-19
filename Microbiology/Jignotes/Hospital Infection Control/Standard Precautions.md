---
status: pending
tags: []
subject: Microbiology
topic: Hospital Infection Control
up: 415
---

# Standard Precautions

### Standard Precautions in Hospital Infection Control

Standard precautions are a fundamental set of infection control practices designed to prevent the transmission of diseases that can be acquired through contact with [[blood]], body fluids, non-intact skin, and mucous membranes. 

These measures must be universally applied by every healthcare worker when providing care to:
*   **All individuals**, regardless of whether they appear infectious or symptomatic.
*   **All clinical specimens** (e.g., blood, serum, [[cerebrospinal fluid]]), regardless of their known infectious status.
*   **All needles and sharps**, irrespective of whether they appear contaminated.

*(Note: The term "Universal precautions" was previously used to refer to preventing contact with body fluids using non-porous articles like gloves and goggles. "Standard precautions" is the modern, broader term that also includes measures to prevent skin and mucosal transmission.)*

---

### Core Components of Standard Precautions

To easily remember the core components of standard precautions, use the mnemonic **SHARPE**:
*   **S**harps handling and safe injections
*   **H**and hygiene
*   **A**ppropriate Personal Protective Equipment (PPE)
*   **R**espiratory hygiene/cough etiquette
*   **P**roper waste and linen disposal
*   **E**nvironmental cleaning and disinfection

#### 1. Hand Hygiene
[[Hand hygiene]] is the single most important measure to avoid the transmission of healthcare-associated infections (HAIs). It prevents infection transmission from the patient to the healthcare worker and vice-versa.

**WHO's 5 Moments for Hand Hygiene:**
1.  Before touching a patient.
2.  After touching a patient.
3.  Before any clean or aseptic procedure on the patient.
4.  After any body fluid exposure risk.
5.  After touching the patient's surroundings.

> [!warning] Diagram Alert
> flowchart showing the 5 moments of hand hygiene around a patient bed

**Modalities of Hand Hygiene**

| Modality | Characteristics & Indications | Duration |
| :--- | :--- | :--- |
| **Alcohol-based hand rub** | Preferred routine method. Used when easily available, highly effective, less drying to skin, and requires no water/sink. | 20–30 seconds |
| **Handwash with soap & water** | Mandatory when hands are visibly soiled, after using the toilet, before handling food, and when handling patients with diarrheal diseases or incontinence (e.g., *[[Clostridium difficile]]*). | 40–60 seconds |

#### 2. Personal Protective Equipment (PPE)
Personal protective equipment involves the use of specialized clothing or equipment (gloves, gowns, aprons, goggles, face shields, masks) to protect against infectious materials.

**Key Rules for PPE:**
*   **Gloves:** Wear when expecting contact with blood, body fluids, secretions, excretions, and contaminated items. Wash hands *immediately* after removing gloves.
*   **Masks, Goggles, Face Shields:** Wear during procedures that are likely to generate splashes or sprays of blood or body fluids.
*   **Gowns:** Wear to protect skin and prevent soiling of clothing during activities likely to generate splashes/sprays.
*   PPE must **not be shared** and should be **changed between patients**.
*   Avoid contact with contaminated surfaces while wearing PPE.

**Proper Sequence of PPE Use:**

| Action | Sequence of Steps |
| :--- | :--- |
| **Donning (Putting on PPE)** | Gown ➔ Mask ➔ Goggles/Face shield ➔ [[Gloves]] |
| **Doffing (Removing PPE)** | Gloves ➔ Goggles/Face shield ➔ Gown ➔ Mask |

#### 3. Safe Injection Practices & Sharps Handling
Contaminated sharps and needles are the primary vehicles for occupational transmission of blood-borne pathogens like [[HIV  AIDS|HIV]], Hepatitis B virus, and [[Hepatitis C|Hepatitis C virus]].

*   Avoid the unnecessary use of sharps.
*   **Never recap needles.**
*   Do not pass sharps hand-to-hand between healthcare workers.
*   Never leave sharps on trolleys or bedside tables.
*   Promptly dispose of used needles in puncture-proof sharps containers by the person who handled them.
*   Use sterile, disposable needles and syringes for each injection.
*   Single-dose vials are preferred. Rubber septums on medication vials must be cleaned with alcohol before piercing.

#### 4. Respiratory Hygiene / Cough Etiquette
These practices apply to all patients, healthcare workers, and hospital visitors to prevent the transmission of respiratory pathogens.
*   Cover the nose and mouth with a tissue while coughing, sneezing, or blowing the nose.
*   Promptly dispose of used tissues into designated dustbins.
*   Patients who are constantly coughing should be provided with a surgical mask.
*   Maintain spatial separation of at least 3 feet (1 meter) from persons with respiratory infections.

#### 5. Environmental Cleaning & Spillage Management
*   **Routine Cleaning:** Regular cleaning of environmental surfaces, including bed rails, bedside tables, floors, handles, sinks, and toilets.
*   **Disinfection:** Ensure that patient-care equipment (e.g., stethoscopes, sphygmomanometers) and supplies are properly disinfected or sterilized between each patient use.
*   **Spill Management:** Clean up spills of infective material promptly. Blood spills should be decontaminated using 1% sodium hypochlorite.

#### 6. Decontamination of Linen & Biomedical Waste
*   **Linen Handling:** Soiled linen (by blood/body fluids) must be changed immediately and handled with minimal agitation to prevent aerosolization of pathogens. 
*   Linen from patients infected with highly contagious agents (e.g., [[Staphylococcal infections|MRSA]], HIV, Hepatitis B virus) should be decontaminated by autoclaving, 5% Lysol, or 1% sodium hypochlorite before being sent to the laundry.
*   **Waste Management:** Ensure appropriate Biomedical waste management and segregation into color-coded bags (Yellow, Red, Blue/White, Black) depending on the waste category.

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
