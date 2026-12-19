---
status: pending
tags: []
subject: Anesthesia
topic: Breathing Systems
up: 68
---

# Mapleson F

# Mapleson F Circuit (Jackson-Rees Modification)

The **Mapleson F circuit**, universally known as the **Jackson-Rees modification**, is a highly tested and clinically significant semi-open breathing system. It was designed by adding a reservoir (breathing) bag with an adjustable pressure-limiting (APL) or overflow valve to the expiratory end of the Mapleson E (Ayre's T-piece) circuit. This simple yet brilliant modification allowed for both controlled ventilation and the scavenging of waste anesthetic gases.

### Core Anatomy and Components
Unlike complex circle systems, the Mapleson F is elegantly simple and lacks certain components, which defines its physiological behavior:
*   **Fresh Gas Inlet (FGI):** Located near the patient end (specifically, at the T-piece junction).
*   **Corrugated Breathing Tube:** Acts as a reservoir for gases and a conduit for expiration. 
*   **Reservoir Bag:** Added to the distal end of the expiratory tube, distinguishing it from the Mapleson E. 
*   **APL / Overflow Valve:** Located at the *tail* of the reservoir bag, allowing venting of exhaled and excess fresh gas.
*   ***Absences:*** It contains **no unidirectional valves** and **no chemical carbon dioxide absorbent (soda lime)**.

### Physiological Mechanism & Gas Flow
Because the Mapleson F lacks unidirectional valves and CO2 absorbents, there is no clear anatomical separation between inspired and expired gases. 

*   **During Spontaneous Ventilation:** Exhaled gases pass down the expiratory limb and mix with fresh gases. During the expiratory pause, the high continuous Fresh Gas Flow (FGF) pushes the exhaled CO2-rich gases down the tube and out through the overflow valve. With the next inspiration, the patient inhales a mixture of fresh gas and whatever gas remains in the expiratory limb. 
*   **Prevention of Rebreathing:** Rebreathing is prevented purely by washing out the circuit with a very high FGF. If the FGF is too low, the patient will re-inhale their own expired CO2, leading to hypercapnia.

### Clinical Indications
*   **Pediatric Anesthesia:** This is the *most commonly used* pediatric semi-closed circuit. It is the gold standard for children **under 6 years of age** or weighing **less than 20 kg**. 
*   **Patient Transport:** Frequently utilized for providing controlled ventilation during the transport of tracheally intubated patients (e.g., from the OR to the ICU).

### Fresh Gas Flow (FGF) Requirements
To prevent rebreathing, the anesthetist must meticulously calculate the FGF based on the patient's Minute Volume (MV). 

| Ventilation Mode | Required Fresh Gas Flow (FGF) | Clinical Rationale |
| --- | --- | --- |
| **Spontaneous Ventilation** | 2 to 3 times Minute Volume <br> *(2.5 × MV is a standard benchmark)* | <ul><li>High flow is needed to push the exhaled dead-space and alveolar gas out of the distal overflow valve during the expiratory pause.</li></ul> |
| **Controlled Ventilation** | 1.5 to 2 times Minute Volume <br> *(or commonly 2 × MV)* | <ul><li>Positive pressure squeezes the bag, venting a mixture of fresh and alveolar gas. Less flow is needed compared to spontaneous breathing, but it remains highly dependent on strict FGF rules to avoid hypercapnia.</li></ul> |

*Note: Minute Volume (MV) = Tidal Volume (Vt) × Respiratory Rate (RR).*

### Advantages and Disadvantages

**Advantages:**
*   **Minimal Airway Resistance:** The absence of unidirectional valves and heavy CO2 absorbent canisters makes the work of breathing exceptionally low, which is absolutely critical for pediatric patients whose respiratory muscles fatigue easily.
*   **Minimal Dead Space:** Ideal for small tidal volumes in neonates and infants.
*   **Versatility:** Functions effectively for both spontaneous and controlled ventilation.
*   **Physical Properties:** It is inexpensive, lightweight, easily sterilized, and simple to reposition during surgery.

**Disadvantages:**
*   **High FGF Requirement:** It is highly uneconomical. The high gas flows waste volatile anesthetics and oxygen.
*   **Heat and Moisture Loss:** Because high flows of dry, cold compressed gas are constantly washing through the system, there is no conservation of heat or humidity. *Explanation:* This can lead to hypothermia and drying of airway secretions in pediatric patients unless an in-line heated humidifier is utilized.
*   **Barotrauma Risk:** If the distal overflow valve/APL valve at the tail of the bag is accidentally occluded or twisted, pressure will rapidly build up in the valveless circuit, leading to dangerous high airway pressures and pneumothorax (barotrauma).
*   **Theater Pollution:** Due to high flows, scavenging waste anesthetic gases can be challenging, increasing ambient operating room pollution.

### Memory Aid: The "4 F's" of the Mapleson F

**F** - **F**or little **F**olks *(Indicated for kids < 6 yrs or < 20 kg)*.
**F** - **F**luid bag added *(It is simply an Ayre's T-piece with a breathing bag added)*.
**F** - **F**ast flows required *(Needs 2-3x MV to prevent CO2 rebreathing)*.
**F** - **F**ree of valves *(No unidirectional valves = minimal resistance)*.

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
