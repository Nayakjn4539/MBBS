---
status: pending
tags: []
subject: Pediatrics
topic: Immunization
up: 184
---

# Vaccine Storage and cold chain

### Cold Chain and Vaccine Storage

Cold chain refers to the system of transporting, storing, and distributing vaccines in a potent state at a recommended temperature from the point of manufacture to the point of use. Maintenance of the cold chain is critical because vaccine potency, once lost, cannot be restored. 

The primary components of the cold chain include:
*   Personnel trained in vaccine distribution.
*   Storage and transport equipment.
*   Maintenance of temperature equipment.
*   Monitoring tools.

### Temperature and Light Sensitivity of Vaccines
Different vaccines have varying susceptibilities to environmental factors.

*   **Heat injury:** Primarily affects live vaccines such as [[Poliomyelitis|oral polio vaccine]] (OPV), MMRV vaccine, [[varicella vaccine]], and [[BCG vaccine]].
*   **Cold injury (Freezing):** Damage from freezing is more common than assumed and affects killed or toxoid vaccines. These include all "T" vaccines (DT vaccine, TT vaccine, DTwP vaccine, DTaP vaccine, Td vaccine), as well as [[hepatitis B vaccine]], and inactivated polio vaccine (IPV).
*   **Light sensitivity:** Exposure to UV light degrades the BCG vaccine, measles vaccine, and MMR vaccine.

> **Mnemonic for Cold/Freeze Sensitive Vaccines:**
> **"Don't Freeze The Thick Liquids & B-virus"**
> **D**, **T** (DPT, DT, TT, Tdap), **L**iquid Polio (IPV), **B**-virus (Hepatitis B). Keep them away from the freezer!

### Cold Chain Storage Equipment

Various equipment is utilized depending on the required storage capacity and the level of the distribution chain.

| Equipment | Operating Temperature | Storage Capacity and Use |
| :--- | :--- | :--- |
| **Deep freeze** | –15°C to –25°C | Stores [[OPV]] for up to 3 months. |
| **Ice lined refrigerator (ILR)** | +2°C to +8°C | Used where power supply is intermittent. Stores BCG vaccine, [[DPT vaccine]], MMR vaccine, and hepatitis B vaccine for 3 months. |
| **Cold box** | +2°C to +8°C | Holds all vaccines for transport or temporary storage in case of power failure (can hold up to 200 ice packs). |
| **Vaccine carrier** | +2°C to +8°C | Portable insulated box used to carry all vaccines for up to 12 hours during field operations. |

**Loading a vaccine carrier:** Place ice packs on all 4 sides, place the vaccines in a plastic bag in the center, place a foam pad on top, and tightly close the lid. The carrier wall should be a minimum of 2 inches thick, and a thermometer must be kept inside.

### Domestic Refrigerator in Office Practice
While purpose-built vaccine refrigerators are ideal due to external temperature displays, auto-defrost, and alarms, domestic refrigerators are often used in office practice. The temperature must be maintained at +2°C to +8°C in the main compartment and –5°C to –15°C in the freezer.

**Standard Arrangement of Vaccines:**
*   **Freezer compartment:** OPV
*   **Top shelf:** BCG vaccine, measles vaccine, and MMR vaccine
*   **Middle shelf:** DPT vaccine, Tdap vaccine, TT vaccine, [[Childhood Immunization Programme|IPV]], [[typhoid vaccine]], pneumococcal conjugate vaccine (PCV), [[rotavirus vaccine]], and [[HPV vaccine]]
*   **Lower shelf:** Hepatitis B vaccine and varicella vaccine
*   **Crispator (bottom drawers):** Diluents 
*   **Baffle tray / Door shelves:** Kept completely empty (no vaccines should be stored here as they get warm faster).

**Best Practices for Office Refrigerators:**
*   Keep the refrigerator away from direct sunlight or heat sources.
*   Maintain a gap of 4 cm from the walls of the refrigerator to allow free air circulation.
*   Increase coolness reserves by keeping gel packs or ice packs inside.
*   In the event of a power failure of <4 hours, keep the doors closed. If the failure is prolonged, transfer vaccines to a cold box with ice packs.

### Temperature Monitoring Tools

**[[Cold Chain Equipment and Maintenance|Vaccine Vial Monitor]] (VVM)**
The Vaccine Vial Monitor is a time- and temperature-sensitive colored label (found on the cap or side of the vial) that indicates the cumulative heat exposure the vial has sustained. It is widely used for OPV and increasingly available for all vaccines. VVMs indicate heat damage but do *not* indicate cold/freeze injuries.

*Interpretation of the VVM:*
*   **Usable:** The inner square is white or lighter than the outer circle. The vaccine can be used (if before the expiry date).
*   **Discard:** The inner square matches the color of the outer circle or is darker than the outer circle. The vaccine must be discarded.

> [!warning] Diagram Alert
> Flowchart or visual depiction showing the four stages of a Vaccine Vial Monitor (VVM) color change from a light inner square to a dark inner square

**Freeze Watch Indicators**
These are highly useful for monitoring cold-sensitive vaccines (like DPT vaccine and hepatitis B vaccine). It consists of a small red vial encased in plastic. The red vial bursts if the temperature drops to 0°C or below for more than 1 hour, indicating that the vaccines may have been irreversibly damaged by freezing. 

### Time Limits After Reconstitution
Once a lyophilized (freeze-dried) vaccine is reconstituted with its diluent, its shelf life decreases drastically, and it becomes prone to contamination. 

| Vaccine Type | Maximum Time Limit After Reconstitution |
| :--- | :--- |
| MMRV vaccine, varicella vaccine, DTaP vaccine, [[pentavalent vaccine]] | 30 minutes |
| [[Yellow fever vaccine]] | 1 hour |
| Measles vaccine, MMR vaccine | 4 to 6 hours |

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
