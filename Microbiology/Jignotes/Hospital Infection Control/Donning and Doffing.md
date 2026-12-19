---
status: pending
tags: []
subject: Microbiology
topic: Hospital Infection Control
up: 419
---

# Donning and Doffing

### Donning and Doffing of Personal Protective Equipment (PPE)

[[Hospital Infection Control|Personal Protective Equipment]] (PPE) is a critical component of Hospital Infection Control and [[Standard Precautions]]. It is utilized to prevent the transmission of infections between the healthcare worker and the patient, particularly when exposure to [[blood]], body fluids, or respiratory droplets is anticipated.

#### Essential Components of PPE
The standard items included in a complete set of Personal Protective Equipment are:
*   **Gown**: Protects skin and clothing from fluid splashes.
*   **Mask** (e.g., Surgical mask or N95 mask): Protects the respiratory tract from droplets and airborne particles.
*   **Goggles** or **Face shield**: Protects the mucous membranes of the eyes, nose, and mouth from sprays and splashes.
*   **[[Gloves]]**: Protects hands from direct contact with infectious materials.

#### General Precautions While Using PPE
To ensure maximum efficacy and minimize the risk of Healthcare-Associated Infections, the following rules must be strictly adhered to:
1.  **Do not share**: PPE is strictly for single-user application.
2.  **Avoid cross-contamination**: Do not touch contaminated surfaces, environmental surfaces, or the face while wearing PPE.
3.  **Change between patients**: PPE must be changed between different patients or when changing duties to prevent cross-transmission.
4.  **Proper disposal**: Ensure all items are discarded in appropriate biomedical waste containers immediately after use.
5.  **Mandatory [[Hand hygiene]]**: Always perform Hand hygiene immediately after removing (doffing) PPE.

---

### Sequence of Donning (Putting on PPE)
**Donning** is the precise process of putting on Personal Protective Equipment before entering a potentially infectious environment or touching a patient.

1.  **Gown**: Fully cover the torso from neck to knees and arms to the end of the wrists. Fasten at the back of the neck and waist.
2.  **Mask**: Secure ties or elastic bands at the middle of the head and neck. Fit the flexible band to the nose bridge and ensure it fits snugly to the face and below the chin.
3.  **Goggles** or **Face shield**: Place over the face and eyes and adjust to fit securely.
4.  **Gloves**: Extend the gloves to cover the wrist of the isolation gown.

*Mnemonic for Donning:* **G-M-G-G** (Going up the body, then hands) -> **G**own, **M**ask, **G**oggles, **G**loves.

---

### Sequence of Doffing (Removing PPE)
**Doffing** is the process of safely removing Personal Protective Equipment so that the healthcare worker is not contaminated by infectious material collected on the outside of the equipment. 

*Rule of thumb:* Always remove the most heavily contaminated items first.

1.  **Gloves**: The outside of the gloves are the most contaminated. Remove them first and discard them safely.
2.  **Goggles** or **Face shield**: The outside of goggles or face shield is contaminated. Remove from the back by lifting the headband or ear pieces.
3.  **Gown**: The gown front and sleeves are contaminated. Unfasten ties, pull away from the neck and shoulders, touching the inside only. Turn gown inside out, fold or roll into a bundle and discard.
4.  **Mask**: The front of the mask is contaminated—*do not touch it*. Grasp the bottom ties or elastics, then the top ones, and remove without touching the front.
5.  **Hand hygiene**: Perform hand wash with soap and water or use an alcohol-based handrub immediately.

*Mnemonic for Doffing:* **G-G-G-M** (Alphabetical order of the removal sequence) -> **G**loves, **G**oggles, **G**own, **M**ask.

---

### Comparison Summary Table

| Action | Step 1 | Step 2 | Step 3 | Step 4 | Post-Action |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Donning** (Putting On) | Gown | Mask | Goggles / Face shield | Gloves | Proceed to patient care |
| **Doffing** (Removing) | Gloves | Goggles / Face shield | Gown | Mask | Perform Hand hygiene |

> [!warning] Diagram Alert
> flowchart showing the step by step sequence of donning and doffing of personal protective equipment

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
