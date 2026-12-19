---
status: pending
tags: []
subject: Microbiology
topic: Hospital Infection Control
up: 429
---

# Central Sterile Supply department

### Central Sterile Supply Department (CSSD)

The Central Sterile Supply Department (CSSD) plays an integral role in a hospital's infection control program. The in-charge of the CSSD is a crucial member of the [[Hospital Infection Control Committee]] (HICC) and coordinates closely to ensure the provision of sterile medical devices, [[Enucleation#Surgical Instruments|surgical instruments]], and linen across the hospital. 

#### Role of CSSD in Hospital Infection Control
1. **Infection Prevention**: CSSD minimizes the risk of hospital-acquired infections (HAIs) by processing and distributing sterile equipment.
2. **Surveillance and Quality Control**: Uses physical, chemical, and biological indicators to validate the efficacy of [[Epilation Forceps#Sterilization|sterilization]] and disinfection processes.
3. **Coordination**: The CSSD cooperates with the Pharmacy, Linen and laundry department, and the Microbiology department to manage hospital hygiene and biomedical waste management.

---

### [[Cleaning Agents#Spaulding's Classification of Medical Devices|Spaulding's Classification of Medical Devices]]

CSSD processes medical equipment based on the risk of infection transmission, formulated by Earle H. Spaulding. 

| Device Category | Definition | Examples | Recommended Processing |
| :--- | :--- | :--- | :--- |
| **Critical devices** | Enter normally sterile tissue or the vascular system. | Surgical instruments, cardiac catheters, urinary catheters, implants, eye instruments. | **Sterilization** (e.g., [[Sterilant vs Disinfectants\|Autoclaving]], Gamma radiation, Ethylene oxide). |
| **Semi-critical devices** | Contact mucous membranes or non-intact skin. | Respiratory therapy equipments, endoscopes, laryngoscopes, vaginal probes. | **High-level disinfection** (e.g., 2% Glutaraldehyde, Orthophthalaldehyde). |
| **Non-critical devices** | Contact intact skin but not mucous membranes. | Blood pressure cuffs, stethoscopes, crutches, bedpans, thermometers. | **Low-level disinfection** or intermediate disinfection (e.g., 70% Isopropyl alcohol). |

*Mnemonic to remember Spaulding's Risk Levels:*
**C**ritical = **C**omplete Sterilization (Blood/Sterile sites)
**S**emi-Critical = **S**ecretions/Mucosa (High-Level Disinfection)
**N**on-Critical = **N**ormal Skin (Low-Level Disinfection)

---

### Methods of Sterilization used in CSSD

#### 1. Heat Sterilization
*   **Autoclave (Moist heat sterilization)**:
    *   **Mechanism**: Denaturation and coagulation of bacterial proteins.
    *   **Parameters**: Uses steam under pressure at **121°C for 15-20 minutes** at 15 psi (or 134°C for 3 minutes at 30 psi). 
    *   **Uses**: Culture media, metal instruments, glassware, hospital linen, dressings, and all [[suture materials]] (except catgut).
*   **[[Dry heat Sterilizer#Hot Air Oven|Hot Air Oven]] ([[Dry heat Sterilizer#Dry Heat Sterilization|Dry heat sterilization]])**:
    *   **Mechanism**: Oxidative damage and elevated levels of toxic electrolytes.
    *   **Parameters**: 160°C for 2 hours (or 170°C for 1 hour).
    *   **Uses**: Glassware (e.g., syringes, flasks), sharp instruments, oils, jellies, waxes, and powders.

#### 2. Cold Sterilization (Chemical & Gas)
*   **Ethylene Oxide (ETO)**: 
    *   An alkylating agent used for heat-labile instruments like heart-lung machine components, respirators, flexible scopes, and dental equipments.
    *   *Drawbacks*: Highly toxic, carcinogenic, and highly flammable. Requires a long cycle time (8-24 hours) and thorough aeration post-sterilization.
*   **[[Plasma Sterilization]]**:
    *   Generates free radicals using hydrogen peroxide plasma (H2O2) and electromagnetic radiation.
    *   Used for highly sensitive surgical instruments and metallic instruments. Shorter cycle time (45-75 minutes) and leaves no toxic residue.

#### 3. Radiation Sterilization
*   **[[Radiation Carcinogenesis#Ionizing Radiation|Ionizing Radiation]] (Gamma rays)**:
    *   High-penetrating power. Used for commercial bulk sterilization of plastic syringes, catgut sutures, swabs, catheters, [[bone grafts]], and tissue grafts.

#### 4. Filtration
*   **Bacterial filters**: Pore size of 0.4-0.45 μm. 
    *   Used for heat-sensitive liquids like vaccines, toxins, sera, and antibiotic solutions.
*   **HEPA filters** (High-Efficiency Particulate Air): Used in biosafety hoods, operation theaters, and laminar air flow systems to deliver bacteria-free air.

---

### Quality Control and Biological Indicators

To ensure patient safety, CSSD routinely uses biological indicators (spores of highly resistant bacteria) to confirm the complete eradication of microorganisms.

| Sterilization Method | Biological Indicator |
| :--- | :--- |
| **Autoclave** | *Bacillus stearothermophilus* spores |
| **Hot Air Oven** | *Bacillus atrophaeus* (*B. subtilis* var. niger) or *[[Clostridium tetani]]* |
| **Ethylene Oxide (ETO)** | *Bacillus globigii* / *Bacillus atrophaeus* |
| **Plasma Sterilization** | *Bacillus stearothermophilus* or *Bacillus atrophaeus* |
| **Ionizing Radiation** | *Bacillus pumilus* |
| **Filtration** | *Serratia marcescens* or *Brevundimonas diminuta* |

*Mnemonic for Autoclave/Oven indicators:*
**A**utoclave = **S**team = *B. **S**tearothermophilus*
**H**ot Air **O**ven = **H**eat = *B. **A**trophaeus*

> [!warning] Diagram Alert
> Flowchart demonstrating the CSSD workflow: Receiving of soiled instruments -> Cleaning/Decontamination -> Inspection & Assembly -> Packaging -> Sterilization (Autoclave/ETO/Plasma) -> Storage -> Distribution to clinical areas.

---

### Chemical Disinfectants used in CSSD

1.  **High-Level Disinfectants (HLD)**:
    *   **2% Glutaraldehyde (Cidex)**: Used for cystoscopes, bronchoscopes, and endoscopes. Requires 20 minutes for disinfection and 8-10 hours for true sterilization.
    *   **Orthophthalaldehyde (OPA)**: Faster alternative to glutaraldehyde with better mycobactericidal activity and less irritation.
2.  **Intermediate-Level Disinfectants (ILD)**:
    *   **Isopropyl alcohol (60-90%)**: Fast-acting, used for clinical thermometers and small surfaces.
    *   **Phenol derivatives (0.4-5%)** and **Iodophores**.
3.  **Low-Level Disinfectants (LLD)**:
    *   **Quaternary ammonium compounds** (e.g., [[Cetrimide]], Benzalkonium Chloride): Used for general environmental surfaces and non-critical patient care items.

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
