---
status: pending
tags: []
subject: General Medicine
topic: Renal
up: 27
---
# Renal Artery Stenosis (RAS)
## 1. Overview and Definition
**Renal Artery Stenosis (RAS)** refers to the anatomically significant narrowing of one or both main renal arteries or their segmental branches. It represents the **most common correctable secondary cause of hypertension**, accounting for approximately 2% to 4% of the general hypertensive population and up to 10% to 30% of patients with refractory or accelerated hypertension.

The clinical consequences of RAS span two distinct, interrelated pathophysiological entities:
1. **Renovascular Hypertension (RVH):** Systemic hypertension driven by renal hypoperfusion and excessive activation of the **renin-angiotensin-aldosterone system (RAAS)**.
2. **Ischemic Nephropathy:** Progressive loss of renal parenchyma and excretory function caused by chronic, critical ischemia distal to the vascular lesion, ultimately leading to end-stage renal disease (ESRD).
## 2. Etiology and Classification
RAS arises primarily from two main disease processes, with rare inflammatory and traumatic causes completing the clinical spectrum:
1. **Atherosclerosis (ARAS):** Accounts for approximately **75% to 90%** of all cases.
2. **Fibromuscular Dysplasia (FMD):** Accounts for approximately **10% to 20%** of cases, with a heavy predilection for younger females.
3. **Other Rare Causes (<5%):**
    - **Takayasu Arteritis:** Large-vessel granulomatous panarteritis affecting young Asian females, involving the aorta and proximal branch origins.
    - **Polyarteritis Nodosa (PAN):** Necrotizing vasculitis of medium and small arteries featuring multiple intrarenal microaneurysms and segmental thrombosis.
    - **Thromboembolism and Atheroembolism:** Thrombi from atrial fibrillation or cholesterol microcrystals showered during endovascular aortic manipulation.
    - **Renal Artery Dissection:** Spontaneous, traumatic, or iatrogenic (e.g., following endovascular catheterization).
    - **Extrinsic Compression:** Secondary to retroperitoneal fibrosis, pheochromocytoma, or retroperitoneal lymphadenopathy.
    - **Transplant Renal Artery Stenosis (TRAS):** Develops at the vascular anastomosis in roughly 5% of renal allograft recipients, typically 3 to 6 months post-transplantation.

### Comparison: Atherosclerotic RAS vs. Fibromuscular Dysplasia

| Parameter                | Atherosclerotic RAS (ARAS)                                         | [[Fibromuscular Dysplasia]] (FMD)                                                                                                                                                                                                                                                                  |
| :----------------------- | :----------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Prevalence**           | 75% to 90% of all RAS cases                                        | 10% to 20% of all RAS cases                                                                                                                                                                                                                                                                        |
| **Typical Age & Sex**    | Older males (>50 to 55 years)                                      | Young females (15 to 30 or 15 to 50 years)                                                                                                                                                                                                                                                         |
| **Anatomical Site**      | Proximal 1 to 2 cm (ostial and juxta-aortic)                       | Mid-to-distal renal artery and branch vessels                                                                                                                                                                                                                                                      |
| **Vascular Histology**   | Intimal fibrofatty plaques, calcification, cholesterol clefts      | Medial fibroplasia (most common subtype); alternation of muscular ridges and thinned media                                                                                                                                                                                                         |
| **Angiographic Pattern** | Eccentric ostial narrowing with post-stenotic dilatation           | Classical **"string of beads"** appearance (stenoses alternating with aneurysms)^[![String f Beads appearance](https://www.researchgate.net/publication/8444829/figure/fig1/AS:202508199829505@1425293125748/The-string-of-beads-sign-with-alternating-regions-of-lumen-narrowing-and-vessel.png)] |
| **Systemic Features**    | Diffuse vascular disease (CAD, PAD, carotid disease)               | Associated with carotid/vertebral dissection and intracranial aneurysms                                                                                                                                                                                                                            |
| **Natural History**      | Progressive narrowing; up to 15% to 50% advance to total occlusion | Rarely leads to total occlusion or frank infarction                                                                                                                                                                                                                                                |
| **Response to PTRA**     | Modest/variable; requires balloon dilation with stenting           | Excellent; angioplasty alone often provides long-term cure of hypertension                                                                                                                                                                                                                         |

---

## 3. Pathophysiology

> [!Warning] Diagram alert: 
> Flowchart showing the cascade of renal hypoperfusion leading to raas activation, unilateral versus bilateral hemodynamic responses, and efferent arteriolar dynamics under ace inhibitor blockade
```mermaid
graph TD
    A["Renal Artery Stenosis<br/>(Luminal diameter narrowing >= 70%)"] --> B["Severe Drop in Post-Stenotic Perfusion Pressure & Renal Blood Flow"]
    B --> C["Afferent Baroreceptors & Macula Densa Sense Decreased Wall Tension & NaCl"]
    C --> D["Juxtaglomerular Apparatus (JGA) Activation"]
    D --> E["Granular Cells Secrete Renin"]
    E --> F["Renin Cleaves Circulating Angiotensinogen -> Angiotensin I"]
    F --> G["ACE Cleaves Angiotensin I -> Angiotensin II"]

    %% Efferent Arteriolar Dynamics Branch
    G --> H["Angiotensin II Mediates Efferent Arteriolar Vasoconstriction"]
    H --> I{"ACEi / ARB Administered?"}

    I -->|Yes| J["Efferent Arteriolar Vasodilation<br/>& Loss of Glomerular Transcapillary Pressure (P_GC)"]
    I -->|No| K["Maintained Efferent Arteriolar Resistance<br/>& Preserved Glomerular Filtration Rate (GFR)"]

    %% Systemic & Volume Hemodynamic Branch
    G --> L["Systemic Arteriolar Vasoconstriction<br/>& Adrenal Aldosterone Secretion"]
    L --> M{"Bilateral RAS or Stenosis in Solitary Kidney?"}

    M -->|No| N["Unilateral RAS<br/>(2-Kidney, 1-Clip Model)"]
    N --> N1["Contralateral Healthy Kidney Senses High BP & Undergoes Pressure Natriuresis"]
    N1 --> N2["No Intravascular Volume Overload<br/>Renin-Dependent Vasoconstrictor Hypertension"]

    M -->|Yes| P["Bilateral RAS / Solitary Kidney<br/>(1-Kidney, 1-Clip Model)"]
    P --> P1["Absence of Functional Non-Stenotic Parenchyma to Excrete Sodium & Water"]
    P1 --> P2["Marked Intravascular Volume Expansion<br/>Volume-Dependent Hypertension"]
    P2 --> P3["Recurrent Flash Pulmonary Edema (Pickering Syndrome)<br/>& Progressive Ischemic Nephropathy"]

    %% ACEi Effect Stratified by Anatomy
    J --> Q{"Bilateral Stenosis or Solitary Kidney?"}
    Q -->|No| R["Unilateral RAS:<br/>Contralateral Kidney Preserves Overall Renal Function"]
    Q -->|Yes| S["Bilateral / Solitary Kidney:<br/>Bilateral Autoregulation Failure -> Acute Renal Failure & >30% Rise in Creatinine"]

    %% Feedback Signals (Counter-flow)
    G -.->|"Negative Feedback: Elevated Angiotensin II Inhibits Renin"| D
    P2 -.->|"Feedback: Severe Hypervolemia Suppresses Systemic Renin"| D

    classDef default fill:#ffffff,stroke:#334155,stroke-width:1.5px,color:#0f172a;
    classDef decision fill:#f8fafc,stroke:#2563eb,stroke-width:2px,color:#0f172a;
    classDef warning fill:#fff1f2,stroke:#e11d48,stroke-width:2px,color:#9f1239;
    classDef stable fill:#f0fdf4,stroke:#16a34a,stroke-width:2px,color:#166534;

    class I,M,Q decision;
    class J,P3,S warning;
    class K,R stable;

    linkStyle default stroke:#16a34a,stroke-width:2px;
    linkStyle 22,23 stroke:#f97316,stroke-width:2px,stroke-dasharray: 5 5;
```
### Hemodynamic Cascade and the RAAS Axis
A reduction in renal artery luminal diameter becomes hemodynamically significant once it exceeds **70%** #pgmedicine  (or $\ge 50\%$ with a measurable translesional pressure gradient):
1. **Perfusion Drop:** The post-stenotic renal arterial pressure and renal blood flow fall abruptly.
2. **Juxtaglomerular Activation:** The baroreceptors in the afferent arteriole and the macula densa sense decreased wall tension and reduced distal sodium chloride delivery, stimulating the granular cells of the **juxtaglomerular apparatus (JGA)** to release **renin**.
3. **Angiotensin Cascade:** Renin cleaves hepatic **angiotensinogen** to generate **angiotensin I**. **Angiotensin-converting enzyme (ACE)** (primarily in the pulmonary and vascular endothelium) cleaves the two C-terminal amino acids to yield **angiotensin II**.
4. **Target Organ Actions:**
    - **Systemic Vasoconstriction:** Angiotensin II acts on vascular $AT_1$ receptors, producing systemic arteriolar vasoconstriction and a rise in systemic vascular resistance.
    - **Aldosterone Secretion:** Stimulates the adrenal cortex (zona glomerulosa) to synthesize and secrete **aldosterone**, causing sodium and water retention at the distal nephron and urinary potassium excretion (causing hypokalemia and metabolic alkalosis).
    - **Sympathetic Augmentation:** Facilitates central sympathetic outflow and peripheral norepinephrine release.
### Unilateral vs. Bilateral Disease Dynamics
The clinical manifestation depends entirely on the presence of a functioning contralateral kidney:
- **Unilateral RAS (Goldblatt 2-Kidney, 1-Clip Model):**
    - The ischemic, clipped kidney hypersecretes renin and angiotensin II.
    - The contralateral, non-stenotic kidney is exposed to elevated systemic arterial pressure and responds with **pressure natriuresis**.
    - Because sodium and water are excreted by the normal kidney, there is **no net intravascular volume expansion**.
    - Result: **Renin-dependent, vasoconstrictor hypertension** with preserved overall renal function.
- **Bilateral RAS or Stenosis in a Solitary Kidney (Goldblatt 1-Kidney, 1-Clip Model):**
    - Both kidneys (or the only remaining functioning kidney) are ischemic.
    - There is no non-stenotic renal tissue available to undergo pressure natriuresis.
    - Renin and aldosterone trigger massive sodium and fluid retention, producing progressive **intravascular volume overload**.
    - Volume expansion suppresses systemic renin release over time (transitioning to volume-dependent hypertension).
    - Result: Severe volume-dependent hypertension, progressive azotemia (ischemic nephropathy), and recurrent episodes of **"flash" pulmonary edema**.

### The Glomerular Autoregulatory Apparatus and the ACEi Paradox
In the normal kidney, glomerular filtration rate (GFR) is autoregulated across mean arterial pressures of 80 to 180 mmHg by balancing **afferent arteriolar tone** (dilated via local prostaglandins and nitric oxide) and **efferent arteriolar tone** (constricted via angiotensin II).

$$P_{GC} = P_A - \Delta P_{aff}$$

When upstream perfusion pressure drops markedly across a renal artery stenosis, the transcapillary hydrostatic pressure ($P_{GC}$) required to maintain GFR becomes **entirely dependent on angiotensin II-mediated vasoconstriction of the efferent arteriole**:

- **Effect of ACE Inhibitors / ARBs:**
    - Blocking angiotensin II synthesis or its $AT_1$ receptor causes profound **vasodilatation of the efferent arteriole**.
    - Intraglomerular hydrostatic pressure plummets.
    - In unilateral RAS, the contralateral kidney compensates and maintains overall excretory function.
    - In **bilateral RAS** or **stenosis of a solitary kidney**, this efferent relaxation causes a sudden, catastrophic collapse in GFR, precipitating **acute kidney injury (AKI)** and azotemia.
## 4. Clinical Features and Diagnostic Clues
Most patients with uncomplicated early RAS are asymptomatic aside from elevated blood pressure. However, specific clinical scenarios strongly suggest renovascular disease:

### High-Yield Clinical "Red Flags"
- **Severe, Refractory, or Resistant Hypertension:** Uncontrolled blood pressure despite adherence to a maximally tolerated 3-drug regimen containing a diuretic.
- **Bimodal Age of Onset:**
    - Severe hypertension starting at **$<30$ years of age** (typical for FMD).
    - New-onset or acutely accelerated hypertension starting at **$>50$ to 55 years of age** in a patient with known generalized vascular disease.
- **Malignant / Accelerated Phase Hypertension:** Elevated blood pressure associated with acute bilateral retinal hemorrhages, exudates, or papilledema.
- **Unexplained Azotemia Induced by RAAS Blockade:** An acute, reproducible **rise in serum creatinine $>30\%$** within 1 to 2 weeks of initiating an ACE inhibitor or ARB.
- **Recurrent "Flash" Pulmonary Edema (Pickering Syndrome):** Sudden, dramatic episodes of acute left ventricular failure and pulmonary edema occurring in seconds to minutes, despite preserved left ventricular systolic ejection fraction and normal baseline volume status.
- **Asymmetric Kidney Size:** An unexplained discrepancy in longitudinal renal length $>1.5\text{ cm}$ between the two kidneys on ultrasound, CT, or IVU.
- **Unprovoked Hypokalemia:** Spontaneous hypokalemia with metabolic alkalosis resulting from secondary hyperaldosteronism.
- **Abdominal Bruit:** An epigastric or flank vascular bruit that transmits laterally and extends **continuously through systole into diastole** (present in approximately 50% of hemodynamically significant lesions).

### Clinical Mnemonic
> **Mnemonic: "P-I-C-K-E-R-I-N-G" Clues for Renovascular Hypertension**
> 
> - **P** - **P**ulmonary edema ("flash" episodes without overt cardiac cause)
> - **I** - **I**mpaired renal function with ACE inhibitors/ARBs ($>30\%$ creatinine spike)
> - **C** - **C**ontinuous systolic-diastolic epigastric bruit
> - **K** - **K**idney size asymmetry ($>1.5\text{ cm}$ discrepancy)
> - **E** - **E**xtreme refractory hypertension (resistant to 3+ drugs)
> - **R** - **R**aidation of vascular disease elsewhere (PVD, CAD, stroke)
> - **I** - **I**nitiation at extreme ages ($<30\text{ yr}$ in FMD, $>55\text{ yr}$ in ARAS)
> - **N** - **N**ormal urinalysis despite marked hypertension
> - **G** - **G**oldblatt hypokalemic alkalosis (aldosterone-driven)

---

## 5. Diagnostic Evaluation
Diagnostic testing is indicated only when clinical suspicion is high and the patient is an appropriate candidate for potential revascularization.

>[!Warning] Diagram alert: 
>Diagnostic algorithm for suspected renal artery stenosis comparing duplex ultrasound screening, cta, mra, and invasive catheter angiography
### 1. Duplex Doppler Ultrasonography
- **Role:** Non-invasive, inexpensive initial screening tool of choice.
- **Diagnostic Criteria:**
    - **Peak Systolic Velocity (PSV):** Markedly elevated across the stenosis, typically $>180$ to $200\text{ cm/s}$ (in transplant renal artery stenosis, $>250\text{ cm/s}$).
    - **Renal-to-Aortic Ratio (RAR):**$$\text{RAR} = \frac{\text{PSV}_{\text{renal artery}}}{\text{PSV}_{\text{abdominal aorta}}} > 3.5$$
    - **Pulsus Tardus-Parvus Waveform:** Intrarenal Doppler interrogation of segmental arteries displays a blunted systolic peak with delayed acceleration time (small and late waveform).
    - **Resistive Index (RI):** High parenchymal resistive index ($\text{RI} \ge 0.80$) reflects advanced small-vessel intrarenal disease and portends poor renal recovery following revascularization.
- **Limitations:** Heavily operator-dependent; obscured by bowel gas or morbid obesity; insensitive for distal branch lesions or accessory renal arteries.
### 2. Computed Tomographic Angiography (CTA)
- **Role:** Outstanding spatial resolution; provides detailed anatomical evaluation of the aorta, main renal arteries, and accessory vessels.
- **Limitations:** Requires administration of iodinated radiocontrast, carrying a risk of contrast-induced nephropathy (CIN) in patients with baseline azotemia.
### 3. Magnetic Resonance Angiography (MRA)
- **Role:** Excellent non-invasive assessment of proximal renal arteries and perirenal aorta without iodinated contrast or ionizing radiation.
- **Limitations:** Prone to overestimating the severity of stenosis; cannot adequately evaluate stented segments due to metallic artifact; carries the risk of **Nephrogenic Systemic Fibrosis (NSF)** with gadolinium-based agents in advanced kidney failure ($\text{eGFR} < 30\text{ mL/min/1.73 m}^2$).
### 4. Captopril Scintigraphy (Renography)
- **Radioisotope:** $^{99\text{m}}\text{Tc-MAG3}$ or $^{99\text{m}}\text{Tc-DTPA}$.
- **Mechanism:** Compares renal uptake and excretion curves before and after oral administration of a short-acting ACE inhibitor (captopril 25 to 50 mg). In a stenotic kidney dependent on efferent vasoconstriction, captopril induces a marked drop in tracer uptake and filtration fraction, accentuating unilateral split-function asymmetry.
- **Limitations:** Unreliable in bilateral disease or underlying advanced chronic kidney disease ($\text{serum creatinine} > 2.0\text{ mg/dL}$).
### 5. Catheter Digital Subtraction Angiography (DSA)
- **Role:** The indisputable **gold standard** for anatomical diagnosis and translesional hemodynamic pressure gradient assessment.
- **Indications:** Performed primarily when endovascular revascularization (angioplasty and stenting) is planned simultaneously.
- **Hemodynamic Significance:** Confirmed by a resting translesional peak systolic pressure gradient $\ge 20\text{ mmHg}$ or a mean gradient $\ge 10\text{ mmHg}$, or $>70\%$ luminal diameter reduction.

### Summary of Diagnostic Modalities

|Modality|Diagnostic Strengths|Key Limitations|Clinical Utility|
|:--|:--|:--|:--|
|**Duplex Ultrasound**|Non-invasive, inexpensive, no nephrotoxicity, evaluates flow velocities|Operator dependent, poor visualization in obesity/bowel gas|First-line screening test|
|**CT Angiography (CTA)**|High resolution, visualizes calcification and accessory arteries|Contrast nephrotoxicity, radiation exposure|Confirmatory imaging in normal/mild CKD|
|**MR Angiography (MRA)**|Avoids ionizing radiation and iodinated contrast|Overestimates stenosis, NSF risk if $\text{GFR} < 30$, cannot scan older stents|Confirmatory imaging when iodinated contrast contraindicated|
|**Captopril Renography**|Evaluates functional significance and split GFR|Ineffective in bilateral disease and severe CKD|Assessing functional lateralization|
|**Catheter DSA**|Gold standard; allows direct pressure gradient measurement and immediate therapy|Invasive; risks atheroembolism, dissection, bleeding, contrast injury|Definitive pre-interventional procedure|
## 6. Management and Therapeutic Interventions
Management strategies must balance comprehensive medical risk-factor control against catheter-based revascularization.
### Medical Therapy
Medical management is the cornerstone of therapy for atherosclerotic RAS:
1. **Antihypertensive Regimens:**
    - **ACE Inhibitors and ARBs:** First-line agents for **unilateral RAS**, providing blood pressure reduction and systemic cardiovascular/renal protection.
    - **Calcium Channel Blockers (CCBs) and Thiazide/Loop Diuretics:** Effective secondary agents; useful adjuncts to maintain volume control and reduce systemic resistance.
    - **Beta-Blockers:** Inhibit sympathetic outflow and suppress renin release from juxtaglomerular cells.
2. **Cardiovascular Risk Modification:**
    - **High-Intensity Statin Therapy:** Halts the progression of atheromatous plaques and stabilizes vascular endothelium.
    - **Antiplatelet Therapy:** Indefinite low-dose aspirin (75 to 100 mg daily) to decrease atherothrombotic events.
    - **Smoking Cessation & Lifestyle Modification:** Mandatory to slow atherosclerotic expansion and lower cardiovascular mortality.
### Revascularization: Indications and Evidence
Major multicenter randomized controlled trials (notably **ASTRAL** and **CORAL**) demonstrated that **routine revascularization of atherosclerotic renal artery stenosis offers no significant additive benefit over optimal medical therapy** alone with respect to blood pressure control, preservation of renal function, or reduction of cardiovascular events.

Consequently, revascularization is strictly reserved for specific, high-risk clinical subsets:

```mermaid
flowchart LR
    Root[Clinical Decision Criteria for Renal Artery Revascularization]

    Root --> FMD[Fibromuscular Dysplasia - FMD]
    FMD --> FMD_Tx[Percutaneous Transluminal Renal Angioplasty - PTRA ALONE without stent]
    FMD_Tx --> FMD_Out[High cure rates; low restenosis rate]

    Root --> ARAS[Atherosclerotic Renal Artery Stenosis - ARAS]
    ARAS --> ARAS_Stable[Routine / Stable Stenosis]
    ARAS_Stable --> OMT[Optimal Medical Therapy: Statins + Aspirin + Antihypertensives]

    ARAS --> ARAS_HighRisk[High-Risk Salvage Criteria]
    ARAS_HighRisk --> Stent[PTRA WITH Endovascular Stenting]

    Stent --> Crit1[Recurrent unexplained flash pulmonary edema]
    Stent --> Crit2[Refractory / resistant hypertension failing 3+ drug regimens]
    Stent --> Crit3[Rapidly progressive ischemic nephropathy / accelerated decline in eGFR]
    Stent --> Crit4[Bilateral high-grade stenosis or severe stenosis to a solitary functioning kidney]
```

#### Revascularization Modalities
1. **Percutaneous Transluminal Renal Angioplasty (PTRA) with Stenting:**
    - **Standard of Care for Atherosclerotic Lesions:** Balloon angioplasty combined with placement of balloon-expandable metallic stents. Stents are essential in ARAS to overcome ostial elastic recoil and reduce restenosis rates.
    - **Standard of Care for Fibromuscular Dysplasia:** **Balloon angioplasty alone** (without routine stenting), as medial fibroplasia lacks rigid calcified atheroma and yields excellent vessel patency following simple balloon dilatation.
    - **Complications (<5%):** Groin hematoma, femoral pseudoaneurysm, renal artery dissection, renal infarction, and catastrophic cholesterol atheroembolization causing acute cutaneous and renal failure.
2. **Surgical Revascularization:**
    - Reserved for cases where catheter intervention has failed, anatomical reconstruction is precluded (e.g., severe aortic aneurysm requiring simultaneous repair), or complex branch vessel involvement exists.
    - **Procedures:** Aortorenal bypass grafting (using an autologous reversed saphenous vein graft or hypogastric artery), renal artery reimplantation into the aorta, or extra-anatomic bypass (splenorenal or hepatorenal bypass).
## 7. Exam-Yield Summary Table

|Clinical Feature / Concept|Key Exam Association|High-Yield Board Takeaway|
|:--|:--|:--|
|**Young female with hypertension**|Fibromuscular Dysplasia (FMD)|Medial fibroplasia; "string of beads" on angiography; treat with PTRA without stenting|
|**Elderly male with generalized atherosclerosis**|Atherosclerotic RAS|Ostial lesion; managed initially medically unless complicated|
|**Acute rise in serum creatinine $>30\%$ post-ACEi**|Bilateral RAS / Solitary kidney RAS|Loss of angiotensin II-dependent efferent arteriolar constriction causing drop in intraglomerular pressure|
|**Repeated flash pulmonary edema + severe HTN**|Bilateral severe RAS (Pickering Syndrome)|Impaired pressure natriuresis leads to sudden volume overload; indication for urgent stenting|
|**Physical Examination Sign**|Systolic-diastolic epigastric bruit|High specificity for hemodynamically significant stenosis ($>70\%$)|
|**Initial screening test of choice**|Duplex Doppler Ultrasound|Peak systolic velocity $>180$ to $200\text{ cm/s}$; tardus-parvus wave|
|**Gold standard investigation**|Catheter Digital Subtraction Angiography|Performed when endovascular intervention is planned|
|**Major Clinical Trials (ASTRAL, CORAL)**|Routine ARAS stenting vs. medical therapy|Demonstrated no superior benefit of routine stenting over optimal medical therapy in uncomplicated ARAS|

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
