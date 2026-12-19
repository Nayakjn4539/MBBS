---
status: pending
tags: []
subject: Physiology
topic: Body Temperature
up: 787
---

# Heat Evaporation

### Mechanism of Heat Loss via Evaporation

Evaporation (or vaporization) is a critical mechanism of [[thermoregulation]] by which the body dissipates heat into the environment. When water evaporates from the body surface, it absorbs thermal energy (latent heat of vaporization), thereby cooling the body. At a comfortable room temperature (around 21°C), evaporation accounts for approximately 27% of total body heat loss. 

When the environmental temperature exceeds the body temperature, mechanisms like radiation, conduction, and convection actually cause the body to *gain* heat. Under these extreme conditions, evaporation becomes the *only* physiological means by which the body can rid itself of excess heat.

#### Types of Evaporative Water Loss

| Feature | Insensible Water Loss | Sensible Water Loss |
| :--- | :--- | :--- |
| **Definition** | Unregulated, continuous water loss without active sweating. | Actively regulated fluid secretion via sweat glands. |
| **Routes** | Respiratory tract (lungs) and passive diffusion through the skin and mucous membranes. | Secreted onto the skin surface by [[Sweat#Eccrine Sweat Glands\|eccrine sweat glands]]. |
| **Volume/Day** | Approximately 600–700 mL/day. | Varies drastically; up to several liters per hour during extreme heat stress or exercise. |
| **Contribution to Heat Loss** | ~2% via respiration at rest. | Major contributor during hyperthermic conditions. |

### Physiology of Sweating

Sweat glands are specialized tubular structures located in the dermis and [[epidermis]] that secrete fluid to facilitate evaporative heat loss.

*   **Innervation:** Sweat glands are unique because they are innervated by sympathetic postganglionic fibers that release **[[acetylcholine]]** (rather than [[norepinephrine]]) binding to [[muscarinic receptors]]. 
*   **Mechanism of Secretion:**
    1.  **Primary Secretion:** The deep glandular portion forms a primary protein-free secretion, similar in composition to [[Blood|blood plasma]] (but without the plasma proteins).
    2.  **Ductal Modification:** As the fluid travels up the duct towards the skin pore, [[sodium]] and chloride ions are reabsorbed.
*   **Effect of Flow Rate:** 
    *   *Low Flow Rate:* At rest or in cool environments, flow is slow. Most of the sodium chloride is reabsorbed, resulting in very dilute, watery sweat.
    *   *High Flow Rate:* During strong sympathetic stimulation (e.g., heavy exercise or severe heat), the fluid moves through the tubules too rapidly for complete reabsorption. Consequently, the sweat reaching the skin has a much higher concentration of sodium and chloride ions (up to 50–60 mEq/L) and can cause rapid electrolyte depletion.

> [!warning] Diagram Alert
> Anatomy of an eccrine sweat gland showing the deep glandular secretory coil and the straight duct where sodium and chloride reabsorption occurs, including its sympathetic cholinergic innervation

### Neural Regulation of Evaporative Heat Loss

The body's thermostat is located in the Adrenal Gland.
*   **Anterior Hypothalamus:** Contains the primary [[thermoreceptors]] (mostly warm-sensitive neurons). When the core or blood temperature rises above the normal set point (around 37°C), the anterior hypothalamus is stimulated.
*   **Efferent Response:** The hypothalamus triggers widespread [[cutaneous vasodilation]] (to bring heated blood to the skin surface) and intense sweating (to dissipate heat via evaporation). 
*   As the hypothalamic temperature crosses the precise threshold of 37°C, the rate of evaporative heat loss spikes dramatically.

### Factors Influencing the Efficiency of Evaporation

1.  **Humidity (Water Vapor-Pressure Gradient):** The most crucial external factor. For evaporation to occur, the surrounding air must be capable of absorbing moisture. High environmental humidity reduces the skin-to-environment gradient for water-vapor pressure, severely impairing evaporative heat loss. 
2.  **Convection (Air Currents):** Wind or a fan blows away the layer of humidified air directly in contact with the skin, replacing it with drier air and thereby dramatically increasing the rate of evaporation.
3.  **Clothing:** Loose clothing allows air circulation to facilitate evaporation, while heavy, impermeable clothing traps moisture and heat, promoting [[hyperthermia]].

### Applied Physiology: Heat Stress & [[Heatstroke]]

*   **[[Air Indices of Thermal Comfort|Heat Exhaustion]]:** Occurs when prolonged sweating leads to severe dehydration and hypovolemia. Blood flow is compromised, causing a drop in [[blood pressure]] and fainting (syncope), though thermoregulation is still partly functional.
*   **Heatstroke:** A medical emergency where the body's thermoregulatory mechanisms (including sweating) completely fail or are overwhelmed by the environment (e.g., 100% humidity above 94°F). 
    *   **Pathophysiology:** Because evaporation cannot occur in 100% humidity, core body temperature progressively rises to dangerous levels (105°F to 108°F or >41°C). 
    *   **Clinical Features:** Includes dizziness, abdominal distress, delirium, loss of consciousness, and potentially fatal tissue damage (especially in the brain). Sweating may paradoxically cease.
    *   **Management:** Rapid external cooling (e.g., cold-water bath, sponge cooling with blown cool air to artificially maximize evaporation) is required.

> **Mnemonic for Heat Loss Mechanisms:**
> **R**eally **C**ool **C**ats **E**vaporate
> *   **R**adiation (70%)
> *   **C**onduction
> *   **C**onvection
> *   **E**vaporation (27% at rest, but #1 during heat/exercise)

> **Mnemonic for Sweat Gland Innervation:**
> **S**weating is **S**ympathetic but **C**holinergic
> (*Normally, sympathetic nerves use norepinephrine, but sweat glands uniquely use acetylcholine!*)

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
