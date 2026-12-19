---
status: pending
tags: []
subject: Microbiology
topic: Hospital Infection Control
up: 439
---

# Non Ionizing Radiation for sterilization

# Non-Ionizing Radiation in Hospital Infection Control

### Overview of Non-Ionizing Radiation
[[Radiation Hazards\|Non-ionizing radiation]] is a physical method of [[Epilation Forceps#Sterilization|sterilization]] and disinfection used widely within healthcare facilities and laboratories. Unlike ionizing radiation, it lacks the energy to completely remove an electron from an atom or molecule. Instead, it relies on altering molecular structures or generating heat. 

The two primary forms of non-ionizing radiation used in microbiology and medical settings are **[[Radiation Carcinogenesis|Ultraviolet (UV) radiation]]** and **Infrared radiation**.

---

### 1. Ultraviolet (UV) Radiation

UV radiation is a highly utilized, cold method for surface and air disinfection. 

#### A. Physical Properties
*   **Wavelength:** The recommended and most effective bactericidal dose falls within the 240–300 nm wavelength (optimal marked bactericidal activity is between 240 to 280 nm).
*   **Penetrating Power:** Extremely poor. It *cannot* penetrate glass, water, dirt films, or opaque materials. Its use is strictly restricted to direct line-of-sight surface and air exposure. 

#### B. Mechanism of Action
*   It induces molecular damage by interfering with [[DNA replication]].
*   It causes the denaturation of bacterial proteins.

#### C. Spectrum of Activity
*   **Highly Susceptible:** Most vegetative bacteria.
*   **Variably Susceptible:** Various viruses.
*   **Highly Resistant:** [[Spores#Bacterial Spores|Bacterial spores]] (therefore, UV radiation is *not* considered a reliable sporicidal agent or chemical sterilant).

#### D. Clinical and Laboratory Uses
Because of its poor penetrability, UV radiation is strictly used for the disinfection of clear surfaces and air within enclosed spaces. Standard applications include:
1.  Operation theaters (OTs)
2.  Bacteriological laboratories
3.  Laminar flow hoods and biosafety hoods
4.  Hospital corridors
5.  Water treatment (for clear, running water)

#### E. Health Hazards and Precautions
*   **Hazards:** Direct exposure is highly harmful to humans. It causes severe burns to the skin and inflicts damage to the eyes (e.g., photokeratitis).
*   **Precautions:** Areas undergoing UV disinfection must be completely closed off. UV lamps must be switched off immediately after use and must *never* be active when healthcare personnel are present in the room.

---

### 2. Infrared Radiation

Infrared radiation is a form of thermal non-ionizing radiation.

#### A. Mechanism of Action
*   It destroys microorganisms by generating intense heat at the surface of the targeted object.

#### B. Clinical Uses
*   It is specifically utilized for the rapid mass sterilization of pre-packaged medical items.
*   Most commonly used for the sterilization of syringes and catheters.

---

### Summary Comparison Table

| Feature | Ultraviolet (UV) radiation | Infrared radiation |
| :--- | :--- | :--- |
| **Primary Mechanism** | Interference with DNA replication and bacterial proteins | Thermal destruction via heat |
| **Penetrating Power** | Very low (blocked by glass and dirt films) | Low to Moderate |
| **Effect on Spores** | Not reliably sporicidal | Sporicidal at sufficient temperatures |
| **Major Applications** | Operation theaters, laminar flow hoods, water treatment | Syringes, catheters |
| **Human Toxicity** | Damages skin and eyes | Thermal burns upon direct contact |

---

> [!warning] Diagram Alert
> Flowchart demonstrating the standard operating protocol for using UV radiation in an operation theater, starting from room clearing, UV lamp activation, minimum 30-minute exposure time, to UV lamp deactivation before personnel reentry.

---

### Quick Review Mnemonic

To easily remember the primary applications of UV radiation in infection control, use the mnemonic **"OWL'S LAB"**:

*   **O** - Operation theaters
*   **W** - Water treatment
*   **L** - Laminar flow hoods
*   **S** - Surfaces (clean, clear surfaces only)
*   **LAB** - Bacteriological laboratories & biosafety hoods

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
