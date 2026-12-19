---
status: pending
tags: []
subject: Microbiology
topic: Hospital Infection Control
up: 459
---

# Air Surveillance

### Air Surveillance in Hospital Infection Control

**Purpose of Air Surveillance**
* To continuously monitor and evaluate the bacteriological quality of indoor air in critical hospital areas.
* To prevent Healthcare-associated infections (HAIs) transmitted via aerosols and droplet nuclei.
* To validate the efficacy of ventilation systems, HEPA filters, and disinfection protocols like fumigation or fogging procedures.

**Key Target Areas for Surveillance**
Routine air quality evaluation is strictly mandated for high-risk zones:
* Operation Theaters (OTs)
* Intensive Care Units (ICUs)
* Bone Marrow Transplant Units
* Isolation Wards
* Biosafety Cabinets and Microbiology Laboratories

> [!warning] Diagram Alert
> Flowchart of the four main air sampling methods used in hospital infection control depicting the mechanism of each device

**Methods of Air Sampling**
There are four primary methods used to evaluate the quality of air in hospital settings to detect the presence of airborne pathogens.

#### 1. Settle Plate Method (Sedimentation)
* **Principle:** Relies on the natural settling of bacteria-carrying particles onto the surface of a solid culture medium under the influence of gravity.
* **Procedure:** Standard Petri dishes containing suitable non-selective media (e.g., Blood Agar or Nutrient Agar) are left open and exposed to the ambient air for a specific duration (usually 1 hour).
* **Incubation:** The plates are then covered and incubated at 37°C for 24–48 hours.
* **Calculation:** The number of colonies is counted to determine the bacterial load settling over a given area in a given time.
* **Pros/Cons:** Very simple and inexpensive, but it only measures larger settling particles, missing the total volume of microscopic microorganisms suspended in the air. 

#### 2. Slit Sampler Method
* **Status:** Considered the **best method** for air surveillance.
* **Principle:** A known, specific volume of air is actively drawn through a narrow slit and directed onto a rotating agar plate.
* **Mechanism:** As the plate rotates at a controlled speed, the incoming air deposits particles uniformly across the culture medium.
* **Advantage:** Highly accurate for determining the exact concentration of bacteria per specific volume of air (quantitative analysis).

#### 3. Air Centrifuge Method
* **Principle:** Uses centrifugal force to separate particles from the air stream.
* **Mechanism:** Air is drawn into a rapidly spinning rotor. The centrifugal force throws the bacteria-carrying particles outward onto a flexible strip of culture medium lining the inner wall of the device.
* **Advantage:** Highly portable and efficient for detecting bacterial aerosols on the move.

#### 4. Impingement Sampler (Liquid Impinger)
* **Principle:** Air is drawn at a high velocity through a narrow jet and directed directly into a liquid collection medium (e.g., nutrient broth).
* **Mechanism:** The sudden change in direction forces suspended particles to be trapped in the liquid.
* **Follow-up:** The liquid is then cultured via serial dilution or plating to determine the microbial count.

---

**Mnemonic to remember the four Air Sampling Methods:**
**"S-S-I-A"** ➔ **S**urely **S**urgeons **I**nhale **A**ir!
* **S** = **S**ettle plate method
* **S** = **S**lit sampler (*Best method!*)
* **I** = **I**mpingement sampler
* **A** = **A**ir centrifuge

---

**Interpretation and Guidelines**
* The acceptable microbial load varies depending on the criticality of the hospital area.
* **Operation Theaters**: Demand ultra-clean air. High bacterial counts or the presence of specific opportunistic pathogens (e.g., *[[Staphylococcus aureus]]*, *Aspergillus species*, or *[[Pseudomonas aeruginosa]]*) dictate immediate corrective actions. Such actions include re-cleaning the OT, replacing compromised HEPA filters, or adjusting the air exchange rate.

**Table: Comparison of Common Air Sampling Methods**

| Method | Principle | Accuracy / Efficiency | Comments |
| :--- | :--- | :--- | :--- |
| **Settle Plate Method** | Gravity sedimentation | Low (qualitative / semi-quantitative) | Easiest, but measures settling particles only (misses fine suspended aerosols) |
| **Slit Sampler** | Air drawn through slit onto rotating agar | High (quantitative) | **Best method** for precise volume sampling and mapping colony distribution |
| **Air Centrifuge** | Centrifugal force onto agar strip | Moderate to High | Excellent portable device for spot-checking different zones |
| **Impingement Sampler** | Air impinged into liquid medium | High | Highly efficient for capturing small aerosols directly into a broth medium |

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
