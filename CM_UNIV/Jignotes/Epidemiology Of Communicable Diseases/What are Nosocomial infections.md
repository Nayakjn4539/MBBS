---
status: pending
tags: []
subject: Community medicine
topic: Epidemiology Of Communicable Diseases
up: 174
---

# What are Nosocomial infections

### **Nosocomial Infections (Hospital-Acquired Infections)**

<u>**Definition**</u>
Nosocomial infections, also known as hospital-acquired infections (HAIs), are infections acquired during hospital care which are **not present or incubating at the time of admission**. 
*   **Timeframe:** Infections occurring **more than 48 hours after admission** are usually considered nosocomial.
*   It also includes infections acquired in the hospital but appearing *after discharge*, as well as infections acquired by hospital staff.

---

### **Epidemiological Determinants**

**1. Sources of Infection**
The sources of HAIs can be remembered with the mnemonic: **P.E.S.T.** 
*(Because HAIs are literally a **PEST** in the hospital!)*
*   **<u>P</u>atients:** Patients suffering from infectious diseases are the primary potential sources. This includes viral infections (influenza, measles), skin infections (bed sores, discharging wounds), and respiratory/urinary tract infections.
*   **<u>E</u>nvironment:** The hospital environment is laden with microorganisms. Sources include hospital dust, linen, bed clothes, sinks, basins, door handles, and air.
*   **<u>S</u>taff:** Doctors, nurses, and ward personnel who come in close contact with patients. For example, staff may carry *Staphylococcus aureus* on their skin/nose, or *Streptococcus* in their throats.
*   **<u>T</u>ools (Medical Devices):** Contaminated instruments, catheters, and ventilators.

**2. Routes of Spread**
*   **Direct Contact:** Organisms transferred directly from the hands of a healthcare worker to a susceptible patient.
*   **Droplet Infection:** Released from the nose and throat through coughing or sneezing.
*   **Airborne/Dust:** Release of hospital dust (laden with bacteria) into the air during bed-making or sweeping.
*   **Hospital Procedures:** Invasive procedures like catheterization, IV lines, infected catgut, dressings, and bedpans.

**3. Susceptible Recipients**
All hospitalized patients are potential recipients, but susceptibility is highest in:
*   Immunocompromised patients and patients on corticosteroid therapy.
*   Patients in Intensive Care Units (ICUs), urological wards, geriatric wards, and special baby care units.

> [!warning] Diagram Alert
> A flowchart illustrating the Epidemiological Triad of Nosocomial Infections: Sources (Patients, Staff, Environment) pointing via Transmission Routes (Contact, Droplets, Dust, Instruments) to Susceptible Recipients (Immunocompromised, ICU patients)

---

### **Common Types & Simplified Diagnostic Criteria**

Nosocomial infections can be endemic (most common) or epidemic (unusual increase indicating an outbreak). The four most common types are associated with invasive devices or procedures.

| Type of Infection | Simplified Criteria for Surveillance |
| :--- | :--- |
| **Urinary Tract Infection (UTI)** | Positive urine culture (1 or 2 species) with at least **$10^5$ bacteria/ml**, with or without clinical symptoms. |
| **Surgical Site Infection (SSI)** | Any purulent discharge, abscess, or spreading cellulitis at the surgical site **during the month after the operation**. |
| **Respiratory Infection (Pneumonia)** | Respiratory symptoms with at least two signs: Cough, purulent sputum, or a new infiltrate on chest radiograph. |
| **Vascular Catheter Infection** | Inflammation, lymphangitis, or purulent discharge at the catheter insertion site. |
| **Septicemia** | Fever or rigors and at least **one positive blood culture**. |

---

### **Prevention and Control Measures**

*Mnemonic for Prevention:* **I HATE DUST**
*   **<u>I</u>solation:** Infectious patients must be strictly isolated to prevent cross-infection.
*   **<u>H</u>and-washing:** The *most common route of infection* is via the hands. Hand-washing with soap and water or alcohol-based hand rubs must be thorough before and after patient contact.
*   **<u>A</u>dministrative measures:** Every hospital must have a "Control of Infection Committee" to formulate policies regarding admission, isolation, and disinfection.
*   **<u>T</u>ask nursing & Barrier nursing:** Specialized nursing techniques to minimize cross-infection.
*   **<u>E</u>mployee (Staff) health:** Staff suffering from skin diseases, sore throats, or diarrhea should be kept away from work until cured. Pre-placement screening and routine immunizations (Hepatitis B, Influenza) are mandatory.
*   **<u>D</u>ust control:** Suppression of dust by wet dusting and vacuum cleaning. (Dry sweeping is dangerous).
*   **<u>U</u>niversal / Standard Precautions:** Treating all patients as potentially infectious. Using Personal Protective Equipment (PPE) like gloves, gowns, masks, and eye protection when handling blood or body fluids.
*   **<u>S</u>terilization & Disinfection:** Proper disinfection of patient excretions (urine, feces, sputum) and sterilization of instruments.
*   **<u>T</u>argeted Device Policies:** 
    *   *Urinary:* Limit catheter duration, maintain closed drainage.
    *   *Vascular:* Aseptic insertion, closed systems, limit duration.
    *   *Respiratory:* Aseptic intubation, non-invasive ventilation.

### **Clinical Relevance**
A high frequency of nosocomial infections is a direct indicator of poor-quality healthcare delivery. The intense and often irrational use of broad-spectrum antibiotics in hospital settings creates selective pressure, promoting the emergence of highly resistant, fatal "superbugs" (e.g., MRSA, VRE, MDR-TB). This leads to prolonged hospital stays, drastically increased out-of-pocket healthcare costs, and elevated mortality rates.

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
