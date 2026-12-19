---
status: pending
tags: []
subject: Microbiology
topic: Hospital Infection Control
up: 436
---

# Filtration of Air

### Principles of Air Filtration
Filtration of air is an excellent physical method of [[Epilation Forceps#Sterilization|sterilization]] and disinfection to remove airborne microorganisms (such as bacteria, fungal spores, and viruses) and particulate matter. It is a crucial component of hospital infection control to deliver clean, bacteria-free air to specific medical and laboratory environments.

> [!warning] Diagram Alert
> schematic representation of laminar air flow system showing hepa filtration

### Types of Air Filters

*   **Surgical masks**: The simplest form of air filtration used routinely in hospitals. They allow air to pass in but keep microorganisms out, protecting both the healthcare worker and the patient.
*   **Membrane filters (0.8 µm)**: Porous filters with a pore size of 0.8 µm are specifically utilized to remove airborne microorganisms in clean rooms and for the production of bacteria-free gases.
*   **HEPA filter (High-Efficiency Particulate Air)**: The most widely used high-grade filter in medical settings. It consists of random mats of materials (like fiberglass) that capture particles throughout the depth of the filter.
*   **ULPA filter (Ultra-Low Particulate Air)**: An advancement over HEPA, capable of catching even smaller particles like ultra-fine dust, pollen, mold, and minute bacteria.

### Specifications of High-Grade Filters

| Filter Type | Minimum Particle Size Captured | Efficiency of Filtration | Primary Target |
| :--- | :--- | :--- | :--- |
| **HEPA filter** | 0.3 µm or larger | 99.97% | Standard operating rooms, safety cabinets |
| **ULPA filter** | 0.12 µm or larger | 99.999% | Ultra-clean environments, specialized isolation |

> **Mnemonic:** 
> To remember the efficiency and size specifications, use **"HEPA has 3s, ULPA has 5 and 12"**:
> *   **HEPA**: **3** nines in efficiency (99.97%), size is 0.**3** µm.
> *   **ULPA**: **5** nines in efficiency (99.999%), size is 0.**12** µm.

### Clinical and Laboratory Applications

1.  **Laminar airflow systems**: Used extensively in microbiology laboratories and modern operation theaters to maintain a unidirectional, continuous flow of highly filtered air, sweeping away contaminants.
2.  **Biological safety cabinets**: Equipment used to safely handle infectious clinical specimens. 
    *   In **Biosafety Level 3** (BSL-3) and BSL-4 facilities, both supply and exhaust HEPA filters are strictly mandated to prevent the release of lethal aerosolized pathogens (e.g., *[[Mycobacterium tuberculosis]]*).
3.  **Airborne precautions**: Utilized for patients with highly infectious respiratory diseases. These patients are confined to an airborne infection isolation room equipped with HEPA filters, adequate ventilation, and a negative pressure facility.

### Acceptable Limits of Air Contamination
Regular monitoring of hospital air is required to ensure the efficacy of the filtration systems. The upper limits of the bacterial count (bacteria-carrying particles) in various hospital zones are strictly defined:
*   **General operation theater**: Maximum 10 particles per cubic feet.
*   **Neurosurgery operation theater**: Maximum 1 particle per cubic feet.
*   **Offices and general hospital zones**: Maximum 50 particles per cubic feet.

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
