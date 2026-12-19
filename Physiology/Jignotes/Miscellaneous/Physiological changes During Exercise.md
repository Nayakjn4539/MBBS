---
status: pending
tags: []
  [
    ExercisePhysiology,
    CardiacOutput,
    PulmonaryVentilation,
    SympatheticNervousSystem,
    BloodPressure,
    OxygenExtraction,
  ]
subject: Physiology
topic: Miscellaneous
up: 1559
---

# Physiological changes During Exercise

### Grading and Classification of Exercise

Exercise is graded based on the intensity of the workload relative to a person's maximum oxygen consumption (VO2 max), Metabolic Equivalents (`METS), and Heart Rate.

| Grade   | Level      | Relative Load (% of VO2 max) | METS    | Heart Rate (beats/min) |
| :------ | :--------- | :--------------------------- | :------ | :--------------------- |
| **I**   | Mild       | < 25%                        | < 3     | < 100                  |
| **II**  | Moderate   | 25 - 50%                     | 3 - 4.5 | 100 - 125              |
| **III** | Heavy      | 51 - 75%                     | 4.6 - 7 | 126 - 150              |
| **IV**  | Very Heavy | > 75%                        | > 7     | > 150                  |

---

### Energy Sources for Skeletal Muscle Contraction

During exercise, the active skeletal muscles rely on sequential energy pathways to maintain the supply of [[adenosine triphosphate]] (ATP).

- **Phosphagen System (ATP-Phosphocreatine):** Provides immediate energy for short bursts of maximal activity (lasting 8-10 seconds).
- **Glycogen-Lactic Acid System (Anaerobic Glycolysis):** Breaks down muscle glycogen to form [[Lactic Acid Formation|lactic acid]], providing energy for moderate to high-intensity activities lasting 1.3 to 1.6 minutes.
- **Aerobic System:** Uses oxygen to metabolize carbohydrates, fats, and proteins. It provides a sustained energy supply for activities lasting longer than 1.6 minutes (as long as nutrients last).

> **Mnemonic for Energy Systems:** **PGA**  
> **P**hosphagen (Immediate)  
> **G**lycogen-Lactic Acid (Short-term)  
> **A**erobic (Long-term)

---

### Cardiovascular Changes During Exercise

The primary aim of cardiovascular adaptations is to deliver adequate oxygenated blood to exercising muscle while maintaining [[blood pressure]] and perfusion to vital organs like the brain and heart.

> [!warning] Diagram Alert
> flowchart showing the sequence of cardiovascular adaptations to exercise including sympathetic activation, increased cardiac output, and blood flow redistribution

#### 1. Central Command and Autonomic Adjustments

- **Initial Phase:** Rapid `vagal withdrawal (reduced parasympathetic tone) combined with a massive [[Autonomic Nervous System|sympathetic nervous system]] discharge triggered by the motor cortex.
- **Sympathoadrenal Response:** The [[adrenal medulla]] releases [[epinephrine]] and [[norepinephrine]] into the bloodstream, further augmenting the cardiovascular response.

#### 2. Heart Rate and Cardiac Output

- `Heart rate` increases linearly with exercise intensity due to sympathetic stimulation and vagal withdrawal.
- Stroke volume increases due to enhanced myocardial contractility and increased [[venous return]] (via the skeletal muscle pump and respiratory pump).
- [[Cardiac output]] (Heart Rate Ã— Stroke Volume) significantly increases from a resting baseline of ~5 L/min up to 20-35 L/min depending on the individual's fitness level.

#### 3. Blood Pressure Changes

- **Systolic Blood Pressure:** Increases progressively due to the massive increase in `cardiac output`.
- **Diastolic Blood Pressure:** Remains relatively constant or drops slightly because of the massive vasodilation in the exercising skeletal muscles, which lowers overall total peripheral resistance.
- **Pulse Pressure:** Widens as a result of the increased systolic pressure.

#### 4. Redistribution of Blood Flow

- **Active Skeletal Muscles:** Local accumulation of vasodilator metabolites (e.g., K+, H+, adenosine, CO2) causes marked dilation of arterioles and precapillary sphincters, resulting in up to a 15- to 20-fold increase in local `blood flow.
- **Splanchnic and Renal Circulation:** Sympathetic-mediated vasoconstriction shunts blood away from the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] and kidneys.
- **Coronary and Cerebral Circulation:** Coronary blood flow increases significantly to match the higher myocardial oxygen demand. `Cerebral blood flow remains largely unchanged.
- **Cutaneous Circulation:** Initially decreases, but as body temperature rises, profound [[cutaneous vasodilation]] occurs to facilitate heat dissipation.

---

### Respiratory Changes During Exercise

#### 1. Pulmonary Ventilation

- Pulmonary ventilation increases immediately at the onset of exercise due to anticipatory neurogenic signals from the cerebral cortex and afferent signals from proprioceptors in muscles and joints.
- During moderate exercise, ventilation increases in parallel with oxygen consumption, reaching 70-80 L/min.

#### 2. Arterial Blood Gases and pH

- **Mild to Moderate Exercise:** Arterial pO2 and `Arterial pCO2 remain remarkably constant and normal (pO2 ~100 mmHg, pCO2 ~40 mmHg). Arterial `pH also remains normal (~7.4).
- **Severe Exercise:** The accumulation of `lactic acid` causes metabolic acidosis, leading to a drop in arterial `pH`. The resulting stimulation of [[peripheral chemoreceptors]] causes hyperventilation, which drives `Arterial pCO2` down (respiratory compensation).

#### 3. Oxygen Extraction at the Tissue Level

- The [[oxygen-hemoglobin dissociation curve]] shifts to the right due to a local increase in temperature, pCO2, and H+ concentration (the [[Bohr effect]]).
- This rightward shift, combined with a drop in tissue pO2, allows for a 3-fold or greater increase in `oxygen extraction by the working muscles.

---

### Metabolic and Endocrine Changes

The metabolic adjustments ensure that sufficient energy substrates are mobilized to meet the increased demands.

- **Carbohydrate Metabolism:** Sympathetic activation and circulating `epinephrine` stimulate hepatic [[glycogenolysis]] and [[gluconeogenesis]], raising blood glucose levels to supply the muscles.
- **Fat Metabolism:** Epinephrine and norepinephrine activate hormone-sensitive lipase in adipose tissue, promoting [[lipolysis]] and the release of [[free fatty acids]] into the blood.
- **Pancreatic Hormones:** [[Glucagon]] secretion increases while [[Insulin]] secretion is actively inhibited by alpha-2 adrenergic receptors, shifting the body toward a catabolic state to mobilize fuels.

---

### Hematological and Temperature Changes

- **Hemoconcentration:** Exercise induces an increase in the `packed cell volume (PCV) and a relative `erythrocytosis (increased RBC count) due to fluid shifts into the interstitial space and sympathetic-mediated contraction of the [[spleen]].
- **Temperature Regulation:** Increased metabolic work generates substantial heat. The Adrenal Gland responds by triggering [[Sweating Mechanism\|sweating]] and `cutaneous vasodilation` to dissipate heat and prevent fatal hyperthermia.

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
