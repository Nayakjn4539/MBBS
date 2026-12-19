---
status: pending
tags: []
subject: Physiology
topic: Pregnancy
up: 1071
---

# Maternal Physiological Changes during Pregnancy

During pregnancy, the maternal body undergoes remarkable physiological adaptations. These changes are primarily designed to supply adequate oxygen and nutrients to the growing [[Human Chorionic Gonadotropin|fetus]] and to efficiently remove carbon dioxide and waste products from the [[fetal circulation]].

> [!warning] Diagram Alert
> Summary flowchart mapping the systematic maternal physiological adaptations (Cardiovascular, Hematological, Respiratory, Renal, Gastrointestinal, and Metabolic) during pregnancy

#### 1. Cardiovascular System

The [[Omega-3 Fatty Acid#Cardiovascular System|cardiovascular system]] experiences significant hemodynamic shifts to accommodate the growing conceptus and prepare for blood loss during [[parturition]].

- **[[Cardiac output]]**: Increases by approximately 40%.
- **Stroke volume**: Increases by 25% to 30%.
- **Heart rate**: Increases by roughly 10%.
- **Blood Pressure**: `Peripheral vascular resistance decreases, resulting in a reduction in `diastolic blood pressure by about 10%. Systolic blood pressure slowly increases from 20 weeks to term.

| Cardiovascular Parameter      | Change During Pregnancy |
| :---------------------------- | :---------------------- |
| **Cardiac Output**            | + 40%                   |
| **Stroke Volume**             | + 25 - 30%              |
| **Heart Rate**                | + 10%                   |
| **[[Peripheral Resistance]]** | Decreased               |
| **Diastolic Blood Pressure**  | Decreased (~10%)        |

#### 2. Hematological System

Pregnancy induces a state of expanded volume and altered coagulability.

- **Blood volume**: Increases by about 40%.
- **[[Dengue Syndrome|Hematocrit]]**: Falls from 35.0% to 30.0%. This drop occurs because the expansion of `plasma volume is disproportionately greater than the increase in red blood cell mass, resulting in physiological anemia.
- **White Blood Cells**: `Leucocytes increase by 30%.
- **[[Platelets]]**: Decrease by 10%.
- **Coagulation**: Pregnancy is a `hypercoagulable state. There is an increase in [[fibrinogen]] and clotting factors VII, VIII, IX, and X. Concurrently, `fibrinolytic activity is reduced.

#### 3. Respiratory System

The maternal respiratory system adapts to meet the 15% increase in `energy consumption and oxygen demand.

- **Respiratory rate**: Remains unchanged.
- **Lung Volumes**: Resting lung volume is decreased due to upward diaphragmatic displacement.
- **Tidal volume**: Increases significantly by 40%, leading to physiological maternal `hyperventilation.
- **Gas Exchange**: The concentration of carbon dioxide ($CO_2$) decreases by 8%.

#### 4. Renal and Urinary System

The `urinary system works harder to process both maternal and fetal waste.

- **Renal blood flow**: Increases from 1.2 L/min to 1.5 L/min.
- **Glomerular filtration rate (GFR)**: Increases from 140 mL/min to 170 mL/min.
- **Waste Clearance**: `Blood urea levels decrease from 4.3 mmol/L to 3.1 mmol/L due to increased filtration.
- **Structural Changes**: The [[ureters]] undergo significant dilation.

#### 5. Gastrointestinal Tract

Hormonal influences, specifically elevated [[progesterone]], relax smooth muscle throughout the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]].

- **[[Lower esophageal sphincter]]**: Relaxation leads to frequent heartburn.
- **Gastric motility**: Decreased motility and delayed emptying contribute to nausea.

#### 6. Metabolic and Weight Changes

Maternal metabolism adjusts to store energy and build structures necessary for fetal development and [[Physiology of Lactation|lactation]].

- **Energy consumption**: Increases by 15%.
- **Weight Gain**: Total average weight increase is 12-13 kg. The majority of this increase happens in the second half of pregnancy at a rate of roughly 0.5 kg per week.

| Component                                    | Approximate Weight Contribution |
| :------------------------------------------- | :------------------------------ |
| `Fetus` and [[Placenta Functions\|Placenta]] | 5.0 kg                          |
| Subcutaneous fat storage                     | 4.5 kg                          |
| `Breasts                                     | 1.5 kg                          |
| Water and `Electrolytes                      | 1.0 - 1.5 kg                    |
| [[Uterus]]                                   | 0.5 kg                          |

#### 7. Endocrine and Uterine Adaptations

- **Uterus**: Under the influence of [[estrogen]], the `myometrium undergoes both hypertrophy (increase in cell size) and hyperplasia (increase in cell number).
- **Progesterone**: Ensures myometrial quiescence, preventing premature contractions, and fosters the development of decidual cells to supply nutrition to the early embryo.
- **[[Human chorionic somatomammotropin]] (hCS)**: Also known as human placental lactogen, it reduces maternal peripheral utilization of [[glucose]] to ensure an abundant supply reaches the growing fetus, while simultaneously mobilizing maternal fat from adipose tissue for alternative energy.

---

**💡 Mnemonic to remember the major maternal adaptations:**
**"CHUG MR"**

- **C**ardiovascular (↑ CO, ↑ SV, ↓ BP)
- **H**ematological (↑ Blood volume, Hypercoagulable)
- **U**rinary (↑ GFR, ↑ RBF, dilated ureters)
- **G**astrointestinal (↓ Motility, heartburn)
- **M**etabolic (↑ Weight, ↑ Energy consumption)
- **R**espiratory (↑ Tidal volume, Hyperventilation)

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
