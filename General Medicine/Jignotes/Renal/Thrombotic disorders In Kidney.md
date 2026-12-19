---
status: pending
tags: []
subject: General Medicine
topic: Renal
up: 21
Date: 2026-12-03
Time: 21:07
video link:
---
# Thrombotic Thrombocytopenic Purpura (TTP)
## 1. Overview & Core Definition
Thrombotic Thrombocytopenic Purpura (TTP), also historically referred to as Moschcowitz syndrome, is a life-threatening occlusive thrombotic microangiopathy (TMA) characterized pathologically by systemic microvascular platelet aggregation and endothelial shear stress. In a specialized Nephrology or Kidney Unit, TTP represents a critical medical emergency presenting with microangiopathic hemolytic anemia (MAHA), consumptive thrombocytopenia, and microvascular renal impairment.

Prompt recognition is vital: untreated acute TTP carries a mortality rate exceeding 90%, which is reduced to 10% to 20% with immediate therapeutic plasma exchange.
## 2. Etiology & Molecular Pathogenesis
### Molecular Mechanism: The ADAMTS13-vWF Axis
- **Normal Physiology:** Endothelial cells synthesize and secrete von Willebrand factor (vWF) as ultra-large multimers (UL-vWF). Under physiological high fluid shear stress (such as within renal arterioles and glomerular capillaries), these multimers unfurl and are cleaved by **ADAMTS13** (a disintegrin and metalloproteinase with a thrombospondin type 1 motif, member 13) into smaller, non-thrombogenic multimers.
- **TTP Pathogenesis:** Severe deficiency of ADAMTS13 activity (< 10%) permits the persistent accumulation of hyper-reactive UL-vWF multimers.
- **Microthrombi Formation:** These giant vWF strings spontaneously bind the platelet GPIb/IX-V receptor complex, triggering unregulated, shear-induced platelet aggregation and extensive microvascular hyaline thrombosis without consuming secondary coagulation factors.
- **RBC Shearing:** Circulating erythrocytes navigating these narrowed, platelet-plugged microvessels undergo mechanical bisection and tearing, generating fragmented red cells (**schistocytes**, helmet cells, and microspherocytes) resulting in non-immune intravascular hemolysis.

```
                Severe ADAMTS13 Deficiency (< 10%)
                               │
                               ▼
            Accumulation of Ultra-Large vWF Multimers
                               │
                               ▼
        High Shear Stress (Renal & Cerebral Microvasculature)
                               │
                               ▼
          Unregulated Platelet Aggregation & Microthrombi
                  /                          \
                 ▼                            ▼
Severe Consumptive Thrombocytopenia   Arteriolar Luminal Occlusion
                 │                            │
                 ▼                            ▼
      Microvascular Hemorrhage        End-Organ Ischemia & Infarction
                 │                   (Kidney, Brain, Heart, GIT)
                 ▼                            │
      Mechanical RBC Shearing ────────────────┘
                 │
                 ▼
     MAHA (Schistocytes, High LDH)
```

### Etiological Classification

|Category|Subtype|Underlying Mechanism & Triggers|
|:--|:--|:--|
|**Acquired / Immune TTP (iTTP)**|Idiopathic (Primary)|Autoantibodies (primarily IgG, occasionally IgM) directed against the functional spacer/catalytic domains of ADAMTS13, accelerating its clearance or directly neutralizing its proteolytic action.|
||Secondary Autoimmune|Systemic lupus erythematosus (SLE), antiphospholipid syndrome (APS), rheumatoid arthritis, or Sjogren syndrome.|
||Drug-Induced TMA (DITMA)|Immune-mediated antibody formation (e.g., ticlopidine, clopidogrel) or direct endothelial toxicity (e.g., calcineurin inhibitors [tacrolimus, cyclosporine], mitomycin C, gemcitabine).|
||Infection & Triggers|HIV infection, viral illnesses, acute pancreatitis, or pregnancy.|
|**Congenital TTP (cTTP)**|Upshaw-Schulman Syndrome|Autosomal recessive homozygous or compound heterozygous mutations in the _ADAMTS13_ gene resulting in absent or non-functional enzyme; often unmasked in neonates, during childhood infections, or in the third trimester of pregnancy.|

---

## 3. Renal Pathophysiology & Histopathology in the Kidney Unit

Although the brain is frequently the dominant clinical target in TTP compared to Hemolytic Uremic Syndrome (HUS), the kidneys are involved in the vast majority of cases.
### Renal Microvascular Alterations
1. **Endothelial Cell Swelling (Endotheliosis):** Initial endothelial injury leads to detachment from the glomerular basement membrane (GBM) and expansion of the subendothelial space by electron-lucent, proteinaceous, and fibrillar material.
2. **Pure Platelet-vWF Thrombi:** Unlike Disseminated Intravascular Coagulation (DIC), the microthrombi in TTP are composed almost exclusively of aggregated platelets cemented by vWF, with minimal or sparse fibrin and complete absence of necrotizing transmural vasculitis.
3. **Glomerular Ischemia and Mesangiolysis:** Occlusion of pre-glomerular afferent arterioles and capillary loops leads to capillary collapse, dissolution of mesangial matrix (mesangiolysis), and ischemic tubular injury.

### Gross & Microscopic Pathology

> [!Warning] Diagram alert: 
> Histological appearance of renal glomerulus in thrombotic microangiopathy showing subendothelial widening platelet microthrombi and mesangiolysis
```mermaid
graph TD
    %% -------------------------------------------------------------
    %% 1. ETIOLOGY & PRECIPITATING CAUSES OF ADAMTS13 DEFICIENCY
    %% -------------------------------------------------------------
    subgraph S1 ["1. Causes & Etiology of ADAMTS13 Deficiency"]
        direction TB
        subgraph S1_A ["Genetic vs Autoimmune Mechanisms"]
            direction TB
            ETIO_CONG["Congenital TTP: Upshaw-Schulman Syndrome<br/>• Biallelic mutations in ADAMTS13 gene (chromosome 9q34)<br/>• Severe constitutive enzyme deficiency"]
            ETIO_ACQ["Acquired / Immune TTP (iTTP)<br/>• Polyclonal autoantibodies (predominantly IgG)<br/>• Neutralizes enzyme activity or accelerates clearance"]
        end
        subgraph S1_B ["Secondary Precipitants & Trigger Factors"]
            direction TB
            TRIG_1["Systemic Autoimmunity & Infection Triggers<br/>• Systemic Lupus Erythematosus (SLE), Antiphospholipid Syndrome (APS)<br/>• Acute systemic viral / bacterial infections, HIV infection"]
            TRIG_2["Physiologic Stress & Pharmacologic Triggers<br/>• Pregnancy & postpartum state (physiologic ADAMTS13 reduction)<br/>• Drugs: Ticlopidine, Clopidogrel, Calcineurin inhibitors, Mitomycin-C"]
        end
    end

    %% -------------------------------------------------------------
    %% 2. MOLECULAR PATHOGENESIS: ADAMTS13 TO ULVWF ACCUMULATION
    %% -------------------------------------------------------------
    subgraph S2 ["2. Molecular Pathogenesis: ADAMTS13 Deficiency to ULVWF"]
        direction TB
        DEF_ENZ["Severe ADAMTS13 Metalloprotease Deficiency<br/>• Plasma proteolytic cleavage activity falls < 10%"]
        VWF_FAIL["Loss of VWF Multimer Proteolytic Processing<br/>• Failure to cleave Tyr1605-Met1606 scissile bond in VWF A2 domain"]
        ULVWF_ACC["Accumulation of Ultra-Large VWF (ULVWF) Multimers<br/>• Hyperreactive multimeric strings remain tethered to endothelium"]
        SHEAR["Renal Microvascular Hemodynamic Shear Stress<br/>• Extreme fluid shear forces in afferent arterioles & glomeruli"]
        UNCOIL["Mechanical Shear-Induced Uncoiling of ULVWF<br/>• Elongates multimeric strings, exposing active platelet-binding A1 domains"]
        PLT_ADH["Platelet Adhesion & Tethering<br/>• Platelet glycoprotein receptors (GPIb-IX-V & GPIIb/IIIa) bind avidly to ULVWF"]
        MICRO_THROMB["Platelet Aggregation & Microvascular Thrombosis<br/>• Spontaneous formation of platelet-rich, fibrin-poor hyaline microthrombi"]
    end

    %% -------------------------------------------------------------
    %% 3. RENAL MICROVASCULAR PATHOLOGY (TTP IN KIDNEY CONTEXT)
    %% -------------------------------------------------------------
    subgraph S3 ["3. Renal Microvascular Thrombotic Microangiopathy (TMA)"]
        direction TB
        RENAL_OCCL["Microvascular Occlusion of Intrarenal Vasculature<br/>• Thrombi lodge in pre-glomerular afferent arterioles & glomerular capillary loops"]
        subgraph S3_MECH ["Parenchymal & Hemolytic Sequelae"]
            direction TB
            subgraph S3_COL1 ["Endothelial & Tissue Hypoxic Injury"]
                direction TB
                CAPILL_ENDOTH["Glomerular Capillary Endotheliosis<br/>• Endothelial swelling, subendothelial widening & mesangiolysis"]
                RENAL_ISCH["Renal Cortical Ischemia & Tubular Hypoxia<br/>• Ischemic acute tubular injury & focal cortical necrosis"]
            end
            subgraph S3_COL2 ["Mechanical Hemolytic Shear"]
                direction TB
                SHEAR_RBC["Microangiopathic RBC Fragmentation<br/>• High-velocity shearing of erythrocytes through turbulent microthrombi"]
                MAHA_SCHIST["Intravascular Hemolysis & Schistocytes<br/>• Coombs-negative microangiopathic hemolytic anemia (MAHA)"]
            end
        end
    end

    %% -------------------------------------------------------------
    %% 4. RENAL CLINICAL MANIFESTATIONS
    %% -------------------------------------------------------------
    subgraph S4 ["4. Renal Clinical Manifestations"]
        direction TB
        subgraph S4_COL1 ["Excretory & Glomerular Impairment"]
            direction TB
            CLIN_AKI["Acute Kidney Injury (AKI)<br/>• Progressive azotemia with abrupt elevation of Serum Creatinine & BUN"]
            CLIN_URINE["Active Urinary Sediment<br/>• Microscopic or Gross Hematuria & Mild-to-Moderate Proteinuria (< 2 g/day)"]
        end
        subgraph S4_COL2 ["Hemodynamic & Severe Manifestations"]
            direction TB
            CLIN_HTN["Renal-Mediated Hypertension<br/>• Arteriolar hypoperfusion triggers juxtaglomerular hyperreninemic RAAS activation"]
            CLIN_OLIG["Oliguria / Anuria<br/>• Secondary to widespread thrombotic occlusion of glomerular capillary beds"]
        end
    end

    %% -------------------------------------------------------------
    %% 5. DIAGNOSTIC INVESTIGATIONS
    %% -------------------------------------------------------------
    subgraph S5 ["5. Diagnostic Workup & Laboratory Investigations"]
        direction TB
        subgraph S5_COL1 ["Renal & Biochemical Assessment"]
            direction TB
            LAB_RFT["Renal Function & Metabolic Panel<br/>• ↑ Serum Creatinine, ↑ BUN, Hyperkalemia, Normal-Anion-Gap Metabolic Acidosis"]
            LAB_UA["Urinalysis & Urine Microscopy<br/>• Proteinuria, Dysmorphic Red Blood Cells, RBC casts, Granular tubular casts"]
            LAB_USG["Renal Ultrasound & Doppler Studies<br/>• Normal-to-enlarged kidneys with increased cortical echogenicity; rule out obstruction"]
        end
        subgraph S5_COL2 ["Hematologic, Hemolytic & Specific Assays"]
            direction TB
            LAB_CBC["Complete Blood Count & Smear<br/>• Severe consumptive Thrombocytopenia (< 30,000/μL) & Schistocytes > 1%"]
            LAB_HEM["Hemolytic & Coagulation Profile<br/>• Markedly ↑ LDH, ↓ Haptoglobin, Negative Direct Coombs, Normal PT/aPTT/Fibrinogen"]
            LAB_ASSAY["Confirmatory ADAMTS13 Assays<br/>• Severe ADAMTS13 activity < 10% & Anti-ADAMTS13 IgG inhibitor titer"]
        end
    end

    %% -------------------------------------------------------------
    %% 6. CLINICAL DECISION NODE & COMPREHENSIVE MANAGEMENT
    %% -------------------------------------------------------------
    subgraph S6 ["6. Clinical Decision Algorithm & Management Protocols"]
        direction TB
        DECISION{"Is Severe ADAMTS13 Deficiency Present?<br/>(Plasma Activity < 10% ± Anti-ADAMTS13 Inhibitor)"}

        DEC_YES["YES: Confirmed / High-Probability TTP<br/>(Thrombotic Thrombocytopenic Purpura)"]
        DEC_NO["NO: Alternative Thrombotic Microangiopathy<br/>(ADAMTS13 Activity ≥ 10%)"]

        RX_TTP["EMERGENCY COMPREHENSIVE TTP THERAPY (RENAL CONTEXT):<br/>• Therapeutic Plasma Exchange (TPE): Initiate immediately; 1.0–1.5 plasma volume daily with FFP replacement (removes pathogenic autoantibodies and ULVWF; replenishes functional ADAMTS13 protease)<br/>• Targeted Anti-VWF Nanobody: Caplacizumab (10 mg IV bolus before 1st TPE, then 10 mg SC daily post-TPE; binds VWF A1 domain to block platelet tethering)<br/>• Immunosuppression: High-dose Methylprednisolone (1 g/day IV × 3 days) followed by oral Prednisone (1 mg/kg/day) + Rituximab (anti-CD20, 375 mg/m² weekly × 4 doses)<br/>• Renal Supportive Management: Meticulous fluid & electrolyte balancing, careful blood pressure titration, and Hemodialysis / RRT for severe acute tubular necrosis or uremia<br/>• CRITICAL CONTRAINDICATION: Platelet transfusions are contraindicated (fuels intrarenal microvascular thrombosis and triggers stroke / renal infarction)"]

        RX_ALT["DIFFERENTIAL TMA TARGETED THERAPIES:<br/>• Atypical HUS (aHUS / Complement-Mediated): Anti-C5 Monoclonal Antibody (Eculizumab / Ravulizumab) to block terminal complement activation<br/>• STEC-HUS (Shiga Toxin E. coli): Strict renal supportive therapy & hemodialysis; avoid antibiotics and anti-motility agents<br/>• Drug-Induced TMA: Immediate discontinuation of causative drug (calcineurin inhibitors, antiplatelets, chemotherapeutic agents)<br/>• DIC / Sepsis: Targeted control of underlying sepsis, trauma, or obstetric trigger; blood products only if active bleeding"]
    end

    %% -------------------------------------------------------------
    %% FLOW CONNECTIONS (Forward Flow & Counter-Flow Feedback Loops)
    %% -------------------------------------------------------------
    ETIO_CONG --> DEF_ENZ
    ETIO_ACQ --> DEF_ENZ
    TRIG_1 --> ETIO_ACQ
    TRIG_2 --> ETIO_ACQ
    DEF_ENZ --> VWF_FAIL
    VWF_FAIL --> ULVWF_ACC
    ULVWF_ACC --> SHEAR
    SHEAR --> UNCOIL
    UNCOIL --> PLT_ADH
    PLT_ADH --> MICRO_THROMB
    MICRO_THROMB --> RENAL_OCCL
    RENAL_OCCL --> CAPILL_ENDOTH
    RENAL_OCCL --> SHEAR_RBC
    CAPILL_ENDOTH --> RENAL_ISCH
    SHEAR_RBC --> MAHA_SCHIST
    RENAL_ISCH --> CLIN_AKI
    RENAL_ISCH --> CLIN_URINE
    RENAL_ISCH --> CLIN_HTN
    RENAL_ISCH --> CLIN_OLIG
    CLIN_AKI --> LAB_RFT
    CLIN_URINE --> LAB_UA
    CLIN_OLIG --> LAB_USG
    MAHA_SCHIST --> LAB_CBC
    MAHA_SCHIST --> LAB_HEM
    MICRO_THROMB --> LAB_ASSAY
    LAB_RFT --> DECISION
    LAB_UA --> DECISION
    LAB_CBC --> DECISION
    LAB_HEM --> DECISION
    LAB_ASSAY --> DECISION
    DECISION -->|"Yes"| DEC_YES
    DECISION -->|"No"| DEC_NO
    DEC_YES --> RX_TTP
    DEC_NO --> RX_ALT
    RENAL_ISCH -. "Positive Feedback: Hypoxia & ischemia trigger further endothelial ULVWF exocytosis" .-> ULVWF_ACC
    CLIN_HTN -. "Positive Feedback: RAAS-induced HTN elevates intrarenal shear stress" .-> SHEAR

    %% -------------------------------------------------------------
    %% LINK STYLING: GREEN FOR FORWARD FLOW, ORANGE FOR FEEDBACK
    %% -------------------------------------------------------------
    linkStyle default stroke:#16a34a,stroke-width:2px,fill:none;
    linkStyle 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33 stroke:#16a34a,stroke-width:2px,fill:none;
    linkStyle 34,35 stroke:#ea580c,stroke-width:2.5px,stroke-dasharray: 5 5,fill:none;
```
- **Gross Appearance:** Kidneys may be normal in size or swollen with tiny, punctate subcapsular petechial hemorrhages, termed a **flea-bitten kidney** appearance.
- **Light Microscopy (LM):**
    - _Glomeruli:_ Capillary loops plugged with amorphous eosinophilic, PAS-positive hyaline microthrombi; capillary wall thickening and double contours ("tram-track" duplication of GBM) without inflammatory endocapillary hypercellularity.
    - _Arterioles:_ Mucoid intimal edema, concentric "onion-skin" intimal cellular proliferation, and luminal narrowing, occasionally with secondary microinfarctions.
    - _Tubulointerstitium:_ Secondary acute tubular injury (ATI/ATN) with hemoglobin casts, acute tubular necrosis, and patchy interstitial edema.
- **Immunofluorescence (IF):** Typically negative for specific immune deposits (no IgG, IgA, or C1q granular deposition, ruling out lupus nephritis or immune-complex glomerulonephritis). Non-specific focal staining for fibrin/fibrinogen and vWF may be seen in arteriolar thrombi.
- **Electron Microscopy (EM):** Marked subendothelial widening, detachment of endothelial cells, loss of endothelial fenestrations, and tactoids of platelet aggregates within the capillary lumen.

---

## 4. Clinical Presentation & The Classic Pentad

The historical "classic pentad" described by Moschcowitz is present in its entirety in fewer than 10% to 20% of patients at initial bedside evaluation. Clinical suspicion and emergent intervention require only the dyad of **microangiopathic hemolytic anemia** and **thrombocytopenia** in the absence of an alternative diagnosis.

### The Clinical Pentad Mnemonic: "FAT RN"

- **F — Fever:** Low-to-moderate grade, secondary to systemic microvascular tissue necrosis, ischemic hypothalamic disruption, or circulating inflammatory cytokines.
- **A — Anemia (MAHA):** Pallor, fatigue, jaundice, dark cola-colored urine (hemoglobinuria/urobilinogen), and dyspnea on exertion.
- **T — Thrombocytopenia:** Petechiae, ecchymoses, purpura, epistaxis, gingival oozing, or microscopic hematuria; typically profound (often < 20,000 to 30,000/$\mu$L), yet catastrophic spontaneous intracerebral hemorrhage is less frequent than in severe aplastic anemia.
- **R — Renal Dysfunction:** Hematuria, sub-nephrotic proteinuria, elevated serum creatinine, and oliguria (though frank anuric acute kidney failure is less common than in HUS).
- **N — Neurological Deficits:** Classically fluctuating, transient, and bizarre due to dynamic platelet microthrombosis in cerebral vessels: fluctuating confusion, encephalopathy, headache, visual field cuts, aphasia, focal hemiparesis, dysarthria, seizures, and coma.

### Spectrum of Renal Manifestations in the Nephrology Ward

```
Renal Involvement in TTP:
├── Microscopic / Macroscopic Hematuria (Erythrocyte leakage across damaged capillaries)
├── Non-Nephrotic Proteinuria (< 2 to 3 g/24 h; secondary to podocyte stress & tubular injury)
├── Mild to Moderate Acute Kidney Injury (Serum Creatinine 1.5 to 3.0 mg/dL)
├── Oliguria (Seen in ~5% to 15% of acute fulminant crises)
└── Uremic Complications (Metabolic acidosis, hyperkalemia requiring emergency renal replacement)
```

---

## 5. Diagnostic Evaluation & Laboratory Workup

### Laboratory Profile in the Kidney Unit

| Parameter                      | Observed Finding in Acute TTP                                                   | Diagnostic Interpretation & Significance                            |
| :----------------------------- | :------------------------------------------------------------------------------ | :------------------------------------------------------------------ |
| **Complete Blood Count (CBC)** | Hemoglobin marked reduction; Platelets typically $< 30,000/\mu\text{L}$         | Profound consumptive thrombocytopenia with mechanical anemia.       |
| **Peripheral Blood Film**      | **Schistocytes** ($> 1\%$ to $2\%$), helmet cells, polychromasia, nucleated RBCs | Pathognomonic hallmark of microvascular shear fragmentation (MAHA). |
|**Hemolysis Markers**|Marked $\uparrow$ Serum LDH, $\uparrow$ Indirect Bilirubin, $\downarrow\downarrow$ Serum Haptoglobin|Intravascular red cell breakdown releasing cytoplasmic LDH and free hemoglobin.|
|**Direct Antiglobulin (Coombs) Test**|**Negative** (Negative Direct & Indirect Coombs)|Confirms a _non-immune_ mechanical hemolytic etiology, ruling out AIHA / Evans syndrome.|
|**Coagulation Screen**|**Normal** PT, INR, aPTT, and Fibrinogen|Critical discriminator: primary platelet consumption occurs without widespread clotting factor consumption (excludes acute DIC).|
|**ADAMTS13 Activity Assay**|**$< 10\%$ of normal activity**|Confirms definitive diagnosis of TTP; sent prior to initiation of plasma exchange.|
|**ADAMTS13 Inhibitor / Antibody**|Positive neutralizing IgG autoantibodies in $> 80\%$ to $90\%$ of adult iTTP|Differentiates acquired autoimmune iTTP from congenital Upshaw-Schulman syndrome.|
|**Renal Panel & Urinalysis**|Elevated BUN and Creatinine; Microscopic hematuria, granular casts, mild proteinuria|Identifies intrinsic microvascular renal injury and ischemic tubular dysfunction.|

### Clinical Pre-Test Probability: The PLASMIC Score

Because ADAMTS13 activity assays often take several days to return from specialized reference laboratories, bedside risk stratification scores determine the urgency of initiating empiric therapy.

The PLASMIC score assesses 7 components (1 point each):

1. Platelet count $< 30,000/\mu\text{L}$
2. Hemolysis documentation (Reticulocytes $> 2.5\%$, Haptoglobin undetectable, or Indirect Bilirubin $> 2.0\text{ mg/dL}$)
3. Absence of active cancer
4. Absence of solid organ or stem cell transplant
5. MCV $< 90\text{ fL}$
6. INR $< 1.5$
7. Serum Creatinine $< 2.0\text{ mg/dL}$

- **Score 6–7 (High Risk):** 60% to 80% likelihood of severe ADAMTS13 deficiency ($\text{activity } < 10\%$). Mandates immediate emergency therapeutic plasma exchange.
- **Score 0–4 (Low Risk):** Low probability; warrants aggressive search for alternative TMAs (aHUS, secondary TMA, DIC).

---

## 6. Differential Diagnosis in the Nephrology Setting

Distinguishing TTP from other thrombotic microangiopathies and hematologic conditions presenting with renal dysfunction is vital:

|Diagnostic Entity|Primary Pathophysiology|Neurological vs. Renal Dominance|Coagulation Profile (PT/aPTT/Fibrinogen)|Distinctive Biomarkers & Features|
|:--|:--|:--|:--|:--|
|**TTP (Moschcowitz)**|Autoantibody / deficiency of ADAMTS13|**Neurological predominates**; Renal injury is usually mild-moderate|Normal|ADAMTS13 activity $< 10\%$; high response to TPE.|
|**STEC-HUS (Typical)**|Shiga toxin (Stx1/Stx2) causing endothelial cell apoptosis via Gb3|**Renal failure severe/dominant** (anuria, dialysis); CNS mild|Normal|Preceded by bloody diarrhea; stool Stx PCR / EHEC culture positive; normal ADAMTS13.|
|**Atypical HUS (aHUS)**|Unregulated alternative complement pathway activation (CFH, CFI, MCP, C3, CFB)|**Renal failure dominant** (rapid progression to ESRD); CNS variable|Normal|Low C3 with normal C4; normal ADAMTS13; responds to C5 inhibitors (eculizumab).|
|**Disseminated Intravascular Coagulation (DIC)**|Systemic tissue factor release and widespread coagulation cascade activation|Multi-organ failure; bleeding from venipuncture sites and orifices|**Severely Prolonged** PT/INR and aPTT; **Low Fibrinogen**; very high D-dimer|Driven by sepsis, trauma, or obstetrical emergencies; fragmented cells present but overt hemolytic jaundice rare.|
|**Preeclampsia / HELLP Syndrome**|Placental anti-angiogenic factors (sFlt-1) causing systemic endothelial dysfunction|Severe hypertension, headache, visual changes, severe RUQ liver pain|Usually normal or mild consumption in advanced stages|Third-trimester pregnancy/postpartum; AST/ALT elevated; delivery triggers prompt resolution.|
|**Catastrophic APS (CAPS)**|Thrombogenic anti-phospholipid antibodies ($\beta_2\text{GPI}$, Anticardiolipin, Lupus Anticoagulant)|Multiple simultaneous micro/macrovascular occlusions across $\ge 3$ organs|Prolonged baseline aPTT that fails to correct on mixing (lupus anticoagulant)|Triple-positive aPL profile; livedo reticularis, large-vessel strokes, and adrenal hemorrhage.|

---

## 7. Management Protocol in the Kidney Unit

Acute TTP is a medical emergency. Once suspected based on MAHA and thrombocytopenia, therapy must be instituted within 4 to 8 hours without waiting for confirmatory ADAMTS13 laboratory results.

```
Diagnostic Suspicion: MAHA (Schistocytes) + Thrombocytopenia
                  │
                  ▼
Draw baseline blood: ADAMTS13 activity & inhibitor titer
                  │
                  ▼
Initiate Emergency Triad immediately:
├── 1. Therapeutic Plasma Exchange (TPE) (1.0 to 1.5 plasma volumes with FFP)
├── 2. High-Dose Corticosteroids (IV Methylprednisolone or Oral Prednisone)
└── 3. Caplacizumab (anti-vWF nanobody) + Rituximab (anti-CD20)
                  │
                  ▼
Monitor Renal Status & Fluid Balance:
├── Strict I/O, Electrolytes, Serum Creatinine
└── Intermittent Hemodialysis if refractory hyperkalemia, uremia, or volume overload
```

### 1. Therapeutic Plasma Exchange (TPE) — The Cornerstone

- **Mechanism:** Removes the high-titer anti-ADAMTS13 autoantibodies, inflammatory cytokines, and ultra-large vWF multimers, while simultaneously infusing healthy donor fresh frozen plasma (FFP) to restore active ADAMTS13 protease.
- **Regimen:**
    - Volume: 1.0 to 1.5 plasma volumes ($40 \text{ to } 60\text{ mL/kg}$) daily.
    - Replacement Fluid: Fresh Frozen Plasma (FFP), solvent-detergent treated plasma, or cryosupernatant.
    - Vascular Access: Rigid, double-lumen internal jugular or femoral central dialysis catheter (subclavian lines are generally avoided to reduce hemothorax risk in extreme thrombocytopenia).
    - Target Endpoints: Continue daily TPE until the platelet count normalizes ($> 150,000/\mu\text{L}$) and serum LDH normalizes for at least 2 consecutive days, accompanied by neurological recovery.
    - _Refractory Cases:_ Twice-daily TPE can be instituted if the patient shows neurological progression or persistent severe microvascular ischemia.

### 2. Immunosuppression

- **Systemic Corticosteroids:**
    - Suppress autoantibody synthesis and down-regulate endothelial inflammation.
    - Dosing: Methylprednisolone $1000\text{ mg}$ IV daily for 3 days for severe cerebral/cardiac involvement, or Oral Prednisone $1\text{ mg/kg/day}$, followed by a slow taper upon platelet count recovery.
- **Rituximab (Anti-CD20 Monoclonal Antibody):**
    - Administered as $375\text{ mg/m}^2$ IV weekly for 4 doses.
    - Eliminates pathogenic B-cell clones producing anti-ADAMTS13 antibodies, drastically reducing the duration of TPE, the hospital stay, and late relapses.

### 3. Targeted Anti-vWF Therapy: Caplacizumab

- **Mechanism:** A humanized bivalent nanobody directed against the A1 domain of vWF. It competitively inhibits the interaction between vWF and the platelet glycoprotein Ib-IX-V receptor, immediately halting microvascular thrombosis and platelet consumption.
- **Dosing:** $10\text{ mg}$ IV bolus prior to the first TPE, followed by $10\text{ mg}$ subcutaneous daily injection following each daily TPE session, continuing for 30 days after stopping TPE.
- **Clinical Impact:** Rapidly accelerates platelet recovery, reduces refractoriness, and reduces early thrombotic events.

### 4. Nephrology-Specific Supportive Interventions

- **Fluid & Electrolyte Homeostasis:** Patients with intrinsic AKI are at high risk of volume overload, particularly given the large oncotic/fluid shifts during plasma exchange. Careful intake-output charting and loop diuretics (when oliguria is absent) are utilized.
- **Renal Replacement Therapy (RRT):**
    - Indicated for refractory hyperkalemia, severe metabolic acidosis, uremic encephalopathy, or pulmonary edema unresponsive to medical diuresis.
    - Intermittent Hemodialysis (IHD) or Continuous Renal Replacement Therapy (CRRT) should be scheduled separately from TPE sessions to avoid dialyzing therapeutic medications or competing for vascular access.
- **Strict Blood Pressure Control:** Accelerated hypertension exacerbates microvascular shear stress and worsens mechanical hemolysis. Control with intravenous agents (e.g., nicardipine, labetalol) without inducing acute hypotension is essential.

### 5. Critical Contraindications & Practice Pitfalls

|Intervention|Status in Acute TTP|Pathophysiological Rationale & Clinical Danger|
|:--|:--|:--|
|**Platelet Transfusions**|**ABSOLUTELY CONTRAINDICATED** (unless life-threatening catastrophic hemorrhage occurs)|Infusing new platelets provides fuel to the fire, promoting extensive new microvascular platelet-vWF thrombosis, triggering acute myocardial infarction, stroke, or sudden arrest.|
|**Renal Biopsy**|**CONTRAINDICATED in the acute phase**|Profound thrombocytopenia ($< 30,000/\mu\text{L}$) creates severe risk of perinephric exsanguination; diagnosis is clinical and serological.|
|**Delaying TPE for ADAMTS13 results**|**PROHIBITED**|Mortality increases significantly with each hour TPE is delayed; start empiric therapy based on MAHA + Thrombocytopenia alone.|

---

## 8. Prognosis, Complications & Relapse Monitoring

### Clinical Prognosis

- Prior to the introduction of therapeutic plasma exchange, mortality in acute TTP exceeded 90%. With modern multimodal therapy (TPE, corticosteroids, rituximab, caplacizumab), survival exceeds 85% to 90%.
- Renal recovery is generally favorable; unlike STEC-HUS or atypical HUS, most surviving TTP patients achieve near-complete restoration of baseline glomerular filtration rate, with fewer than 5% requiring permanent maintenance hemodialysis.

### Relapse Monitoring

- **Relapse Rate:** 25% to 45% of patients experience a clinical relapse, predominantly within the first 1 to 2 years following an acute episode.
- **Surveillance:** Serial outpatient monitoring of platelet counts, serum LDH, and periodic **ADAMTS13 activity assays** is necessary.
- **Preemptive Intervention:** A drop of ADAMTS13 activity to $< 10\%$ during clinical remission indicates high risk of impending microvascular relapse, justifying preemptive outpatient B-cell depletion therapy with **rituximab** to ablate recurrent anti-ADAMTS13 autoantibodies.

# Hemolytic Uremic Syndrome (HUS): Nephrology & Clinical Medicine Compendium

## 1. Overview & Core Definition

Hemolytic Uremic Syndrome (HUS) is a severe, life-threatening form of **thrombotic microangiopathy (TMA)** primarily characterized by microvascular endothelial injury, non-immune mechanical hemolytic anemia, consumptive thrombocytopenia, and acute kidney injury.

In contrast to Thrombotic Thrombocytopenic Purpura (TTP)—where cerebral microvascular occlusion typically dominates—the microvascular bed of the kidney bears the primary pathological brunt in HUS.

### The Diagnostic Triad

1. **Microangiopathic Hemolytic Anemia (MAHA):** Non-immune (Coombs-negative) intravascular hemolysis characterized by fragmented red blood cells (_schistocytes_, helmet cells) on peripheral blood film.
2. **Thrombocytopenia:** Consumptive drop in platelets (typically $20,000\text{ to }100,000/\mu\text{L}$), resulting from microvascular platelet aggregation.
3. **Acute Kidney Injury (AKI):** Intrinsic microvascular renal failure ranging from asymptomatic hematuria and proteinuria to severe oligoanuric renal failure requiring renal replacement therapy.

---

## 2. Classification & Etiological Spectrum

> [!Warning]diagram alert: classification tree of hemolytic uremic syndrome branching into stec hus atypical complement mediated hus and secondary causes

```
                             Hemolytic Uremic Syndrome (HUS)
                                           │
         ┌─────────────────────────────────┼────────────────────────────────┐
         ▼                                 ▼                                ▼
  Typical / STEC-HUS               Atypical HUS (aHUS)               Secondary HUS
 (Shiga Toxin-Mediated)           (Complement-Mediated)           (Non-Complement / Other)
         │                                 │                                │
 ├── EHEC (O157:H7, O104:H4)       ├── Genetic Mutations:           ├── S. pneumoniae (Neuraminidase)
 └── Shigella dysenteriae 1        │   (CFH, CFI, MCP/CD46,         ├── Drug-induced (CNIs, Chemo)
                                   │    CFB, C3, Thrombomodulin)    ├── Pregnancy / HELLP Syndrome
                                   └── Acquired Autoantibodies:     ├── Autoimmune (SLE, Scleroderma)
                                       (Anti-Factor H / DEAP-HUS)   └── Post-BMT / HSCT-TMA
```

### 1. Typical HUS (STEC-HUS / Diarrhea-Associated / $D^+$ HUS)

- Accounts for approximately 85% to 90% of all childhood HUS cases.
- **Primary Pathogens:**
    - **Enterohemorrhagic _Escherichia coli_ (EHEC):** Serotype **O157:H7** is the classic and most common pathogen worldwide; other non-O157 strains include O104:H4 (responsible for the 2011 European outbreak), O111, and O26.
    - **_Shigella dysenteriae_ Type 1:** Produces classical Shiga toxin; a historically major cause of dysentery-associated HUS in developing nations.
- **Transmission:** Ingestion of undercooked contaminated beef ("hamburger disease"), unpasteurized milk, contaminated water, or direct fecal-oral contact.

### 2. Atypical HUS (aHUS / Non-Diarrheal / $D^-$ HUS)

- Represents 5% to 10% of cases; occurs across all age groups and carries a high risk of progression to end-stage renal disease (ESRD) and death if untreated.
- **Etiology:** Uncontrolled, dysregulated activation of the **alternative complement pathway** on host endothelial surfaces.
    - _Loss-of-function mutations_ in complement regulatory proteins: **Complement Factor H (CFH)** (most common, accounting for 25% to 30%), **Complement Factor I (CFI)**, and **Membrane Cofactor Protein (MCP / CD46)**.
    - _Gain-of-function mutations_ in effector complement genes: **Complement Component 3 (C3)** and **Complement Factor B (CFB)**.
    - _Acquired autoantibodies:_ **Anti-CFH autoantibodies**, frequently associated with complete homozygous deletion of _CFHR1_ and _CFHR3_ genes (termed **DEAP-HUS**: Deficiency of CFHR plasma proteins and Factor H Autoantibody Positive).

### 3. Secondary HUS

- **Infectious (Non-STEC):** _Streptococcus pneumoniae_ producing **neuraminidase**, which cleaves sialic acid from cell surfaces.
- **Drug-Induced Thrombotic Microangiopathy (DITMA):**
    - _Calcineurin inhibitors (CNIs):_ Tacrolimus, Cyclosporine.
    - _Chemotherapeutic agents:_ Mitomycin-C, Gemcitabine, Cisplatin.
    - _Anti-VEGF agents:_ Bevacizumab.
    - _Antiplatelet agents:_ Ticlopidine, Clopidogrel.
    - _Immune-mediated:_ Quinine.
- **Systemic Diseases & Clinical Conditions:** Severe Preeclampsia / HELLP syndrome, Scleroderma renal crisis, Malignant hypertension, Systemic Lupus Erythematosus (SLE), Catastrophic Antiphospholipid Syndrome (CAPS), and Hematopoietic Stem Cell Transplantation (HSCT-TMA).

---

## 3. Pathophysiology & Molecular Mechanisms

> [!Warning] Diagram alert: 
> Molecular flowchart comparing shiga toxin gb3 binding in stec hus versus uncontrolled c5b9 alternative complement activation in atypical hus leading to renal microvascular thrombosis

### Pathogenesis of STEC-HUS (Shiga Toxin Axis)

1. **Intestinal Colonization:** Ingestion of EHEC leads to bacterial adherence to colonic enterocytes via the locus of enterocyte effacement (LEE) pathogenicity island, producing attaching-and-effacing ($A/E$) lesions and bloody enteritis.
2. **Systemic Translocation:** Shiga toxins (**Stx1, Stx2 / Stx2a**, also termed _verotoxins_) cross the disrupted intestinal mucosal barrier and enter the systemic bloodstream, binding to circulating cells (neutrophils and RBCs).
3. **Targeting Renal Microvasculature:** Shiga toxin has a strong tropism for cell-surface **globotriaosylceramide (Gb3)** glycolipid receptors, which are abundantly expressed on renal glomerular endothelial cells, mesangial cells, and tubular epithelial cells (particularly in children).
4. **Endothelial Apoptosis & Swelling:** The catalytic A-subunit of Shiga toxin is endocytosed, cleaves the 28S rRNA of the 60S ribosomal subunit, halts protein synthesis, and triggers cellular apoptosis.
5. **Microthrombus Formation:** Endothelial injury causes cellular detachment, exposure of subendothelial collagen, release of ultra-large von Willebrand factor (vWF) multimers, and local platelet activation with microvascular thrombosis.

### Pathogenesis of Atypical HUS (Complement Dysregulation Axis)

1. **The Alternative Pathway "Tick-Over":** The alternative complement pathway maintains low-level spontaneous baseline activation via spontaneous C3 hydrolysis ($C3(H_2O)$), generating initial C3 convertase ($C3bBb$).
2. **Loss of Surface Protection:** Under normal physiological conditions, regulatory proteins located on host endothelial membranes (CFH, CFI, and CD46/MCP) bind C3b and accelerate the decay of C3 convertase, protecting self-cells from bystander lysis.
3. **Unchecked Amplification Loop:** Mutations in regulatory genes (e.g., $CFH$, $CFI$, $MCP$) or gain-of-function mutations ($C3$, $CFB$) disrupt host protection. When triggered by a minor infection, pregnancy, or surgery, the alternative pathway amplifies unchecked.
4. **Membrane Attack Complex (MAC / C5b-9) Assembly:** Uncontrolled C3 convertase drives formation of C5 convertase ($C3bBbC3b$), cleaving C5 into C5a (potent anaphylatoxin) and C5b, assembling the **terminal complement complex (MAC / C5b-9)** directly on glomerular endothelial cells.
5. **Endothelial Necrosis & Microthrombosis:** MAC insertion disrupts the endothelial membrane, inducing swelling, extensive subendothelial expansion, and localized platelet-fibrin microthrombi.

### Pathogenesis of _S. pneumoniae_-Associated HUS

- Virulent strains produce **neuraminidase**, an enzyme that cleaves surface N-acetylneuraminic acid (sialic acid) residues from RBCs, platelets, and glomerular endothelium.
- This enzymatic cleavage unmasks the cryptic **Thomsen-Friedenreich antigen (T-antigen)**.
- Preformed, circulating host **IgM antibodies** bind directly to the exposed T-antigen, initiating agglutination, severe intravascular hemolysis, and glomerular microvascular thrombosis.

---

## 4. Renal Pathology & Histopathology in the Kidney Unit

The histological signature of HUS within the kidney is **Thrombotic Microangiopathy (TMA)**.

### Renal Compartmental Histology

> [!Warning] Diagram alert: 
> Microscopic diagram of a glomerulus in hemolytic uremic syndrome displaying endotheliosis subendothelial lucency mesangiolysis and arteriolar fibrin thrombi

- **Gross Appearance:** Symmetrically enlarged, swollen, pale kidneys; the cortical and subcapsular surfaces often show pinpoint petechial hemorrhages, termed the **"flea-bitten kidney"**. In severe or prolonged ischemia, patchy or diffuse bilateral **renal cortical necrosis** may develop.
- **Light Microscopy (LM):**
    - _Glomeruli:_ Capillaries are occluded by pale, amorphous **platelet-fibrin thrombi**; marked swelling and hypertrophy of endothelial cells (**glomerular endotheliosis**), creating a "bloodless" capillary lumen.
    - _Mesangium:_ **Mesangiolysis** (dissolution and detachment of mesangial cells and matrix), with capillary ballooning and microaneurysm formation.
    - _Capillary Wall:_ Chronic or resolving lesions show subendothelial widening with double contours or **"tram-track"** appearance on silver methenamine staining due to new basement membrane synthesis beneath detached endothelial cells.
    - _Arterioles & Interlobular Arteries:_ Mucoid intimal edema, endothelial necrosis, and severe concentric proliferation of smooth muscle cells giving an **"onion-skin" pattern** with luminal obliteration.
    - _Tubulointerstitium:_ Marked acute tubular injury (ATI/ATN), epithelial flattening, tubular lumen dilation with erythrocyte and hemoglobin casts, and patchy cortical necrosis.
- **Immunofluorescence (IF):**
    - Prominent staining for **fibrin and fibrinogen** along glomerular capillary loops, mesangium, and within arteriolar thrombi.
    - **C3 deposition** is frequently seen in arteriolar walls and capillary loops in complement-mediated atypical HUS.
    - **Absence of specific immune-complex deposits:** Negative for IgG, IgA, IgM, and C1q (no "full house" pattern), distinguishing HUS from lupus nephritis and post-infectious glomerulonephritis.
- **Electron Microscopy (EM):**
    - Marked subendothelial expansion by electron-lucent, floccose, proteinaceous material separating the endothelial cell from the lamina densa of the glomerular basement membrane.
    - Platelet fragments, fibrin tactoids, and loss of endothelial cell fenestrations.

---

## 5. Clinical Presentation & Symptomatology

### Clinical Phenotypes: STEC-HUS vs. Atypical HUS

```
STEC-HUS Timeline:
Day 0: Ingestion of contaminated food/water (Incubation: 3 to 8 days)
 │
Day 3 to 5: Severe abdominal cramps, watery diarrhea rapidly turning into bloody dysentery
 │
Day 6 to 8: Resolution of diarrhea begins, but sudden onset of pallor, dark urine, and oliguria
 │
Day 7 to 10: Full-blown TMA: Severe AKI, hypertension, petechiae, fluid overload
```

### Manifestations by Organ System in the Kidney Ward

#### 1. Renal System (Dominant Target)

- **Oliguria or Anuria:** Occurs in more than 60% of pediatric and adult patients admitted to the kidney unit; may persist from several days to weeks.
- **Fluid Overload:** Edema, periorbital puffiness, jugular venous distention, and flash pulmonary edema secondary to sudden reduction in GFR.
- **Severe Hypertension:** Frequently volume-dependent and exacerbated by hyperreninemia from ischemic afferent arteriolar occlusion; can precipitate hypertensive encephalopathy.
- **Urinary Findings:** Smoky or cola-colored urine, microscopic/gross hematuria, dysmorphic RBCs, granular and red cell casts, and sub-nephrotic proteinuria (1 to 2 g/day).

#### 2. Hematologic & Reticuloendothelial System

- Sudden onset of severe pallor, extreme lethargy, and mild unconjugated scleral icterus (hemolytic jaundice).
- Petechiae, purpura, and mucosal bleeding (epistaxis, gingival bleeding) secondary to consumptive thrombocytopenia; however, spontaneous catastrophic bleeding is rare.

#### 3. Gastrointestinal System

- Severe prodromal abdominal pain, tenesmus, and profuse bloody diarrhea (hemorrhagic colitis) in STEC-HUS.
- Bowel wall ischemia, rectal prolapse, pancreatitis (causing transient or permanent diabetes mellitus), and hepatomegaly with transaminitis.

#### 4. Central Nervous System (Extrarenal Complications)

- Caused by microvascular cerebral thrombosis, severe uremia, or malignant hypertension.
- Manifestations include lethargy, irritability, confusion, visual disturbances, focal neurological deficits, and generalized tonic-clonic seizures.
- **Posterior Reversible Encephalopathy Syndrome (PRES):** Symmetrical vasogenic subcortical white-matter edema in the parieto-occipital lobes on neuroimaging.

#### 5. Cardiovascular System

- Microvascular coronary thrombosis leading to troponin elevation, arrhythmias, congestive heart failure, and pericardial effusions.

### Clinical Mnemonic: The "3-H" Triad of HUS

- **H — Hemolysis (Microangiopathic):** Schistocytes, elevated LDH, low haptoglobin, negative Coombs.
- **H — Hemostasis Derangement:** Consumptive thrombocytopenia, petechiae, normal PT/aPTT.
- **H — Hydronephric/Hemodynamic Collapse:** Severe Acute Kidney Injury (Oliguria, Azotemia, Hypertension).

---

## 6. Diagnostic Evaluation & Laboratory Workup

### Laboratory Profile in the Nephrology Ward

|Category|Diagnostic Investigation|Classic Finding in Acute HUS|Pathophysiological Significance|
|:--|:--|:--|:--|
|**Hematology**|Complete Blood Count (CBC)|Anemia (Hb often $< 8\text{ g/dL}$); Platelets $< 100,000/\mu\text{L}$ (commonly $30,000\text{ to }60,000/\mu\text{L}$)|Consumptive microvascular destruction of erythrocytes and platelets.|
||Peripheral Blood Smear|**Schistocytes** ($> 1\%$ to $2\%$), helmet cells, burr cells, polychromasia, nucleated RBCs|Mechanical bisection of red cells traversing occluded microvasculature.|
|**Hemolysis Workup**|Reticulocyte Count|Elevated ($> 3\%$ to $5\%$)|Compensatory erythroid marrow response to rapid peripheral hemolysis.|
||Serum Lactate Dehydrogenase (LDH)|Markedly elevated (often $> 1000\text{ U/L}$)|Intracellular release from lysed erythrocytes and ischemic renal tissue.|
||Serum Haptoglobin|Severely decreased or undetectable|Extravasated free plasma hemoglobin binds and consumes haptoglobin.|
||Direct Antiglobulin Test (DAT/Coombs)|**Negative** (except in _S. pneumoniae_-HUS)|Confirms non-immune, mechanical hemolysis; rules out AIHA and Evans syndrome.|
|**Coagulation Screen**|PT, INR, and aPTT|**Normal**|Primary microvascular platelet aggregation without systemic clotting factor consumption (rules out DIC).|
||Fibrinogen & D-Dimer|Fibrinogen normal or slightly elevated; D-dimer normal or mildly elevated|Excludes consumptive coagulopathy of acute DIC.|
|**Renal Panel**|Serum Urea & Creatinine|Markedly elevated (acute azotemia)|Severe decline in glomerular filtration rate.|
||Serum Electrolytes|**Hyperkalemia**, metabolic acidosis, hyperphosphatemia, hypocalcemia|Retention of metabolic waste and cellular destruction during acute renal shutdown.|
||Urinalysis & Microscopy|Microscopic/gross hematuria, dysmorphic RBCs, granular casts, proteinuria ($< 2\text{ g/day}$)|Glomerular capillary endotheliosis and tubular injury.|
|**Microbiology (STEC)**|Stool Culture|Colorless colonies on **Sorbitol-MacConkey (SMAC)** agar|EHEC O157:H7 does not ferment sorbitol, unlike normal _E. coli_ flora.|
||Stool Toxin Assays|Enzyme Immunoassay (EIA) / ELISA for Shiga toxins; Stool PCR for _stx1_ / _stx2_ genes|Confirms STEC-mediated HUS.|
|**Complement & Genetics (aHUS)**|Serum Complement Levels|**Low C3, Normal C4** in up to 50% of aHUS|Confirms selective alternative complement pathway activation.|
||Anti-Factor H Antibody Screen|Elevated anti-CFH IgG titer via ELISA|Diagnoses autoimmune DEAP-HUS.|
||Genetic & Exome Sequencing|Screen for mutations in _CFH, CFI, MCP, CFB, C3, THBD_|Establishes definitive molecular etiology and guides transplant planning.|
|**Differential Testing**|ADAMTS13 Activity Assay|**Normal ($> 10\%$ to $20\%$)**|Rules out Thrombotic Thrombocytopenic Purpura (TTP).|

---

## 7. Differential Diagnosis in the Kidney Unit

Distinguishing HUS from other microangiopathic and systemic diseases is vital, as management pathways diverge substantially.

|Disease Entity|Primary Pathogenic Defect|Renal Involvement|Coagulation Profile|Complement Levels (C3, C4)|Distinguishing Diagnostic Feature|
|:--|:--|:--|:--|:--|:--|
|**STEC-HUS**|Shiga toxin (Stx1/2) binding to endothelial Gb3|**Severe AKI** (frequently oligoanuric)|Normal PT, aPTT; normal fibrinogen|Normal|History of bloody diarrhea; stool positive for Stx/EHEC; normal ADAMTS13.|
|**Atypical HUS (aHUS)**|Unregulated alternative complement pathway activation|**Severe AKI** (high progression to ESRD)|Normal PT, aPTT; normal fibrinogen|**Low C3, Normal C4** (in 50%)|No diarrheal prodrome; positive complement genetic mutation / anti-CFH; normal ADAMTS13.|
|**TTP**|Severe deficiency of ADAMTS13 ($< 10\%$)|Mild renal dysfunction (BUN/Cr mildly elevated)|Normal PT, aPTT; normal fibrinogen|Normal|Dominant fluctuating neurological deficits; ADAMTS13 activity $< 10\%$.|
|**DIC**|Widespread activation of systemic coagulation cascade|Moderate (secondary to hypotension / microthrombi)|**Prolonged PT/INR, aPTT; Low Fibrinogen**; very high D-dimer|Variable consumption|Overt systemic bleeding (puncture sites); driven by severe sepsis, trauma, or obstetric catastrophe.|
|**Malignant Hypertension**|Extreme arteriolar shear stress ($BP \ge 200/140\text{ mmHg}$)|Rapidly progressive azotemia, proteinuria|Normal coagulation|Normal|Severe bilateral papilledema (grade IV retinopathy); onion-skin arteriolar hypertrophy.|
|**HELLP Syndrome**|Placental anti-angiogenic factors (sFlt-1)|Mild to moderate AKI in 50%|Usually normal; mild DIC in late stages|Normal|Occurs in 3rd trimester of pregnancy; marked elevation of transaminases (AST/ALT); resolves with delivery.|

---

## 8. Management Protocol in the Kidney Unit

Management depends strictly on the underlying etiology: supportive therapy for STEC-HUS versus targeted complement blockade for atypical HUS.

> [!Warning]diagram alert: clinical management algorithm for patients presenting to the kidney unit with hus differentiating supportive care in stec hus from eculizumab therapy in atypical hus

```
                 Patient with Triad: MAHA + Thrombocytopenia + AKI
                                         │
                 ┌───────────────────────┴───────────────────────┐
                 ▼                                               ▼
         Diarrheal Prodrome                               No Diarrhea / Adult
        (Suspected STEC-HUS)                             (Suspected aHUS)
                 │                                               │
   ├── Stool for EHEC culture & Stx PCR           ├── STAT ADAMTS13 activity (rule out TTP)
   └── Bloods for baseline complement             ├── Complement panel (C3, C4, CFH, anti-CFH)
                 │                                └── Initiate TPE if TTP cannot be excluded
                 ▼                                               │
       STEC-HUS Management:                                      ▼
   ├── Vigorous Isotonic Hydration                aHUS Confirmed (ADAMTS13 > 10%):
   ├── NO Antibiotics (Contraindicated)           ├── 1st Line: C5 Blockade (Eculizumab / Ravulizumab)
   ├── NO Antimotility Agents                     ├── Administer Meningococcal Vaccination + Prophylaxis
   ├── Avoid Platelet Transfusions                ├── If Anti-CFH Autoantibodies: TPE + Immunosuppression
   └── Renal Replacement Therapy (Dialysis)       └── Renal Replacement Therapy as needed
```

### 1. Management of Typical (STEC-HUS)

- **Supportive Care (Mainstay):**
    - **Volume Management & Hydration:** Early, aggressive volume expansion with isotonic crystalloids (e.g., normal saline at maintenance to $1.5\times$ maintenance) during the diarrheal phase improves renal microvascular perfusion, attenuates ischemic tubular necrosis, and reduces the need for dialysis.
    - Once oligoanuria or fluid overload is established, strict fluid restriction is enforced (insensible fluid losses plus urine output) to prevent flash pulmonary edema and congestive heart failure.
- **Electrolyte & Acid-Base Management:** Correct severe metabolic acidosis and hyperkalemia with potassium-restricted diet, sodium polystyrene sulfonate or patiromer, and IV calcium gluconate/insulin-glucose for cardiac stabilization.
- **Indications for Renal Replacement Therapy (RRT):**
    - Performed in up to 50% of children with STEC-HUS.
    - _Indications:_ Refractory fluid overload / pulmonary edema, symptomatic uremia (encephalopathy, pericarditis), refractory hyperkalemia ($K^+ > 6.5\text{ mEq/L}$), or severe metabolic acidosis ($HCO_3^- < 10\text{ to }12\text{ mEq/L}$).
    - _Modality:_ Intermittent hemodialysis (IHD) or continuous renal replacement therapy (CRRT) in hemodynamically unstable adults; peritoneal dialysis (PD) is often preferred in young infants.
- **Management of Anemia:**
    - Transfuse packed red blood cells (PRBC) slowly when hemoglobin drops below $6\text{ to }7\text{ g/dL}$ or if tissue hypoxia is evident.

### 2. Critical Contraindications in STEC-HUS

|Intervention|Recommendation|Pathophysiological Danger|
|:--|:--|:--|
|**Antibiotic Administration**|**CONTRAINDICATED in children with STEC**|Antibiotics (e.g., fluoroquinolones, beta-lactams) trigger bacterial SOS responses, causing mass lysis of _E. coli_ and sudden, massive release of intracellular Shiga toxins into the gut lumen, drastically increasing the incidence and severity of HUS.|
|**Antimotility Agents**|**CONTRAINDICATED**|Agents like loperamide or diphenoxylate reduce intestinal peristalsis, prolonging mucosal contact and systemic absorption of Shiga toxins.|
|**Platelet Transfusion**|**CONTRAINDICATED** (unless life-threatening catastrophic bleeding occurs)|Infused platelets aggregate in the injured microcirculation, promoting new microthrombi and worsening renal and cerebral ischemia ("fueling the fire").|

### 3. Management of Atypical HUS (aHUS)

- **First-Line Therapy: Terminal Complement (C5) Blockade:**
    - **Eculizumab:** A recombinant humanized IgG2/4 monoclonal antibody directed against complement protein **C5**. It binds with high affinity to C5, preventing its cleavage into C5a and C5b, thereby blocking the downstream assembly of the cytotoxic Membrane Attack Complex (MAC / C5b-9).
    - **Ravulizumab:** A second-generation, longer-acting engineered C5 inhibitor administered intravenously every 8 weeks (compared to every 2 weeks for eculizumab), providing sustained complement suppression.
    - _Clinical Impact:_ Halts mechanical hemolysis, normalizes platelet counts, stabilizes or reverses acute kidney injury, and significantly reduces progression to end-stage renal disease.
    - _Mandatory Precaution:_ **Meningococcal Infection Risk:** Blocking terminal complement increases the risk of invasive _Neisseria meningitidis_ infections up to 2000-fold. Patients must receive tetravalent meningococcal conjugate (MenACWY) and serogroup B (MenB) vaccines, alongside prophylactic antibiotics (e.g., oral ciprofloxacin or penicillin) for at least 2 to 4 weeks post-vaccination.
- **Therapeutic Plasma Exchange (TPE) / Plasma Infusion (PI):**
    - Serves as an empiric bridge while awaiting ADAMTS13 assays (to treat potential TTP) or if complement inhibitors are unavailable.
    - Infuses functional complement regulators (Factor H, Factor I) and removes dysfunctional proteins or circulating autoantibodies.
- **Management of Autoimmune DEAP-HUS (Anti-CFH Autoantibodies):**
    - Combination of **Plasma Exchange** (to remove circulating anti-CFH antibodies) plus **Immunosuppression** (Corticosteroids, Cyclophosphamide, or Rituximab) to suppress pathogenic B-cell antibody synthesis.

### 4. Management of Secondary HUS Variants

- **_S. pneumoniae_-Associated HUS:**
    - Treat the primary pneumococcal focus (meningitis, pneumonia, empyema) with intravenous antibiotics (e.g., Ceftriaxone, Vancomycin).
    - **Blood Product Warning:** Avoid unwashed donor platelets, fresh frozen plasma (FFP), or unwashed whole blood; donor plasma contains preformed adult anti-T IgM antibodies, which bind to exposed T-antigens and worsen hemolysis. Only **washed packed red blood cells** should be transfused.
- **Drug-Induced TMA:** Immediately discontinue the offending pharmacological agent (e.g., tacrolimus, gemcitabine, mitomycin-C).

---

## 9. Prognosis, Long-Term Renal Sequelae & Follow-up

### STEC-HUS

- Acute mortality has dropped below 3% to 5% with modern dialytic and supportive care.
- Approximately 70% to 80% of children achieve complete recovery of renal function within weeks.
- However, long-term follow-up reveals that **20% to 30%** of patients manifest insidious chronic kidney disease (CKD), persistent hypertension, or proteinuria years later due to secondary focal segmental glomerulosclerosis (FSGS) from hyperfiltration injury of damaged nephrons.
- _Poor Prognostic Indicators:_ Prolonged anuria ($> 10\text{ to }14\text{ days}$), severe CNS involvement, and persistent leukocytosis ($WBC > 20,000/\mu\text{L}$) during the acute phase.

### Atypical HUS (aHUS)

- Historically carried a dismal prognosis: 50% progressed to ESRD or died within one year of presentation, and disease recurrence following renal transplantation exceeded 60% to 80% (particularly with _CFH_ mutations).
- With the advent of early C5 inhibition (eculizumab/ravulizumab), hematological remission is achieved in over 85%, and renal function is preserved or significantly improved.
- **Renal Transplantation:** Patients with membrane-bound mutations (such as _MCP / CD46_) have a low recurrence rate post-transplant because the donor allograft carries normal membrane-bound MCP. Conversely, mutations in circulating factors (_CFH, CFI, C3_) carry high recurrence rates and require prophylactic eculizumab coverage or combined **liver-kidney transplantation** to replace the liver-derived mutant complement proteins.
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
