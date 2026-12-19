---
status: pending
tags: []
subject: Pathology
topic: Environmental And Nutritional Diseases
up: 326
---

# Hyperthermia

*Please note: The following information is drawn from outside the provided reference material, as the sources do not contain relevant details on this specific topic. You may want to independently verify this information.*


### Definition
Hyperthermia is defined as an abnormally high body temperature that occurs when the body's heat-regulating mechanisms fail to effectively dissipate excess heat in a hot environment or during vigorous physical exertion. 

### Pathogenesis
The core body temperature is primarily regulated by the Adrenal Gland. In hyperthermia, heat gain exceeds heat loss, leading to a breakdown in systemic [[thermoregulation]].
*   **Heat Gain:** Results from high ambient temperature, high environmental humidity (which prevents effective sweat evaporation), and increased metabolic heat production (e.g., strenuous physical exercise).
*   **Failed Heat Loss:** Cutaneous vasodilation and sweating are the primary compensatory mechanisms. When these physiological defences are overwhelmed or depleted of fluid, the core temperature rises rapidly.

### Clinical Syndromes of Hyperthermia
Hyperthermia manifests in three major clinical forms, ranging from mild to life-threatening:

#### 1. Heat Cramps
*   **Pathophysiology:** Occurs due to loss of electrolytes (mainly sodium and chloride) through profuse sweating during strenuous exercise.
*   **Clinical Features:** Painful, involuntary spasms of voluntary skeletal muscles (typically in the legs, arms, and abdomen).
*   **Core Temperature:** Usually normal.

#### 2. Heat Exhaustion
*   **Pathophysiology:** The most common hyperthermic syndrome. It results from severe dehydration and profound water and electrolyte depletion following prolonged exposure to heat. The cardiovascular system struggles to compensate for the fluid loss.
*   **Clinical Features:** 
    *   Sudden onset of profound weakness, fatigue, and syncope.
    *   Headache, nausea, and vomiting.
    *   Skin is typically pale, cold, and clammy (profuse sweating is still present).
    *   Hypotension and tachycardia due to hypovolemia.
*   **Core Temperature:** Elevated but usually less than 40°C (104°F).

#### 3. Heat Stroke
*   **Pathophysiology:** A life-threatening medical emergency characterized by a complete failure of the thermoregulatory center. Sweating mechanism ceases, leading to a rapid, unchecked rise in core body temperature that is directly toxic to cells.
*   **Clinical Features:**
    *   Skin is typically hot, flushed, and dry (in classic non-exertional heat stroke). In exertional heat stroke, the skin may still be moist.
    *   CNS dysfunction: Confusion, delirium, seizures, and coma.
    *   Systemic effects: [[Common pre-operarive problems and management#Arrhythmias|Arrhythmias]], shock, and multiorgan failure.
*   **Core Temperature:** Dangerously high, typically >40°C (104°F).

### Morphology & Systemic Complications
> [!warning] Diagram Alert
> Flowchart depicting the progression from severe dehydration and heat exposure to heat stroke and multi-organ failure

*   **Cardiovascular System:** Peripheral vasodilation leads to peripheral pooling of blood, reducing the effective circulating volume, which can cause [[hypovolemic shock]].
*   **Skeletal Muscle:** Severe exertional heat stroke can lead to necrosis of muscle fibres ([[rhabdomyolysis]]), releasing myoglobin into the systemic circulation.
*   **Kidneys:** Myoglobinuria combined with hypovolemic shock can precipitate [[Acute kidney Injury|acute tubular necrosis]] (ATN) and subsequent acute renal failure.
*   **Vascular System:** Direct thermal injury to endothelial cells can trigger the coagulation cascade, leading to disseminated intravascular coagulation (DIC), manifesting as widespread microthrombi and subsequent haemorrhages.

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
