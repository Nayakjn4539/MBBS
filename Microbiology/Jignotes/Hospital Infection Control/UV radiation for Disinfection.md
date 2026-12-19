---
status: pending
tags: []
subject: Microbiology
topic: Hospital Infection Control
up: 449
---

# UV radiation for Disinfection

### Ultraviolet (UV) Radiation for Disinfection

**[[Occupational Hazards|Ultraviolet radiation]]** is a form of **non-ionizing radiation** extensively utilized in **hospital infection control** to reduce the microbial burden on surfaces and in the air of enclosed clinical spaces. 

#### Mechanism of Action
* **Wavelength:** The recommended and most lethal bactericidal dose of UV light falls within the wavelength range of **240 to 280 nm** (commonly cited as 250–300 nm). 
* **Target:** It primarily targets the **[[nucleic acids]]** of microorganisms.
* **Pathogenesis:** UV rays interfere with **[[DNA replication]]** by inducing the formation of lethal *thymine dimers* within the microbial **[[DNA]]**, causing fatal mutations. It also contributes to the denaturation of **bacterial proteins**.

> [!warning] Diagram Alert
> mechanism of UV radiation causing thymine dimers in bacterial DNA

#### Spectrum of Antimicrobial Activity
* **Vegetative bacteria**: Most vegetative forms are highly susceptible to UV radiation.
* **Viruses**: Exhibit variable susceptibility depending on the viral structure.
* **[[Spores#Bacterial Spores|Bacterial spores]]**: Highly resistant. UV radiation is generally *not* considered a sporicidal agent.

#### Applications in Healthcare Settings
Due to its mechanism, UV radiation is primarily reserved for disinfecting clean surfaces and purifying air in sterile zones. 

*Mnemonic to remember the uses of UV Radiation:* **OWL**
* **O** - **Operation theaters** (disinfection of air and clean surfaces)
* **W** - **Water treatment** 
* **L** - **Laminar flow hoods** and **Biosafety cabinets** (in the **microbiology laboratory**)
* *Other uses:* Disinfection of **hospital corridors** and enclosed wards.

#### Limitations
| Characteristic | Description |
| :--- | :--- |
| **Penetrating Power** | Extremely poor. UV rays cannot penetrate **glass**, **dirt films**, or turbid water. It only disinfects areas where the light directly falls (line-of-sight). |
| **Organic Matter** | Ineffective if surfaces are covered with organic debris or dirt. The object must be mechanically cleaned prior to UV exposure. |
| **Efficacy** | Cannot reliably eradicate **endospores**. |

#### Safety Hazards and Precautions
* **Tissue Damage:** UV radiation is highly toxic to human tissues. It burns the **skin** and causes severe damage to the **eyes** (e.g., photokeratitis).
* **Usage Protocol:** UV lamps must strictly be used in unoccupied spaces. The area must be closed off during irradiation, and the lamps must be switched off immediately after use and before healthcare personnel enter the room.

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
