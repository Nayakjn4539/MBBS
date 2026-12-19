---
status: pending
tags: []
subject: Pathology
topic: Hemodynamic Disorders
up: 92
---

# Hypovolemic Shock

Hypovolemic shock is a critical state of cardiovascular collapse characterized by inadequate tissue perfusion and cellular hypoxia resulting from a significant reduction in the circulating [[Blood Volume Measurement|blood volume]] or plasma volume. It is the final common pathway for several potentially lethal clinical events that cause a severely low [[cardiac output]]. 

#### Aetiology and Classification
The causes of hypovolemic shock are broadly classified based on the type of fluid lost from the intravascular compartment. 

| Fluid Lost | Major Causes / Clinical Examples |
| :--- | :--- |
| **Loss of Blood Volume** (Haemorrhagic) | Severe trauma, major surgeries, [[Upper GI bleeding\|gastrointestinal bleeding]], [[Spleenic artery aneurysm, infarct and rupture#Splenic Rupture\|splenic rupture]], and obstetric emergencies (e.g., massive bleeding during child delivery). |
| **Loss of Plasma Volume** | Extensive [[burns]]. |
| **Loss of Fluid and Electrolytes** | Severe dehydration from excessive vomiting, severe [[diarrhoea]] (e.g., gastroenteritis), excessive use of [[Classification and mechanism of action of diuretics\|diuretics]], crush injuries, and [[acute pancreatitis]]. |

#### Pathogenesis
The primary derangement in hypovolemic shock is a profound decrease in the circulating blood volume leading to compromised cardiac output. 

> [!warning] Diagram Alert
> Flowchart depicting the step-by-step pathogenesis of hypovolemic shock, starting from blood/fluid loss down to cellular hypoxia and multiorgan failure.

1. **Initial Insult:** Massive [[haemorrhage]] or fluid loss.
2. **Volume Depletion:** Decrease in circulating blood volume -> decreased [[venous return]] to the heart.
3. **Haemodynamic Fall:** Reduced stroke volume -> decreased cardiac output -> severe [[Postural Hypotension|hypotension]].
4. **Tissue Ischaemia:** Impaired capillary perfusion -> tissue hypoxia -> impaired [[cellular metabolism]].

#### Stages of Shock
If uncorrected, hypovolemic shock progresses through three distinct pathophysiological stages:

1. **Nonprogressive (Compensated) Stage:**
   * An attempt by the body to maintain adequate cerebral blood flow and coronary blood flow.
   * Activation of neurohumoral mechanisms: Baroreceptors, [[chemoreceptors]], the renin-angiotensin-aldosterone axis, release of [[antidiuretic hormone]] (ADH), and generalized sympathetic stimulation (release of [[catecholamines]]).
   * Results in [[tachycardia]], peripheral vasoconstriction, and renal fluid conservation.

2. **Progressive (Decompensated) Stage:**
   * Persistent hypoperfusion leads to widespread tissue hypoxia.
   * Intracellular aerobic respiration is replaced by [[anaerobic glycolysis]], leading to excessive [[Lactic Acid Formation|lactic acid]] production and [[metabolic acidosis]].
   * Acidosis blunts the vasomotor response, leading to arteriolar dilation, peripheral blood pooling, and worsening cardiac output.
   * Endothelial injury occurs, placing the patient at high risk for disseminated intravascular coagulation (DIC).

3. **Irreversible Stage:**
   * Severe cellular injury with leakage of [[Lysosomes#Lysosomal Enzymes|lysosomal enzymes]].
   * Severe myocardial depression due to accumulation of toxic metabolites and [[nitric oxide]].
   * Results in multiorgan failure and inevitable death, even if haemodynamic defects are subsequently corrected.

#### Clinical Grading of Haemorrhagic Shock
The clinical severity closely correlates with the volume of blood lost:
* **< 1000 ml:** Compensated
* **1000 - 1500 ml:** Mild
* **1500 - 2000 ml:** Moderate
* **> 2000 ml:** Severe

#### Clinical Features
The clinical presentation relies heavily on the underlying compensatory mechanisms and the degree of tissue hypoperfusion:
* **Cardiovascular:** Tachycardia (rapid pulse), systemic hypotension (low blood pressure).
* **Cutaneous:** Cool, clammy, and pale skin (pallor) due to intense [[cutaneous vasoconstriction]]. 
* **Renal:** Reduced urine output, progressing from oliguria to anuria.
* **Neurological:** Altered mental state (ranging from agitated to confused, and eventually lethargic or comatose).

#### Morphological Changes
The cellular and tissue effects of hypovolemic shock are essentially those of hypoxic injury combined with microvascular thrombosis. 
* **Kidneys:** Develops [[Acute kidney Injury|acute tubular necrosis]] (ATN), leading to [[acute renal failure]]. Grossly, the kidney is swollen and pale with blood pooling in the medulla; microscopically, proximal tubules show focal necrosis and pigmented casts.
* **Adrenal Glands:** Exhibits cortical cell lipid depletion (reflecting increased use of stored lipids for steroid synthesis) and focal haemorrhage.
* **Brain:** Hypoxic encephalopathy and cerebral ischaemia, which can progress to permanent cortical loss if systemic hypotension is prolonged.
* **Lungs:** Interestingly, the lungs are relatively resistant to hypoxic injury in pure hypovolemic shock resulting from haemorrhage. However, if complicated by trauma or sepsis, diffuse alveolar damage (so-called "shock lung") can develop.
* **Liver:** Centrilobular necrosis and fatty change due to severe hypoperfusion.

#### Complications
> **Mnemonic:** Remember the major complications of shock using **ADAM**:
> * **A** - [[Acute respiratory distress syndrome]] (ARDS)
> * **D** - Disseminated intravascular coagulation (DIC)
> * **A** - Acute renal failure (ARF)
> * **M** - Multiple organ dysfunction syndrome (MODS)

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
