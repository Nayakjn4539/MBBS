---
status: pending
tags: []
subject: Microbiology
topic: Hospital Infection Control
up: 430
---

# Sterilant vs Disinfectants

### Core Definitions

**[[Epilation Forceps#Sterilization|Sterilization]]**
It is defined as a process by which an article, surface, or medium is made entirely free of all microorganisms, either in the vegetative or spore form. It ensures the complete destruction of microbial life, meaning sterilization always provides a higher level of microbial clearance than disinfection.

**Disinfection**
It is the process of destroying or removing pathogenic microorganisms from inanimate objects or environmental surfaces, but it does not necessarily eliminate highly resistant [[Spores#Bacterial Spores|bacterial spores]]. All organisms may not be killed, but the microbial load is reduced to a level that is no longer harmful to health.

### Sterilants v/s Disinfectants: Key Differences

| Feature | Sterilants | Disinfectants |
| :--- | :--- | :--- |
| **Primary Objective** | Complete killing of all forms of microorganisms including [[spores]]. | Destruction of pathogens, but not necessarily all spores. |
| **Application target** | Critical devices entering sterile tissue or the vascular system. | Semi-critical devices and non-critical environmental surfaces. |
| **Physical Methods** | Autoclave (moist heat), [[Dry heat Sterilizer#Hot Air Oven\|Hot air oven]] (dry heat), Gamma radiation. | [[Food Hygiene and Milk Pasteurization\|Pasteurization]], Boiling. |
| **Chemical Agents** | Ethylene oxide (ETO), [[Plasma sterilization]], [[Hydrogen Peroxide as Disinfectant\|Hydrogen peroxide]] vapor. | 1% Sodium hypochlorite, Phenol derivatives, Isopropyl alcohol. |
| **Role of Concentration/Time** | Agents like 2% Glutaraldehyde act as a chemical sterilant only if items are soaked for prolonged periods (e.g., 8-10 hours). | The same 2% Glutaraldehyde acts as a high-level disinfectant in just 20-45 minutes. |
| **Efficacy Testing** | Monitored by biological indicators like *Geobacillus stearothermophilus* or *Bacillus atrophaeus*. | Monitored by capacity and contamination tests like Kelsey-Sykes test or Rideal-Walker test. |

### Levels of Disinfection

Chemical disinfectants are categorized based on their microbicidal spectrum:

*   **High-Level Disinfection (HLD):** Destroys all microorganisms except for high numbers of bacterial spores. 
    *   *Examples:* 2% Glutaraldehyde (Cidex), Orthophthalaldehyde (OPA), and Hydrogen peroxide. 
    *   *Primary use:* Endoscopes, laryngoscopes, and anesthesia equipments.
*   **Intermediate-Level Disinfection (ILD):** Kills vegetative bacteria, mycobacteria, most viruses, and fungi, but cannot kill bacterial spores. 
    *   *Examples:* 1% Sodium hypochlorite (used for cleaning blood spills), Phenol derivatives (like Lysol).
*   **Low-Level Disinfection (LLD):** Kills most vegetative bacteria, some fungi, and enveloped viruses, but lacks efficacy against mycobacteria and spores. 
    *   *Examples:* 70% Alcohol (used for clinical thermometers and hand rubs), Chlorhexidine.

### [[Cleaning Agents#Spaulding's Classification of Medical Devices|Spaulding's Classification of Medical Devices]]

Earle H. Spaulding devised a rational framework to classify patient-care items into three categories based on the degree of infection risk involved in their use. This determines whether a sterilant or a disinfectant is required.

| Category | Definition | Device Examples | Requirement |
| :--- | :--- | :--- | :--- |
| **Critical Devices** | Devices that enter normally sterile tissue or the vascular system. | [[Enucleation#Surgical Instruments\|Surgical instruments]], cardiac catheters, urinary catheters, implants. | **Sterilization** (e.g., Autoclave, Ethylene oxide, Gamma radiation). |
| **Semi-critical Devices** | Devices that come in contact with mucous membranes or non-intact skin. | Endoscopes, endotracheal tubes, laryngoscopes, vaginal probes. | **High-level disinfection** (HLD) (e.g., 2% Glutaraldehyde). |
| **Non-critical Devices** | Devices that come in contact with intact skin only. | Blood pressure cuffs, stethoscopes, crutches, bedpans. | **Intermediate-level disinfection** (ILD) or **Low-level disinfection** (LLD). |

> [!warning] Diagram Alert
> flowchart showing Spaulding's classification linking critical, semi-critical, and non-critical patient care items to their respective requirements for sterilization, high-level disinfection, and low-level disinfection

*Mnemonic:*
To remember Spaulding's priority order from highest to lowest risk: **"Critical Situations Need Sterilization"**
**C**ritical → **S**terilization
**S**emi-critical → **H**igh-level disinfection
**N**on-critical → **L**ow/Intermediate-level disinfection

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
