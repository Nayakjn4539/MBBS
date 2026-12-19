---
status: pending
tags: []
subject: Physiology
topic: Hypoxia And Oxygen Therapy
up: 574
---
# Hypoxia

Hypoxia is defined as the insufficient supply of oxygen ($O_2$) to the tissues to carry out normal metabolic functions. This state typically occurs when the partial pressure of arterial oxygen ($PaO_2$) falls below 60 mm Hg. It must be distinguished from hypoxemia, which refers specifically to a reduced $pO_2$ in the arterial blood.

> [!warning] Diagram Alert
> flowchart showing the progressive physiological and cellular effects of severe hypoxia leading to metabolic acidosis and brainstem depression

### Classification of Hypoxia

To easily remember the four main types of hypoxia, use the mnemonic **HASH**:
*   **H**ypoxic hypoxia
*   **A**nemic hypoxia
*   **S**tagnant (Ischemic) hypoxia
*   **H**istotoxic hypoxia

| Type of Hypoxia | Underlying Defect | Primary Causes | Arterial $pO_2$ | $O_2$ Content |
| :--- | :--- | :--- | :--- | :--- |
| **[[Hypoxic Hypoxia]]** | Low oxygen tension in arterial blood | High altitude, airway obstruction, respiratory muscle paralysis, AV shunts, hypoventilation. | Decreased | Decreased |
| **[[Anemic Hypoxia]]** | Decreased functional [[hemoglobin]] available to carry $O_2$ | Hemorrhage, [[carbon monoxide poisoning]], methemoglobinemia. | Normal | Decreased |
| **[[Stagnant Hypoxia]]** (Ischemic) | Inadequate blood flow to deliver $O_2$ to tissues | Heart failure, circulatory failure/shock, thrombosis, embolism. | Normal | Normal |
| **[[Histotoxic Hypoxia]]** | Tissues are unable to extract or utilize delivered $O_2$ | [[Cyanide poisoning]]. | Normal | Normal |

---

### Pathophysiology of Specific Hypoxia Types

#### 1. Hypoxic Hypoxia
Also known as arterial hypoxemia, this form occurs when there is a failure to oxygenate the blood adequately in the lungs. The arterial $pO_2$ is significantly reduced, leading to a consequent drop in overall oxygen content. 

#### 2. Anemic Hypoxia
In this state, the arterial $pO_2$ is perfectly normal, but the total oxygen-carrying capacity of the blood is diminished due to a lack of functional hemoglobin. 
*   **Carbon Monoxide Poisoning**: Carbon monoxide (CO) has an affinity for hemoglobin 210 times greater than that of oxygen, forming carboxyhemoglobin (COHb). CO toxicity not only prevents $O_2$ from binding to hemoglobin but also shifts the oxygen-hemoglobin dissociation curve to the left, drastically reducing the release of $O_2$ into the tissues.

#### 3. Stagnant Hypoxia (Hypoperfusion Hypoxia)
The blood contains adequate oxygen and functional hemoglobin, but the rate of tissue perfusion is too low to meet metabolic demands. It is typically seen in low cardiac output states like [[heart failure]] or localized vascular obstructions like [[thrombosis]].

#### 4. Histotoxic Hypoxia
Oxygen delivery to the tissues is entirely normal, but a toxic agent disables the cellular metabolic machinery.
*   **Cyanide Poisoning**: Cyanide completely inactivates cytochrome oxidase, a vital enzyme in the mitochondrial electron transport chain, halting cellular respiration and leading to rapid tissue edema and death.
*   *Treatment:* Prompt administration of methylene blue or nitrites. These agents convert hemoglobin into methemoglobin, which then actively binds the cyanide to form a non-toxic compound known as cyanmethemoglobin.

---

### Clinical Effects of Hypoxia

Hypoxia predominantly impacts the central nervous system, particularly the higher cortical centers, with severity depending on the duration and extent of oxygen deprivation.
*   **Acute/Subacute Effects**: Symptoms closely resemble acute alcoholism. Patients exhibit impaired judgment, motor incoordination, fatigue, drowsiness, nausea, headache, apathy, and confusion. In severe cases, it manifests with hypertension.
*   **Severe/Prolonged Effects**: Progresses to severe depression of the brainstem, leading to coma and eventual death from respiratory failure.
*   **Metabolic Effects**: Due to oxygen starvation, cells switch to anaerobic glycolysis, leading to an overproduction of [[Lactic Acid Formation|lactic acid]] and subsequent [[metabolic acidosis]]. Concurrent hypoxic stimulation of peripheral chemoreceptors triggers hyperventilation, causing [[respiratory alkalosis]]; however, the overwhelming acid load usually results in a net decrease in serum bicarbonate.

---

### Oxygen Therapy

Oxygen therapy aims to increase the dissolved $O_2$ in plasma and improve tissue oxygenation. It is administered via nasal cannulas, oxygen masks, or mechanical ventilators through endotracheal/tracheostomy tubes. 

#### Efficacy Based on Hypoxia Type
The utility of giving 100% pure $O_2$ varies drastically depending on the underlying hypoxia:
1.  **Hypoxic Hypoxia**: 100% useful and highly effective because the primary defect is low alveolar/arterial oxygen tension. *(Note: In cases of massive right-to-left anatomical shunts, $O_2$ therapy is blunted because the shunted venous blood completely bypasses the ventilated alveoli.)*
2.  **Anemic Hypoxia**: Approximately 70% useful. Very effective in the form of hyperbaric oxygen therapy for CO poisoning, as high pressure forces more $O_2$ to dissolve directly into the plasma.
3.  **Stagnant Hypoxia**: Less than 50% useful, as the core problem is inadequate blood flow, not a lack of oxygen in the blood itself.
4.  **Histotoxic Hypoxia**: Oxygen therapy is of **no use** because the cells are metabolically poisoned and cannot utilize the oxygen delivered to them.

#### Complications: [[Oxygen Toxicity]]
Administration of 100% $O_2$ for prolonged periods, especially at hyperbaric pressures, can result in severe toxicity. 
*   **Mechanism**: Toxicity is driven by the accumulation of oxidizing free radicals, specifically the superoxide anion ($O_2^-$) and [[Hydrogen Peroxide as Disinfectant|hydrogen peroxide]] ($H_2O_2$). These radicals aggressively oxidize polyunsaturated fatty acids and destroy critical cellular enzymes.
*   **CNS Effects**: Presents as nausea, irritability, dizziness, disorientation, muscle twitching, convulsions, and eventually coma.
*   **Respiratory Effects**: Tracheobronchial irritation, congestion, decreased [[Pulmonary Surfactant|surfactant]] synthesis, [[Hemodynamic Pulmonary Edema|pulmonary edema]], and [[atelectasis]].
*   **Special Senses**: Blurred vision, tinnitus (ringing in the ears), and notably, retrolental fibroplasia (premature retinopathy) in infants due to the formation of opaque vascular tissue in the eye.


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
