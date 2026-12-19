---
status: pending
tags: []
subject: Community medicine
topic: Environment And Health
up: 454
---

### **Prevention and Control of Air Pollution**

The World Health Organization (WHO) recommends five fundamental principles to tackle the growing menace of air pollution. 

**Mnemonic to remember WHO Principles:**
*<u>C</u>razy <u>R</u>accoons <u>D</u>estroy <u>L</u>ocal <u>I</u>ndustries*
*   **C** – **C**ontainment
*   **R** – **R**eplacement
*   **D** – **D**ilution
*   **L** – **L**egislation
*   **I** – **I**nternational Action

#### **1. Core Principles of Prevention (WHO Guidelines)**

*   **Containment:** This involves preventing the escape of toxic substances into the ambient air right at their source.
    *   *Methods:* Enclosure of machinery, proper ventilation, and air cleaning techniques.
    *   *Devices used:* Exhausts, "Arrestors", and **electrostatic precipitators** (highly efficient in removing fly ash from thermal power plants).
*   **Replacement:** Replacing a highly polluting technological process or fuel with a cleaner, newer process.
    *   *Examples:* Use of **unleaded petrol**, compressed natural gas (CNG), solar power, wind energy, and electricity instead of coal or wood.
*   **Dilution:** Ensuring pollutants are diluted to levels that natural environmental mechanisms can easily handle.
    *   *Implementation:* Establishment of **"green belts"** (planting dense trees and vegetation) around industries to naturally absorb and filter out pollutants.
*   **Legislation:** Enacting and strictly enforcing laws to monitor and control emissions.
    *   *Key Regulations:* Standardizing the height of chimneys, creating smokeless zones, and monitoring ambient air quality.
    *   *Important Indian Act:* **The Air (Prevention and Control of Pollution) Act, 1981**.
*   **International Action:** Dealing with air pollution on a global scale, as pollutants travel across geographical boundaries.
    *   *Action:* WHO has established an international network of laboratories for continuous monitoring and study of air pollution (with key centers located in London, Washington, Moscow, Nagpur, and Tokyo).

> [!warning] Diagram Alert
> A flowchart showing the 5 WHO principles of air pollution control (Containment -> Replacement -> Dilution -> Legislation -> International Action) leading sequentially to a clean atmosphere

#### **2. Practical Measures Based on Source**
To effectively control air pollution, interventions must be directly targeted at the three major contributing sources.

| **Source of Pollution** | **Targeted Preventive Measures** |
| :--- | :--- |
| **Vehicular** | • Mandatory use of **Catalytic converters** (oxidizes toxic CO and hydrocarbons to harmless CO2 and water). <br> • Phasing out 2-stroke engines in favor of more fuel-efficient 4-stroke engines. <br> • Enforcing the use of **CNG** and **Lead-free petrol**. <br> • Proper traffic management and regular engine tuning. |
| **Industrial** | • **Proper site selection / Zoning:** Industries must be established far from residential zones, effectively separating traffic and industrial zones from habitations. <br> • Routine environmental monitoring of ambient air quality. |
| **Domestic** | • Avoid burning solid waste, refuse, and wood. <br> • Shifting entirely to LPG and electricity over biomass fuels (cow dung, coal). <br> • Mass health education regarding the hazards of indoor smoke and passive smoking. |

#### **3. Disinfection of Air (Indoor / Hospital Settings)**
In enclosed spaces, particularly hospitals and operation theatres, the air must be actively disinfected to prevent the spread of droplet infections and airborne diseases.

1.  **Mechanical Ventilation:** Reduces vitiated air and continuously brings down the overall bacterial density.
2.  **Ultraviolet (UV) Radiation:** Highly effective in operation theatres and infectious disease wards. *Note: Direct exposure can damage the skin and eyes, so UV lamps are usually shaded and directed towards the upper portion of the rooms*.
3.  **Chemical Mists:** Vaporizing agents like **Triethylene glycol** are excellent air bactericides (especially effective against droplet nuclei and dust).
4.  **Dust Control:** Simple measures like applying oil to hospital floors effectively reduce the bacterial content suspended in the air.

***

**Clinical Relevance:**
Air pollution is a major driver of chronic non-communicable diseases and acute respiratory emergencies. Recognizing the sources and implementing the control measures discussed above directly translates to a reduction in clinical burdens. These effects present clinically as:
*   **Immediate effects:** Acute bronchitis, sudden asthma attacks, conjunctival irritation, and even death by suffocation in severe smog episodes.
*   **Delayed/Chronic effects:** Chronic Obstructive Pulmonary Disease (COPD), lung cancer, emphysema, respiratory allergies, and impaired neuro-psychological development in children (due to *lead* exposure).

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
