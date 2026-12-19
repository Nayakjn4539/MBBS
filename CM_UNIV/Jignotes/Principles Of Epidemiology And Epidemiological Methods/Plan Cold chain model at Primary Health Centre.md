---
status: exam
tags: []
subject: Community medicine
topic: Principles Of Epidemiology And Epidemiological Methods
up: 55
---

# Plan Cold chain model at Primary Health Centre

### Planning a Cold Chain Model at the Primary Health Centre (PHC) Level

The **Cold Chain** is a vital system of storage and transport designed to maintain vaccines at strictly controlled temperatures (usually **+2°C to +8°C**) from the point of manufacture to the actual vaccination site. At the PHC level, the cold chain acts as the primary hub for organizing community and outreach immunization sessions. 

> [!warning] Diagram Alert
> Cross-section of an Ice Lined Refrigerator (ILR) showing the correct placement of different vaccines in the top and bottom baskets

### 1. Essential Cold Chain Equipment at PHC
*   **Ice Lined Refrigerator (ILR):** The backbone of the PHC cold chain. It is a top-opening refrigerator lined with water tubes/ice packs that freeze and keep the internal temperature safe (+2°C to +8°C) even if electricity fails. It requires a minimum of **8 hours of continuous electricity** in a 24-hour period to maintain its hold-over time. Usually, a 140-liter capacity ILR is deployed at the PHC.
*   **Deep Freezer (DF):** Operates at **-15°C to -25°C**. 
    *   *Crucial Rule:* At the PHC level, the Deep Freezer is used **ONLY for freezing ice packs**. Vaccines (including OPV) are *never* stored in the DF at the PHC level.
*   **Dial Thermometer:** Placed inside the ILR basket to monitor the temperature. It operates on the principle of a thermocouple.
*   **Vaccine Carriers:** Insulated boxes lined with 4 conditioned ice packs, used to carry 16–20 vials to sub-centres and outreach sessions. Maintains temperature for 48–72 hours.
*   **Voltage Stabilizer:** Essential for both the ILR and DF to prevent equipment damage from voltage fluctuations.

### 2. Arrangement of Vaccines in the ILR
Vaccines must **never** be placed directly on the floor of the ILR to prevent accidental freezing. They are arranged in the provided baskets based on their sensitivity to heat and freezing.

| Compartment | Temperature | Vaccine Types | Examples |
| :--- | :--- | :--- | :--- |
| **Bottom of Basket** (Coolest Part) | Cooler | **Heat-Sensitive Vaccines** | OPV, BCG, Measles, MR, JE, Rotavirus |
| **Top of Basket** (Relatively Warmer) | Warmer | **Freeze-Sensitive Vaccines** & **Diluents** | DPT, TT, DT, Hepatitis B, Pentavalent, PCV, IPV, and all vaccine diluents |

**Mnemonics to remember vaccine placement:**
*   **Freeze-Sensitive (Keep on TOP):** **P-H-D T-I-P** 
    *   **P**entavalent, **H**ep B, **D**PT, **T**T, **I**PV, **P**CV. *(Never freeze the P-H-D T-I-P!)*
*   **Heat-Sensitive (Keep on BOTTOM):** **O**ur **B**aby **M**akes **J**oyful **R**oars 
    *   **O**PV, **B**CG, **M**easles, **J**E, **R**otavirus.

### 3. Standard Operating Procedures (SOPs) for the Medical Officer
1.  **Temperature Monitoring:** Read and record the temperature on a chart **twice daily** (morning and evening, including holidays).
2.  **Stock Management Principles:**
    *   **EEFO (Earliest Expiry First Out):** Vaccines expiring first must be dispensed first.
    *   **FIFO (First In First Out):** If expiry dates are the same, the batch received first is utilized first.
3.  **Conditioning of Ice Packs:** Before placing frozen ice packs into a vaccine carrier, they must be left at room temperature until they "sweat" (beads of water form on the surface) and water can be heard splashing inside when shaken. This prevents freeze-sensitive vaccines from freezing inside the carrier.
4.  **Vaccine Vial Monitor (VVM) Checks:** Only dispatch vials with VVM Grade I or II (inner square is lighter than the outer circle). Discard any vials reaching Grade III or IV.
5.  **Defrosting:** The ILR and DF must be defrosted periodically whenever frost thickness exceeds **0.5 cm**, as excessive ice compromises cooling efficiency.

### 4. Open Vial Policy (2015 Guidelines)
To minimize vaccine wastage, opened multidose vials can be used for up to **28 days** across multiple sessions, provided the expiry date hasn't passed, VVM is intact, and cold chain is maintained.
*   **Applicable for:** OPV, DPT, TT, Hepatitis B, PCV, IPV, liquid Pentavalent.
*   **NOT Applicable for (Discard within 4 hours of reconstitution):** BCG, Measles, MR, JE, Rotavirus (lyophilized). 

### 5. Clinical Relevance
*   **The Shake Test:** If a freeze-sensitive vaccine (like DPT, Hep B, or Pentavalent) accidentally freezes, the aluminum adjuvant lattice breaks down. This causes the antigen to clump. If injected, this clumped vaccine causes **sterile abscesses** at the injection site (severe local reaction) and loses its immunizing potency. The "Shake Test" must be performed on any suspect vial alongside a deliberately frozen control vial to confirm safety.
*   **Diluent Safety:** Reconstituting a lyophilized vaccine (like BCG or Measles) with a diluent that is at room temperature instead of cold chain temperature (+2°C to +8°C) causes **Thermal Shock**, killing the live attenuated virus and rendering the vaccine completely useless. Diluents must be placed in the ILR at least 24 hours prior to the session.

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
