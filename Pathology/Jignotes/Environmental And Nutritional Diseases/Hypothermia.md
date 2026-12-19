---
status: pending
tags: []
subject: Pathology
topic: Environmental And Nutritional Diseases
up: 325
---

# Hypothermia

*Disclaimer: The detailed clinical and morphological features of environmental hypothermia presented below include information from outside the provided sources and should be independently verified. The concepts regarding therapeutic hypothermia and transfusion-associated hypothermia are directly supported by the provided text.*

### Hypothermia

#### Definition
**Hypothermia** is defined as an abnormal drop in the core body temperature below 35°C (95°F). It occurs when the body's mechanisms for [[thermoregulation]] fail to produce enough heat to counteract cold environmental stress or systemic derangements. 

#### Aetiopathogenesis and Risk Factors
*   **Environmental Exposure**: Prolonged exposure to extreme cold or immersion in cold water (immersion hypothermia).
*   **Extremes of Age**: Neonates (due to a large surface area-to-mass ratio) and the elderly (due to decreased subcutaneous fat and impaired physiological thermoregulation).
*   **Toxins and Drugs**: Alcohol intoxication is a prominent risk factor; alcohol causes peripheral vasodilation, which accelerates heat loss while simultaneously dulling the central sensation of cold.
*   **Endocrine and Metabolic Disorders**: Severe [[Physiology/Jignotes/Thyroid Gland/Hypothyroidism]] (myxoedema coma) and hypoglycaemia.
*   **Iatrogenic / Medical Interventions**: Rapid infusion of cold blood products during a **Massive Blood Transfusion** is a well-documented cause of hypothermia.

*Mnemonic* to remember the complications of Massive Blood Transfusion (**CATCH**):
*   **C**oagulation abnormalities (Disseminated Intravascular Coagulation is the most common cause of death)
*   **A**cidosis, alkalosis
*   **T**emperature drop (**Hypothermia**)
*   **C**itrate toxicity (presents with tingling and numbness)
*   **H**yperkalemia / [[Hypocalcemia]] (can cause arrhythmias)

#### Pathophysiology
1. **Initial Compensation**: The body attempts to generate and conserve heat via **shivering** (increased skeletal muscle activity) and **peripheral vasoconstriction** (shunting blood away from the skin to vital organs).
2. **Decompensation**: As the core temperature drops further, the [[basal metabolic rate]] begins to fall. The [[central nervous system]] becomes depressed, leading to confusion, lethargy, and loss of reflexes.
3. **Cellular Dysfunction**: Severe cold slows enzymatic reactions, decreases ATP production, and disrupts cell membrane ion pumps.
4. **Paradoxical Undressing**: In the terminal stages, failure of the medullary vasomotor centre causes sudden peripheral vasodilation. The rapid flush of warm blood to the skin makes the patient feel falsely overheated, prompting them to remove their clothing before death.

> [!warning] Diagram Alert
> Flowchart detailing the progression from cold exposure to compensatory shivering and vasoconstriction, followed by decompensation, central nervous system depression, and terminal cardiac arrhythmias

#### Morphologic and Autopsy Features
Gross and microscopic findings in fatal environmental hypothermia are often subtle, but classical forensic signs include:

| Organ/System | Morphological Findings |
| :--- | :--- |
| **Skin and Extremities** | **[[Occupational Hazards\|Frostbite]]** (intracellular ice crystal formation causing coagulative necrosis), cherry-red **[[livor mortis]]** (due to oxygen retention in tissues as cold shifts the oxyhemoglobin dissociation curve to the left). |
| **Stomach** | **Wischnewski spots**: Characteristic multiple small, black/brown haemorrhagic erosions in the gastric mucosa. |
| **Pancreas** | Foci of fat necrosis or acute [[Acute Pancreatitis\|pancreatitis]] secondary to microvascular ischaemia. |
| **Heart** | Epicardial and endocardial petechiae; occasional myocardial microinfarcts. |
| **Brain** | Cerebral oedema and venous congestion. |

#### Clinical Grading
*   **Mild Hypothermia (32–35°C)**: [[Tachycardia]], tachypnoea, intense shivering, and ataxia.
*   **Moderate Hypothermia (28–32°C)**: Loss of the shivering reflex, [[bradycardia]], severe altered mental status, and the appearance of **Osborn waves** (J waves) on the electrocardiogram.
*   **Severe Hypothermia (<28°C)**: Deep [[coma]], fixed and dilated pupils, and extremely high risk of ventricular fibrillation and asystole.

#### Therapeutic Hypothermia
While environmental hypothermia is highly destructive, controlled **therapeutic hypothermia** is a critical clinical strategy utilized to protect tissues following severe insults.
*   **Indications**: It is considered the most useful strategy in cases of **ischaemic brain injury**, [[traumatic brain injury]], and spinal cord injury.
*   **Mechanism of Action**: Transient induction of hypothermia (lowering the core body temperature to approximately 92°F) achieves the following tissue-protective effects:
    *   Reduces the metabolic demands of stressed cells.
    *   Decreases cell swelling.
    *   Suppresses the formation of free radicals.
    *   Inhibits the host [[Termination of Acute Inflammatory Response|inflammatory response]].
*   **Outcome**: These combined physiological dampening effects significantly decrease overall cell injury and tissue injury following ischaemia.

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
