---
status: pending
tags: []
subject: Physiology
topic: Body Temperature
up: 796
---

# Heatstroke

### Definition and Overview
Heatstroke is a severe and life-threatening condition of extreme [[hyperthermia]] that occurs when the body's thermoregulatory mechanisms are overwhelmed by environmental heat or excessive endogenous heat production. When the core body temperature rises beyond a critical thresholdâ€”typically into the range of 105Â°F to 108Â°F (40.5Â°C to 42.2Â°C)â€”the condition can rapidly lead to irreversible tissue damage or death. 

### Classification of Heatstroke
Heatstroke is traditionally categorized into two primary forms based on the precipitating cause:
1. **Classical heatstroke**: Typically affects the elderly or individuals with compromised thermoregulatory capacities during prolonged exposure to extremely hot environmental temperatures.
2. **Exertional heatstroke**: Occurs in healthy individuals (e.g., soldiers, athletes) performing heavy physical work in hot and humid environments. During strenuous exercise, tissue oxygenation and oxygen consumption can increase up to 20-fold, injecting tremendous amounts of heat into the internal body tissues.

### Pathophysiology
The genesis of heatstroke involves a vicious cycle of heat accumulation and the failure of normal physiological cooling mechanisms:
* **Environmental Constraints:** A person can withstand dry heat up to 130Â°F for hours due to evaporative cooling. However, in 100% humidity or water, the body cannot dissipate heat efficiently, and core temperature begins to rise when the environment exceeds 94Â°F (or as low as 85Â°F-90Â°F during heavy physical labor). Humidity drastically reduces the skin-to-environment gradient for water-vapor pressure, thereby severely impairing evaporation.
* **Thermoregulatory Failure:** As body temperature escalates, the hypothalamic temperature-regulating centers begin to fail, preventing appropriate compensatory responses. 
* **Metabolic Vicious Cycle:** Elevated core temperature approximately doubles the rate of all intracellular chemical reactions, liberating even more endogenous heat, which further raises the body temperature.
* **Circulatory shock:** Profuse sweating (before the eventual failure of sweat glands) causes excessive loss of fluid and [[Normal maintenance fluid and electrolyte requirements|electrolytes]], which can precipitate hypovolemia and circulatory shock.

> [!warning] Diagram Alert
> Flowchart detailing the vicious cycle of heat production, failure of thermoregulatory mechanisms, and the progression to circulatory shock in heatstroke

### Clinical Features
The presentation of heatstroke represents a medical emergency. The classic triad of heatstroke includes:
1. **Severe Hyperthermia**: Rectal temperature â‰¥ 106Â°F (41.1Â°C).
2. **Neurological deficits**: Manifesting as dizziness, delirium, confusion, convulsions, and progressing rapidly to loss of consciousness or [[coma]].
3. **Hot and Dry Skin**: The absence of sweating (anhidrosis) is a hallmark of late-stage or classical heatstroke, as the thermoregulatory system completely breaks down.

Other associated symptoms include:
* Abdominal distress and vomiting.
* [[Tachycardia]] and shallow, rapid breathing.
* Muscle cramping.

*Mnemonic for Heatstroke Signs:* **HOT CNS**
* **H**yperthermia (> 105Â°F)
* **O**rgan damage (liver, kidneys)
* **T**achycardia 
* **C**oma / Confusion
* **N**o sweating (dry, hot skin)
* **S**hock / Seizures

### Pathological Findings and Complications
Extreme hyperthermia is exceedingly damaging to body tissues. Pathological consequences include:
* **Cellular Destruction**: Causes parenchymatous degeneration of cells throughout the body and local hemorrhages. 
* **Brain Damage**: The brain is highly vulnerable. Neuronal cells destroyed by heat are never replaced, leading to permanent neurological deficits.
* **Multi-Organ Failure**: Severe damage extends to the liver, kidneys, and skeletal muscle. Organ failure may not immediately cause death but can be fatal several days after the initial heatstroke event.

### Management and Treatment
Because heatstroke can be fatal within minutes, immediate and aggressive intervention is required. 
* **Rapid Cooling**: The primary goal is to reduce the core temperature immediately. Techniques include:
  * Removing all clothing.
  * Total immersion in a cold-water bath or crushed ice mush.
  * Continual sponging or spraying of the skin with cool water while using a fan to maximize evaporative cooling.
* **Pharmacological Support**: Rapid cooling (like an ice bath) often induces uncontrollable shivering, which paradoxically increases heat production. Intravenous muscle relaxants may be administered to suppress shivering.
* **Hydration and Resuscitation**: Prompt administration of intravenous fluids to correct dehydration and hypovolemia, while maintaining a patent airway to prevent further complications.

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
