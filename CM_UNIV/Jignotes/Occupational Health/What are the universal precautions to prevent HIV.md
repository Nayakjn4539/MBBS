---
status: pending
tags: []
subject: Community medicine
topic: Occupational Health
up: 533
---

# What are the universal precautions to prevent HIV

### Universal Precautions to Prevent HIV Infection in Healthcare Workers

**Universal Precautions** (now widely integrated into **Standard Precautions**) are infection control guidelines designed to prevent parenteral, mucous membrane, and non-intact skin exposures to bloodborne pathogens like HIV and HBV. A core principle of universal precautions is that they must be used **consistently for *all* patients**, regardless of their known or suspected bloodborne infection status. 

> [!warning] Diagram Alert
> Flowchart demonstrating the step-by-step application of Universal Precautions from patient encounter to post-procedure decontamination

#### **Classification of Body Fluids**
Universal precautions do not apply equally to every single bodily secretion. It is highly important to differentiate which fluids transmit HIV:

| **Potentially Infectious Fluids (Require Precautions)** | **Generally NOT Infectious (Unless visibly bloody)** |
| :--- | :--- |
| Blood and Blood products | Sputum and Saliva |
| Semen and Vaginal secretions | Sweat / Perspiration |
| Cerebrospinal fluid (CSF) | Tears |
| Synovial, Pleural, Pericardial, Peritoneal fluids | Urine and Feces |
| Amniotic fluid | Nasal secretions and Vomitus |

---

### **Core Components of Universal Precautions**

To remember the core components easily, use this mnemonic:
**💡 MNEMONIC: *W-A-S-H-E-D*** (Keep your hands and habits *WASHED* of HIV!)

**1. <u>W</u>ear Protective Barriers (PPE)**
*   **Gloves:** Inexpensive plastic or latex gloves must be worn for *any* anticipated contact with blood, body fluids, secretions, mucous membranes, and contaminated items. Always wash hands immediately after removing gloves.
*   **Masks and Eyewear:** Use surgical masks and protective eyewear or face shields during procedures that are likely to generate splashes or sprays of blood/fluids.
*   **Gowns/Aprons:** Wear washable gowns or waterproof plastic aprons to protect clothing if soiling with blood or body fluids is anticipated. 

**2. <u>A</u>septic "No Touch" Technique**
*   Strict asepsis must be maintained during operative procedures. 
*   Use the **"no touch technique"**: Any instrument or part of an instrument meant to be inserted into a patient (e.g., the cervical canal) must *not* touch any non-sterile object or surface prior to insertion.

**3. <u>S</u>harps Management and Injection Safety**
*   All needles, scalpels, and sharp instruments must be handled with extreme care.
*   Avoid unnecessary injections and use pre-sterilized disposable syringes.
*   Never manually recap, bend, or break used needles; dispose of them immediately into puncture-proof, tamper-proof sharps containers (White/Translucent bins).

**4. <u>H</u>and Washing**
*   This is the single most critical route of preventing infection.
*   Hands must be washed thoroughly with soap under running water immediately after contact with infective material, before and after performing procedures, and immediately if gloves are torn. 
*   If a patient's blood directly contacts the healthcare worker's skin, it must be washed away immediately with soap and water.

**5. <u>E</u>nvironmental Cleaning and Waste Handling**
*   Spills of infective material and blood must be cleaned up promptly. Blood spills on hospital floors should be decontaminated using a **1% Sodium Hypochlorite** solution.
*   Ensure appropriate segregation and handling of biomedical waste using the standardized color-coded bag system (e.g., Yellow for infectious anatomical waste, Red for contaminated plastics).

**6. <u>D</u>econtamination & Sterilization**
*   Ensure that all patient-care equipment, reusable supplies, and linens contaminated with infective material are properly decontaminated, disinfected, or sterilized (e.g., autoclaved) immediately after each use. 
*   If no washing machine is available for soiled linen, boiling is an acceptable alternative.

---

### **Clinical Relevance: Occupational Post-Exposure Prophylaxis (PEP)**

If a healthcare worker suffers an occupational exposure (e.g., a needle-stick injury or mucosal splash with infectious fluid), immediate action must be taken to prevent HIV transmission.

*   **Immediate First Aid:** Do *not* panic. Do *not* squeeze or put the pricked finger into the mouth. Immediately wash the affected part thoroughly with soap and water.
*   **Timing of PEP:** Antiretroviral (ARV) prophylaxis should be initiated **as soon as possible, ideally within 2 hours**. Do *not* wait for the source patient's HIV test results to start PEP. 
*   **Window of Efficacy:** PEP is highly likely to be ineffective if started beyond **72 hours** post-exposure.
*   **Duration:** The ARV regimen must be taken for a full **28 days**. 
*   **Preferred Regimen (Adults):** Tenofovir (TDF) + Lamivudine (3TC) + Dolutegravir (DTG) or Raltegravir/Lopinavir-Ritonavir.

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
