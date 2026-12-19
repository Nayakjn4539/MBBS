---
status: pending
tags: []
subject: Pediatrics
topic: Poisoning, Injuries And Acute Accidents
up: 549
---

# Drowning

### Drowning and Near Drowning

**Definitions**
*   **Drowning**: An asphyxial death resulting from submersion or immersion in a liquid. Traditionally defined as death occurring within 24 hours of a submersion accident. 
*   **Near Drowning**: Survival for at least 24 hours following an episode of submersion in a fluid medium.

### Epidemiology and Risk Factors
Drowning is the most common cause of accidental death in children in water-oriented societies and ranks as the leading cause of injury-related death for young children under 5 years of age. Globally, it is the 5th most common cause of death for children aged 5–9 years. 

*   **Age and Location**: 
    *   **Toddlers (1–4 years)**: At greatest risk. Mostly occurs in bathtubs and swimming pools.
    *   **Older children and adolescents**: Predominantly occurs in natural bodies of water (lakes, rivers, ponds) while swimming or boating.
*   **High-Risk Groups**: 
    *   Male gender.
    *   Children with underlying conditions such as [[epilepsy]] or autism.
    *   Populations in low-middle income countries (6-times higher drowning rates than high-income countries).

### Pathophysiology
The primary mechanism of injury in drowning is severe [[hypoxia]] leading to [[asphyxia]] and subsequent multiorgan damage. 

1.  **Initial Submersion**: As soon as water enters the mouth, it triggers reflex laryngospasm, causing the [[epiglottis]] to close over the airway.
2.  **Anoxia**: Without oxygen, the child rapidly loses consciousness.
3.  **Cardiac Compromise**: Hypoxia leads to [[bradycardia]], cardiac arrhythmias, [[cardiac arrest]], and eventually death. 
4.  **Pulmonary Injury**: Both fresh water and salt water are detrimental. Aspiration damages the [[alveoli]] and washes out [[Pulmonary Surfactant|surfactant]], resulting in profound [[Hemodynamic Pulmonary Edema|pulmonary edema]]. Note: There is no clinical evidence that the specific osmolality of the water (fresh vs. salt water) affects the ultimate probability of survival.
5.  **Neurological Injury**: The most critical and devastating complication of a near-drowning accident is anoxic-ischemic cerebral damage.

> [!warning] Diagram Alert
> flowchart showing the pathophysiological sequence of drowning from initial submersion and laryngospasm to hypoxia, cardiac arrhythmias, and anoxic-ischemic brain damage

### Clinical Management and Resuscitation

The single most important step in the treatment of a drowning victim is the immediate initiation of [[cardiopulmonary resuscitation]] (CPR) at the earliest possible opportunity.

**1. Immediate Resuscitation**
*   Provide 100% [[oxygen therapy]] at the highest concentration available as soon as possible.
*   Follow the standard ABC (Airway, Breathing, Circulation) sequence of pediatric advanced life support. 
*   Transfer immediately to a tertiary care facility equipped with a pediatric intensive care unit (PICU).

**2. Temperature Management**
[[Hypothermia]] is a frequent complication and plays a major role in the resuscitation timeline. 
*   Obtain a deep body core temperature reading (rectal or oesophageal) immediately.
*   **Core Temperature > 32°C**: External rewarming is usually sufficient.
*   **Core Temperature < 32°C**: Active core rewarming must be implemented.
*   **Crucial Resuscitation Rule**: *Never abandon resuscitation in a hypothermic drowning victim.* Cardiopulmonary resuscitation must be continued until the core temperature reaches at least 32°C or cannot be raised despite active measures. Favorable outcomes have been documented even after prolonged resuscitation in profoundly hypothermic children who drowned in cold water.

**3. Supportive Care**
*   Manage pulmonary edema with mechanical ventilation and positive end-expiratory pressure (PEEP) as needed.
*   Provide intense psychosocial support to the parents, as coping with the unexpected trauma is exceedingly difficult.

### Prognostic Indicators

Determining the prognosis of a near-drowning victim relies on the duration of anoxia and the response to initial resuscitation. 

*Mnemonic for Poor Prognostic Markers in Drowning:* **SINK**
*   **S**ubmerged for too long (> 3-8 minutes)
*   **I**ncurable / Persisting coma
*   **N**o gasp after 40 minutes of full CPR
*   **K**iller blood gases (Arterial pH < 7.0 and PO2 < 60 mmHg)

| **Parameter** | **Marker of Poor Prognosis** |
| :--- | :--- |
| **Submersion Time** | Submerged in water for > 3–8 minutes. |
| **Resuscitation Response** | No gasp after 40 minutes of full cardiopulmonary resuscitation. |
| **Neurological Status** | Persisting [[coma]]. |
| **Arterial Blood Gas** | Arterial blood pH < 7.0 despite adequate treatment. |
| **Oxygenation** | Arterial blood PO2 < 60 mmHg despite adequate treatment. |

### Prevention Strategies
Most drowning incidents are preventable. Successful community and individual interventions include:
*   Use of well-fitted life jackets.
*   Appropriate four-sided fencing around swimming pools.
*   Covering domestic water hazards (e.g., bathtubs, large buckets).
*   Close, uninterrupted parental supervision of young children near water bodies.
*   Prompt community training in first aid and basic life support.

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
