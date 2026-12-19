---
status: pending
tags: []
subject: Physiology
topic: Body Temperature
up: 781
---

# Skin Temperature

### Core Temperature vs. Skin Temperature

The human body maintains a distinct thermal gradient between its deep internal organs and its outer surface shell. 

*   **[[Core temperature]]**: The temperature of the deep tissues of the body (e.g., brain, heart, liver, and abdominal organs) remains remarkably constant, usually within ±1°F (±0.6°C) of the normal 98.6°F (37°C), despite massive variations in external environmental conditions.
*   **Skin temperature**: In contrast, the temperature of the skin and subcutaneous tissues rises and falls in direct response to the temperature of the surroundings. 

> [!warning] Diagram Alert
> Line graph comparing the highly stable core body temperature versus the widely fluctuating skin temperature across varying environmental temperatures

| Feature | Core Temperature | Skin Temperature |
| :--- | :--- | :--- |
| **Stability** | Highly stable (±1°F) under physiological conditions. | Highly variable; fluctuates with the environment. |
| **Measurement Site** | Rectum, tympanic membrane, or sublingual. | Skin surface (e.g., axilla, extremities). |
| **Primary Function** | Protects vital organs and ensures optimal enzymatic and metabolic functions. | Acts as an adjustable heat radiator to regulate overall body heat loss. |

### The Skin as a Heat Radiator System

Skin temperature is the single most important variable determining the body's ability to lose heat to its surroundings. The skin controls heat dissipation primarily through the regulation of cutaneous blood flow.

*   **[[Cutaneous vasodilation]]**: When the body needs to lose heat, the [[Autonomic Nervous System|sympathetic nervous system]] decreases its tone, allowing the blood vessels in the skin to dilate. This brings warm blood from the core to the surface, raising the skin temperature and increasing heat loss to the environment.
*   **[[Cutaneous vasoconstriction]]**: In cold environments, sympathetic stimulation constricts the skin vessels. This minimizes blood flow to the surface, sharply lowering skin temperature to match the environment and creating a layer of tissue insulation that conserves internal heat.

#### Mechanisms of Heat Loss from the Skin
Heat is transferred from the skin to the external environment through four physical processes:

1.  **Radiation**: The human body radiates heat rays (infrared rays) in all directions. If skin temperature is greater than the temperature of surrounding objects, more heat is radiated away from the body than is received.
2.  **Conduction**: Heat is lost by direct contact with objects (e.g., a chair or bed) or to the air immediately surrounding the skin. 
3.  **Convection**: The removal of heat from the body by air currents. As air next to the skin is warmed by conduction, it rises and is replaced by cooler air.
4.  **Evaporation**: When the environmental temperature exceeds skin temperature, the body can only lose heat through the evaporation of sweat. 

> **Mnemonic for Heat Loss Mechanisms:**
> **R**eally **C**old **C**limates **E**xist
> **R**adiation, **C**onduction, **C**onvection, **E**vaporation

### Sensory Role of Skin in Thermoregulation

The skin is heavily populated with [[thermoreceptors]], which are specialized sensory nerve endings that detect temperature changes. 

*   The skin contains both cold receptors and warm receptors, though cold receptors are far more abundant.
*   These receptors send afferent signals through the spinal cord to the Adrenal Gland.
*   The anterior hypothalamus responds primarily to heat, initiating [[Sweating Mechanism|sweating]] and vasodilation. The posterior hypothalamus responds to cold, initiating shivering and vasoconstriction.

### Influence of Skin Temperature on the Hypothalamic Set Point

While the hypothalamus maintains the core temperature set point, sensory input from the skin significantly modulates when thermoregulatory responses activate. 

*   **Shifting the Shivering Threshold:** The skin temperature determines the specific set point at which shivering begins. 
*   If the skin is extremely cold, it sends strong signals to the brain that drive the hypothalamic thermostat to initiate shivering even if the core temperature is only slightly depressed. 
*   This serves as a highly effective **anticipatory mechanism**: the skin detects the cold environment and triggers [[Thermal protection of newborn#Heat Production|heat production]] *before* the critical core temperature has a chance to drop significantly.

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
