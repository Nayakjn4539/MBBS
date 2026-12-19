---
status: pending
tags: []
subject: Microbiology
topic: Hospital Infection Control
up: 417
---

# Gloves

### Indications for Glove Use in Hospital Infection Control

Gloves are a critical component of [[Hospital Infection Control|Personal Protective Equipment]] (PPE) utilized to prevent the transmission of [[nosocomial infections]] between healthcare workers and patients. 

Usage is strictly indicated in the following scenarios:
*   **Anticipated Contact:** When exposure to [[blood]], body fluids, secretions, or excretions is expected.
*   **Mucosal and Skin Contact:** When touching mucous membranes or non-intact skin (e.g., wounds, surgical incisions).
*   **Handling Contaminated Items:** When touching visibly soiled medical instruments, patient care equipment, or biomedical waste.

### Role in Infection Control Isolation Protocols

**1. [[Standard Precautions]]**
*   Applied to **all patients** universally, regardless of their infectious status. 
*   Gloves must be worn whenever performing invasive procedures, phlebotomy, or handling clinical specimens.

**2. Contact Precautions**
*   Used for highly transmissible epidemiological pathogens like Methicillin-resistant Staphylococcus aureus (MRSA), Vancomycin-resistant enterococci (VRE), or [[Clostridium difficile]].
*   **Protocol:** Healthcare workers must don gloves and a gown *before* entering the patient's isolation room and discard them immediately upon exit.

### Donning and Doffing Sequence (PPE)

To minimize self-contamination, gloves must be put on (donned) and removed (doffed) in a highly specific sequence relative to other Personal Protective Equipment.

> [!warning] Diagram Alert
> Step-by-step sequence of donning and doffing Personal Protective Equipment including gloves

| Action | Sequence of PPE |
| :--- | :--- |
| **Donning** (Putting on) | Gown ➔ Mask/Respirator ➔ Goggles/Face shield ➔ **Gloves** |
| **Doffing** (Removing) | **Gloves** ➔ Goggles/Face shield ➔ Gown ➔ Mask/Respirator |

> **Funny Mnemonic for PPE Sequence:**
> *   **Donning:** **G**o **M**ake **G**ood **G**loves! (*Gown, Mask, Goggles, Gloves last*)
> *   **Doffing:** **G**loves **G**o **G**own **M**ask! (*Gloves first, then Goggles, Gown, Mask last*)

### Strict Guidelines for Glove Usage

To ensure absolute safety and prevent cross-contamination, the following rules must be meticulously followed:
*   **No Sharing:** Gloves must never be shared between healthcare workers.
*   **Change Between Patients:** Always remove and discard gloves between examining different patients.
*   **Change During the Same Patient Care:** Change gloves if moving from a heavily contaminated body site (e.g., perineal region) to a clean body site (e.g., facial or wound area) on the same patient.
*   **Avoid Environmental Contact:** Do not touch clean environmental surfaces (e.g., bed rails, door handles, charts, or mobile phones) while wearing contaminated gloves.
*   **Mandatory Hand Hygiene:** [[Hand hygiene]] (using an alcohol-based handrub or soap and water) must be performed **immediately** after removing gloves. *Wearing gloves is never a substitute for hand washing.*
*   **Never Wash or Reuse:** Disposable gloves cannot be washed, sanitized, or reused. 

### Disposal of Gloves

According to [[Biomedical Waste Management Rules|Biomedical Waste Management]] rules:
*   Used, infected, or soiled plastic gloves fall under the category of **plastic infectious waste**.
*   They must be safely segregated and discarded directly into the **Red bag** (or red color-coded bin) for appropriate destruction (usually via autoclaving, microwaving, or shredding) to prevent illegal recycling.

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
