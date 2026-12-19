---
status: pending
tags: []
subject: Pediatrics
topic: Kidney And Urinary Tract Disorders
up: 368
---
# Acute kidney Injury
### Definition and Staging
Acute Kidney Injury (AKI) denotes an abrupt reduction in kidney function, resulting in the retention of nitrogenous wastes and other metabolic derangements. The hallmark features are a progressive rise in plasma [[Kidney function tests|Creatinine]] and Urea, accompanied by Oliguria or Anuria, though non-oliguric AKI may occasionally occur. 

**KDIGO Criteria for Staging of AKI in Children**
*Note: Only one criterion (creatinine or urine output) needs to be fulfilled to qualify for a stage.*

| Stage | Serum Creatinine Criteria | Urine Output Criteria |
| :--- | :--- | :--- |
| **Stage 1** | Increase of ≥0.3 mg/dL over 48 hours, OR ≥150–200% (1.5 to 2-fold) increase from baseline in the last 7 days. | <0.5 mL/kg/hour for >6 hours |
| **Stage 2** | Increase to >200–300% (>2 to 3-fold) from baseline. | <0.5 mL/kg/hour for >12 hours |
| **Stage 3** | Increase to >300% (>3-fold) from baseline, OR Serum creatinine ≥4.0 mg/dL with an acute increase of ≥0.5 mg/dL. *(Also applies to patients on [[Kidney Replacement Therapy]] or eGFR <35 mL/min/1.73 m²)* | <0.3 mL/kg/hour for 24 hours, OR Anuria for >12 hours |

### Etiology and Classification
AKI is classically categorized into three groups based on the anatomical location of the primary defect:
#### 1. Prerenal AKI (Reduced Renal Perfusion)
Secondary to systemic hypovolemia or isolated renal hypoperfusion. The renal parenchyma is structurally intact.
*   **Hypovolemia:** Severe dehydration (e.g., acute gastroenteritis), hemorrhage, [[Diabetic Ketoacidosis]], burns.
*   **Third-space fluid losses:** Septicemia, [[Pediatrics/Jignotes/Kidney And Urinary Tract Disorders/Nephrotic Syndrome|Nephrotic Syndrome]].
*   **Decreased effective circulating volume:** Congestive Heart Failure, perinatal asphyxia.
*   **Medications:** ACE inhibitors, diuretics.
#### 2. Intrinsic Renal AKI (Renal Parenchymal Damage)
Prolonged prerenal insults progress to structural damage.
*   **[[Acute kidney Injury|Acute Tubular Necrosis]] (ATN):** Occurs secondary to prolonged ischemia/hypoperfusion, nephrotoxic drugs (aminoglycosides, NSAIDs, radiocontrast), exogenous toxins (envenomations, diethylene glycol), or endogenous toxins (Intravascular Hemolysis, Hemoglobinuria, Tumor Lysis Syndrome).
*   **Vascular/Microvascular:** [[Hemolytic Uremic Syndrome]] (most common cause of AKI in children in some regions), Renal Vein Thrombosis (especially in neonates).
*   **Glomerular:** [[Glomerulonephritis]] (e.g., post-infectious GN, [[Systemic Lupus Erythematosus]], [[Henoch-Schönlein Purpura|IgA Vasculitis]]).
*   **Tubulointerstitial:** [[Glomerulonephritis#Interstitial Nephritis|Interstitial Nephritis]] (drug-induced, infection-related).
*   **Infections:** Malaria, dengue, leptospirosis, scrub typhus.
#### 3. Post-renal AKI (Obstructive)
Results from mechanical obstruction in the urinary collecting system.
*   Congenital anomalies: Posterior Urethral Valves (PUV), bilateral pelviureteric junction (PUJ) obstruction, ureterocele.
*   Acquired: Urolithiasis (renal calculi), urethral stricture, neurogenic bladder.
### Pathophysiology
*   **Prerenal:** Reduced perfusion drops the Glomerular Filtration Rate (GFR). Kidneys compensate by maximally conserving sodium and water (intact tubular function). This state is rapidly reversible with fluid resuscitation.
*   **Intrinsic (ATN):** Severe ischemia or toxins cause uniform epithelial damage (predominantly in proximal tubules). Glomerular filtrate leaks back across the damaged epithelium into the circulation, and cellular debris forms casts that mechanically obstruct the tubules, leading to persistent Oliguria.

### Clinical Evaluation and Approach

> [!warning] Diagram Alert
> Flowchart detailing the diagnostic approach to a child presenting with Acute Kidney Injury, differentiating pre-renal, intrinsic, and post-renal causes based on clinical history, ultrasound findings, and urinary indices.
```mermaid
graph TD
    A[Child Presenting with Acute Kidney Injury] --> B[1. Patient Symptoms]

    subgraph Symptoms ["1. Patient Symptoms"]
        B --> B1[Reduced Urine Output / Oliguria < 0.5 mL/kg/hr]
        B --> B2[Edema / Facial Puffiness / Fluid Retention]
        B --> B3[Systemic Symptoms: Vomiting, Diarrhea, Fever, Cola-colored Urine]
    end

    B1 & B2 & B3 --> C[2. Clinical Features & Physical Examination]

    subgraph Clinical ["2. Clinical Features & Initial Findings"]
        C --> C1[Pre-Renal Suspicion:<br/>Dehydration, Tachycardia, Shock,<br/>Hypotension, Dry Mucous Membranes]
        C --> C2[Intrinsic Renal Suspicion:<br/>Hypertension, Purpuric Rash,<br/>Preceding Sore Throat/Dysentery, Anasarca]
        C --> C3[Post-Renal Suspicion:<br/>Palpable Bladder, Poor/Dribbling Stream,<br/>Flank Mass, Severe Abdominal/Pelvic Pain]
    end

    C1 --> D[3. Investigations & Laboratory Diagnostic Indices]
    C2 --> D
    C3 --> D

    subgraph Investigations ["3. Investigations & Findings"]
        D --> D_Lab[Initial Blood Work:<br/>Elevated Serum Urea & Creatinine,<br/>Hyperkalemia, Hyponatremia, Metabolic Acidosis]

        D --> D_Urine[Urinary Indices & Microscopy]
        D_Urine --> D_Urine_Pre[Pre-Renal Pattern:<br/>• Urine Osmolality: > 500 mOsm/kg<br/>• Urinary Sodium: < 20 mEq/L<br/>• Fractional Excretion Na FENa: < 1%<br/>• Urinalysis: Bland / Hyaline Casts]
        D_Urine --> D_Urine_Int[Intrinsic Pattern:<br/>• Urine Osmolality: < 350 mOsm/kg<br/>• Urinary Sodium: > 40 mEq/L<br/>• Fractional Excretion Na FENa: > 1-2%<br/>• Urinalysis: Granular Casts, RBC Casts, Proteinuria]
        D_Urine --> D_Urine_Post[Post-Renal Pattern:<br/>• Variable Urinary Osmolality & Sodium<br/>• Urinalysis: Normal or Hematuria/Pus cells]

        D --> D_USG[Abdominal Ultrasonography USG]
        D_USG --> D_USG_Pre[USG Pre-Renal:<br/>Normal renal size & parenchymal structure,<br/>No pelvicalyceal dilatation]
        D_USG --> D_USG_Int[USG Intrinsic:<br/>Normal or enlarged echogenic kidneys,<br/>Loss of corticomedullary differentiation]
        D_USG --> D_USG_Post[USG Post-Renal:<br/>Hydronephrosis, Pelvicalyceal dilatation,<br/>Hydroureter, Bladder distension / PUV signs]
    end

    D_Urine_Pre & D_USG_Pre --> E1[4. Diagnosis: Pre-Renal AKI<br/>Etiology: Hypovolemia, Sepsis, Hemorrhage]
    D_Urine_Int & D_USG_Int --> E2[4. Diagnosis: Intrinsic AKI<br/>Etiology: Acute Tubular Necrosis, Glomerulonephritis, HUS]
    D_Urine_Post & D_USG_Post --> E3[4. Diagnosis: Post-Renal AKI<br/>Etiology: Posterior Urethral Valves, Urolithiasis, PUJO]

    subgraph Management ["4. Diagnosis & Treatment"]
        E1 --> Tx1[Pre-Renal Management:<br/>• Restore Intravascular Volume: Fluid bolus 10-20 mL/kg Isotonic Saline<br/>• Treat underlying cause Dehydration/Shock<br/>• Discontinue nephrotoxic drugs & diuretics]
        E2 --> Tx2[Intrinsic Management:<br/>• Strict Fluid Restriction: Insensible losses + Urine output<br/>• Correct Hyperkalemia & Acidosis<br/>• Disease-specific therapy Steroids, Immunosuppression, Plasma Exchange<br/>• Initiate Dialysis / KRT if refractory fluid overload or uremia]
        E3 --> Tx3[Post-Renal Management:<br/>• Immediate Bladder Catheterization to relieve retention<br/>• Urgent Pediatric Urology Consultation<br/>• Surgical/Endoscopic intervention Valve fulguration, Nephrostomy, Stenting]
    end
```
*   **History:** Focus on fluid losses (vomiting, diarrhea, hemorrhage), exposure to nephrotoxic agents, recent infections (pharyngitis/pyoderma), or signs of systemic disease (rash, joint pains). 
*   **Physical Examination:** Assess for volume depletion (tachycardia, delayed capillary refill, dry mucosa), fluid overload (edema, hypertension, congestive heart failure), and palpable bladder or abdominal masses (obstructive causes).
*   **Imaging:** **Ultrasonography** is the ideal first-line imaging tool as it is independent of renal function. It assesses renal size, structural anomalies, pelvicalyceal dilatation (post-renal), and calculi. Doppler ultrasound evaluates for Renal Vein Thrombosis.

#### Laboratory Evaluation: Prerenal vs. Intrinsic AKI
A crucial step is differentiating prerenal azotemia from intrinsic renal failure (Acute Tubular Necrosis). 

| Parameter | Prerenal AKI | Intrinsic Renal AKI (ATN) |
| :--- | :--- | :--- |
| **Urine Osmolality** | > 500 mOsm/kg (Concentrated) | < 350 mOsm/kg (Dilute) |
| **Urinary Sodium** | < 20 mEq/L (Maximal conservation) | > 40 mEq/L (Tubular wasting) |
| **Fractional Excretion of Sodium (FENa)** | < 1% | > 1% |
| **Blood Urea : Creatinine Ratio** | High (Disproportionately elevated urea) | Normal or Low |
| **Urine Microscopy** | Normal, hyaline casts | Granular casts, cellular debris |

*Note: Novel biomarkers (e.g., NGAL, KIM-1, Cystatin C) are increasingly recognized for early detection of AKI before creatinine rises.*

#### Indications for Kidney Biopsy in AKI
Routine biopsy is rarely required. It is indicated if:
1.  Rapidly progressive or non-resolving Glomerulonephritis.
2.  Suspicion of underlying systemic disorders (e.g., Systemic Lupus Erythematosus, IgA Vasculitis).
3.  Clinical diagnosis of ATN or Hemolytic Uremic Syndrome where significant dysfunction persists beyond 2–3 weeks.
4.  Suspected Interstitial Nephritis.
5.  Etiology remains unclear despite non-invasive evaluation.
### Management
Management relies on identifying the etiology, providing supportive care, maintaining fluid/electrolyte balance, and treating life-threatening complications.
#### 1. Fluid Management
*   **Fluid Repletion (Prerenal AKI):** Infuse 20–30 mL/kg of isotonic crystalloids (Normal Saline or Ringer's Lactate) over 45–60 minutes. If hypovolemia is the sole cause, urine output should improve (~2 mL/kg over 2-3 hours). If oliguria persists after adequate hydration, IV [[Furosemide]] (1-1.5 mg/kg) may be trialed.
*   **Fluid Restriction (Established AKI):** Once euvolemia is achieved and intrinsic AKI is established, restrict daily fluid intake to **insensible water losses (300–400 mL/m²/day) + urine output + extrarenal losses** (e.g., drains, vomiting). With appropriate restriction, the child should lose 0.5–1% of body weight daily.
#### 2. Dietary and General Measures
*   **Nutrition:** AKI is a hypercatabolic state. Provide maximum tolerated calories (60–80 Cal/kg). Protein should be optimized: 1.0–1.2 g/kg in infants, and 0.8–1.2 g/kg in older children.
*   **Medications:** Strictly avoid nephrotoxic drugs (aminoglycosides, NSAIDs, contrast agents). Adjust doses of renally excreted medications.
#### 3. Management of Complications

| Complication | Medical Management |
| :--- | :--- |
| **Fluid Overload** | Strict fluid restriction. Diuretics (IV Furosemide 2–4 mg/kg). Consider dialysis if refractory. |
| **Pulmonary Edema** | Oxygen therapy, IV Furosemide, endotracheal intubation/ventilation if severe, Dialysis. |
| **Severe Hypertension** | **Symptomatic/Emergency:** IV Sodium nitroprusside infusion, IV Furosemide, sublingual/oral Nifedipine. <br> **Asymptomatic:** Oral Amlodipine, Prazosin, Labetalol, Clonidine. |
| **Metabolic Acidosis** | IV [[Sodium bicarbonate]] (indicated if pH < 7.0 or HCO3 < 18 mEq/L). Give carefully to avoid exacerbating fluid overload or precipitating hypocalcemia. |
| **Hyperkalemia** | **1. Membrane Stabilization:** IV 10% Calcium gluconate (0.5–1 mL/kg). <br> **2. Intracellular Shift:** Nebulized Salbutamol, IV [[Glucose\|Dextrose]] + [[Insulin]] (0.1 U/kg), IV Sodium bicarbonate. <br> **3. Excretion:** Kayexalate (calcium/sodium resonium), Dialysis. |
| **Hyponatremia** | Usually dilutional; managed by strict fluid restriction. If symptomatic (seizures/coma): IV 3% Hypertonic saline (6–12 mL/kg over 30-90 mins). |
| **Hypocalcemia** | 10% Calcium gluconate (0.5 mL/kg/hr IV slow infusion). Monitor for bradycardia. |
| **Hyperphosphatemia** | Dietary phosphate restriction. Phosphate binders (oral [[Calcium carbonate]] or Sevelamer). |
| **Severe Anemia** | Packed red blood cells transfusion (3–5 mL/kg aliquots to avoid volume overload). |

*Mnemonic for acute indications for Dialysis:* **AEIOU**
*   **A** - **A**cidosis (severe, refractory to medical management, HCO3 <10 mEq/L)
*   **E** - **E**lectrolyte abnormalities (refractory Hyperkalemia >6.5 mEq/L, severe hypo/hypernatremia)
*   **I** - **I**ntoxications (dialyzable toxins)
*   **O** - **O**verload of fluid (cumulative fluid overload >10% of body weight, pulmonary edema refractory to diuretics)
*   **U** - **U**remic symptoms (uremic encephalopathy, pericarditis)

#### 4. Kidney Replacement Therapy (Dialysis Modalities)
*   **[[Peritoneal Dialysis]] (PD):** Preferred in infants and hemodynamically stable children. Technically easier and widely available. 
*   **Hemodialysis (HD):** Requires vascular access and technical expertise. Preferred for rapid clearance of toxins/fluid.
*   **Continuous Kidney Replacement Therapy (CKRT):** Includes modalities like Continuous Venovenous Hemofiltration (CVVH). Indicated for hemodynamically unstable, critically ill children (e.g., septic shock) where slow, precise volume and solute shifts are required.

### Acute Kidney Injury in the Newborn
Neonates are highly susceptible to AKI. 
*   **Common Causes:** Perinatal hypoxemia/birth asphyxia, respiratory distress syndrome, sepsis, hypovolemia, twin-to-twin transfusion, maternal ACE inhibitors, and Renal Vein Thrombosis. AKI may also be the first sign of congenital anomalies (CAKUT).
*   **Diagnosis:** Normal neonatal creatinine initially reflects maternal levels and should fall <0.5 mg/dL by 5-7 days. Failure to decrease, a rise of 0.3 mg/dL within 48h, or oliguria (<1 mL/kg/hr) indicates neonatal AKI. Stage 3 AKI is marked by Serum Cr > 2.5 mg/dL.
*   **Management Considerations:** Fluid restriction must account for high insensible losses (radiant warmers/phototherapy). Peritoneal Dialysis is the preferred KRT but must be managed carefully as abdominal distention can compromise respiration. Dialysis fluids must be meticulously warmed to prevent hypothermia.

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
