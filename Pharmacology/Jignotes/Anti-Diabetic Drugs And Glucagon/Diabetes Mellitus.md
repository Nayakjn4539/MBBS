---
status: pending
tags: []
subject: Pharmacology
topic: Anti-Diabetic Drugs And Glucagon
up: 248
---

# Diabetes Mellitus (Type 1 and Type 2)

Diabetes mellitus is a chronic metabolic disorder characterized by persistent [[Diabetes Mellitus|hyperglycemia]] resulting from inadequate insulin secretion, decreased responsiveness to endogenous [[insulin]], or both. Left untreated, it leads to severe acute and chronic complications. 

### Classification and Pathophysiology
| Feature | [[Type 1 Diabetes Mellitus]] (IDDM) | [[Type 2 Diabetes Mellitus]] (NIDDM) |
| :--- | :--- | :--- |
| **Pathogenesis** | Autoimmune destruction of pancreatic [[beta cells]]; absolute insulin deficiency. | Insulin resistance in peripheral tissues combined with inadequate insulin secretion. |
| **Onset** | Usually juvenile (childhood/adolescence). | Usually adult-onset (associated with obesity and sedentary lifestyle). |
| **Endogenous Insulin** | Absent. | Normal, elevated, or subsequently decreased. |
| **Primary Treatment** | Exogenous insulin is mandatory. | Diet, exercise, and oral hypoglycemic agents; insulin if needed. |
| **Acute Complication** | [[Diabetic ketoacidosis]] (DKA). | Hyperglycemic hyperosmolar state (HHS). |

---

# Diabetes Management

> [!warning] Diagram Alert
> Flowchart comparing the mechanism of action of different classes of anti-diabetic drugs on the pancreas, liver, gut, and kidneys
```mermaid
flowchart LR
    subgraph PANCREAS["1. PANCREAS (Islet Beta & Alpha Cells)"]
        direction TB
        P_SU["Sulfonylureas & Meglitinides<br/>(Glipizide, Glimepiride, Gliclazide, Repaglinide)"] -->|"Bind SUR1 subunit & block ATP-sensitive K+ (K_ATP) channels → Cell depolarization → Opening of voltage-gated Ca2+ channels → Ca2+ influx"| P_SU_OUT["Stimulate exocytosis of stored insulin from pancreatic β-cells (Glucose-independent)"]

        P_GLP1["GLP-1 Receptor Agonists<br/>(Liraglutide, Semaglutide, Dulaglutide, Exenatide)"] -->|"Bind Gs-coupled GLP-1 receptors on islet cells → Activate adenylyl cyclase → Increase intracellular cAMP & PKA"| P_GLP1_OUT["Enhance glucose-dependent insulin secretion from β-cells & suppress inappropriate glucagon release from α-cells"]

        P_DPP4["DPP-4 Inhibitors<br/>(Sitagliptin, Linagliptin, Vildagliptin, Saxagliptin)"] -->|"Inhibit Dipeptidyl Peptidase-4 enzyme → Prevent inactivation & degradation of endogenous GLP-1 and GIP"| P_DPP4_OUT["Sustain active incretin levels → Promote glucose-dependent insulin release & decrease glucagon levels"]
    end

    subgraph LIVER["2. LIVER (Hepatic Tissue)"]
        direction TB
        L_MET["Biguanides<br/>(Metformin)"] -->|"Activate AMP-activated protein kinase (AMPK) & inhibit mitochondrial respiratory complex I"| L_MET_OUT["Suppress hepatic gluconeogenesis & glycogenolysis → Significantly reduce hepatic glucose output"]

        L_TZD["Thiazolidinediones / TZDs<br/>(Pioglitazone, Rosiglitazone)"] -->|"Bind & activate nuclear PPAR-γ receptors → Heterodimerize with RXR to regulate transcription of insulin-responsive genes"| L_TZD_OUT["Increase hepatic & peripheral insulin sensitivity, enhance glucose uptake, and suppress gluconeogenesis"]
    end

    subgraph GUT["3. GUT (Gastrointestinal Tract)"]
        direction TB
        G_AGI["α-Glucosidase Inhibitors<br/>(Acarbose, Voglibose, Miglitol)"] -->|"Competitively inhibit intestinal brush-border α-glucosidase enzymes (sucrase, maltase, amylase)"| G_AGI_OUT["Delay enzymatic cleavage & absorption of complex carbohydrates → Blunt postprandial glucose spikes"]

        G_GLP1["GLP-1 Receptor Agonists<br/>(Liraglutide, Semaglutide, Exenatide)"] -->|"Activate central hypothalamic & peripheral enteric GLP-1 receptors"| G_GLP1_OUT["Slow gastric emptying rate & enhance satiety signals → Decrease postmeal glucose influx & reduce food intake"]

        G_AML["Amylin Analogues<br/>(Pramlintide)"] -->|"Bind central amylin receptors in the hindbrain"| G_AML_OUT["Delay gastric emptying, suppress postprandial glucagon secretion, and foster satiety"]

        G_MET["Biguanides<br/>(Metformin)"] -->|"Direct interaction with intestinal mucosa"| G_MET_OUT["Slow intestinal absorption of hexose sugars & increase intestinal anaerobic glycolysis"]
    end

    subgraph KIDNEYS["4. KIDNEYS (Renal Tubules)"]
        direction TB
        K_SGLT2["SGLT-2 Inhibitors<br/>(Dapagliflozin, Empagliflozin, Canagliflozin, Ertugliflozin)"] -->|"Reversibly block Sodium-Glucose Cotransporter-2 in the luminal membrane of the Proximal Convoluted Tubule (PCT)"| K_SGLT2_OUT["Prevent renal glucose reabsorption (~90% capacity) → Induce therapeutic glucosuria & osmotic diuresis"]
    end
```
## 1. Insulin and Insulin Analogs
Insulin is a polypeptide hormone synthesized by the beta cells of the [[pancreas]]. It lowers blood glucose by inhibiting hepatic [[gluconeogenesis]] and stimulating glucose uptake by the liver, muscle, and adipose tissue. 
Insulin replacement is mandatory in **Type 1 Diabetes Mellitus**, gestational diabetes requiring medication, acute hyperglycemic emergencies, perioperative procedures, and progressive **Type 2 Diabetes Mellitus** with β-cell failure.

Insulin preparations are classified based on their onset and duration of action:
*   **Rapid-Acting Insulins**: Insulin lispro, Insulin aspart, Insulin glulisine. Given immediately before meals to control postprandial hyperglycemia.
*   **Short-Acting Insulins**: Regular insulin. The only insulin that can be administered intravenously, making it the drug of choice for diabetic ketoacidosis (DKA).
*   **Intermediate-Acting Insulins**: NPH insulin (Neutral Protamine Hagedorn). 
*   **Long-Acting Insulins**: Insulin glargine (peakless, provides basal coverage), Insulin detemir, Insulin degludec. 
*   **Inhaled Insulin**: Technosphere insulin, contraindicated in patients with chronic pulmonary diseases like asthma or COPD.
#### Regimens & Administration
- **Multiple Daily Injections (MDI / Basal-Bolus Regimen)**: Combines a once or twice-daily long-acting basal analogue with premeal rapid-acting analogue doses calculated from the patient's **insulin-to-carbohydrate ratio** and **blood glucose correction factor**.
- **Continuous Subcutaneous Insulin Infusion (CSII / Insulin Pump)**: Delivers continuous rapid-acting analogue basal rates supplemented by mealtime boluses. Advanced **Hybrid Closed-Loop Systems (Artificial Pancreas)** link real-time CGM data with automated pump algorithms.
- **Pre-mixed Insulins**: Fixed ratios of short/rapid and intermediate insulins (e.g., 70/30, 50/50) injected twice daily before breakfast and dinner.
- **Complications of Insulin**: Hypoglycemia, weight gain, lipohypertrophy or lipoatrophy at injection sites, and short-term peripheral edema.
> [!warning] Diagram Alert
> Time-action profile graph showing plasma insulin levels over 24 hours, comparing rapid-acting, short-acting, intermediate-acting, and long-acting insulins

## 2. Oral Hypoglycemic Agents (OHAs)
### A. [[Biguanides]]
*   **Prototype**: [[Anti-Diabetic Drugs|Metformin]].
*   **Mechanism of Action**: Acts as an **insulin sensitizer**. Primarily reduces hepatic gluconeogenesis and improves peripheral glucose uptake. Requires the presence of insulin but does *not* stimulate insulin secretion (euglycemic agent).
*   **Clinical Utility**: First-line drug of choice for Type 2 Diabetes Mellitus; uniquely reduces macrovascular events and aids in weight loss.
*   **Dosing:**  Initiated at **500 mg 1–2 times daily with food** and titrated to **1 g twice daily**.
*   **Adverse Effects**: Gastrointestinal upset (diarrhea, nausea), [[vitamin B12 deficiency]] (with long-term use). 
*   **Contraindications**: Renal dysfunction (high risk of potentially fatal [[Metabolic Acidosis|lactic acidosis]]), acute myocardial infarction, severe [[heart failure]], and sepsis. Half dose in tissue hypoxia/shock, or severe hepatic failure due to the risk of **lactic acidosis**.
### B. [[Sulfonylureas]]
*   **Prototypes**: Second-generation agents include Glipizide, Glyburide (Glibenclamide), and Glimepiride.
*   **Mechanism of Action**: Insulin secretagogues. They bind to the sulfonylurea receptor (SUR1) on pancreatic beta cells, blocking ATP-sensitive K+ channels. This causes cell depolarization, calcium influx, and subsequent exocytosis of insulin granules.
*   **Adverse Effects**: High risk of [[Hypoglycemia in neonate|hypoglycemia]] and weight gain.
### C. [[Meglitinides]] (Glinides)
*   **Prototypes**: Repaglinide, Nateglinide.
*   **Mechanism of Action**: Act identically to sulfonylureas (block ATP-sensitive K+ channels) but have a more rapid onset and shorter duration of action.
*   **Clinical Utility**: Highly effective for controlling postprandial hyperglycemia. Safe to use in renal failure.
### D. [[Thiazolidinediones]] (TZDs / Glitazones)
*   **Prototypes**: Pioglitazone, Rosiglitazone.
*   **Mechanism of Action**: Insulin sensitizers. Bind to and activate the PPAR-gamma (Peroxisome Proliferator-Activated Receptor-gamma), a nuclear receptor that regulates the transcription of genes involved in glucose and lipid metabolism.
*   **Adverse Effects**: Fluid retention/[[edema]], weight gain, increased risk of bone fractures, and potential for worsening heart failure. 
*   **Contraindications**: Congestive heart failure and hepatic disease.
### E. [[Alpha-Glucosidase Inhibitors]]
*   **Prototypes**: Acarbose, Miglitol.
*   **Mechanism of Action**: Reversibly inhibit the alpha-glucosidase enzyme located in the intestinal brush border. This delays the digestion and absorption of complex carbohydrates, blunting postprandial hyperglycemia.
*   **Adverse Effects**: Flatulence, diarrhea, and abdominal bloating.
*   **Clinical Pearl**: If hypoglycemia occurs in a patient taking these drugs (due to concurrent insulin/secretagogue use), it *must* be treated with simple [[glucose]] (dextrose), not sucrose or complex carbohydrates, because the breakdown of complex sugars is blocked.
### F. DPP-4 Inhibitors (Gliptins)
*   **Prototypes**: Sitagliptin, Vildagliptin, Saxagliptin, Linagliptin.
*   **Mechanism of Action**: Inhibit the dipeptidyl peptidase-4 (DPP-4) enzyme, thereby preventing the degradation of endogenous incretins like GLP-1 (Glucagon-Like Peptide-1) and GIP. This results in glucose-dependent insulin secretion and suppressed [[glucagon]] release.
*   **Clinical Pearl**: Linagliptin undergoes primarily hepatic and biliary excretion, meaning it does not require dose adjustment in renal failure.
### G. SGLT-2 Inhibitors (Gliflozins)
*   **Prototypes**: Canagliflozin, Dapagliflozin, Empagliflozin.
*   **Mechanism of Action**: Inhibit the sodium-glucose cotransporter 2 (SGLT-2) in the proximal convoluted tubule of the kidney, preventing renal glucose reabsorption and promoting urinary glucose excretion (glycosuria).
*   **Benefits**: Produce weight loss, lower blood pressure, and are cardioprotective #pgmedicine  (reduce cardiovascular mortality and hospitalization for heart failure).
*   **Adverse Effects**: Increased risk of genital mycotic infections (candidiasis), urinary tract infections (UTIs), and rare euglycemic diabetic ketoacidosis.
- **Cardiorenal Indications**: Strongly indicated as first-line add-on drugs for patients with **Atherosclerotic Cardiovascular Disease (ASCVD), Heart Failure (HF), or Chronic Kidney Disease (CKD) with albuminuria**, substantially reducing HF hospitalizations, cardiovascular mortality, and renal disease progression.
## 3. Injectable Non-Insulin Therapies
### A. GLP-1 Receptor Agonists (Incretin Mimetics)
*   **Prototypes**: Exenatide, Liraglutide, Dulaglutide, Semaglutide.
*   **Mechanism of Action**: Synthetically mimic the action of GLP-1. They stimulate glucose-dependent insulin secretion, inhibit glucagon release, delay gastric emptying, and promote central satiety.
*   **Benefits**: Significant weight loss and proven cardiovascular benefit #pgmedicine (reduced risk of MI, stroke).
*   **Adverse Effects**: Nausea, vomiting, and a risk of acute [[Acute Pancreatitis|pancreatitis]].
### B. Amylin Analogs
*   **Prototype**: Pramlintide.
*   **Mechanism of Action**: Synthetic analog of amylin, a hormone co-secreted with insulin. Suppresses postprandial glucagon secretion, slows gastric emptying, and increases satiety.
*   **Clinical Utility**: Approved for use in *both* Type 1 and Type 2 DM as an adjunct to mealtime insulin.
### C. Dual GIP/GLP-1 Receptor Agonists (Tirzepatide):
- Dual receptor agonist delivering potent HbA1c reduction and weight loss.

## 4. Management of Acute Hyperglycemic Emergencies

|Parameter / Feature|Diabetic Ketoacidosis (DKA)|Hyperglycaemic Hyperosmolar State (HHS)|
|:--|:--|:--|
|**Typical Population**|Type 1 DM (and ketosis-prone Type 2 DM)|Older Type 2 DM patients|
|**Plasma Glucose**|> 11.0–13.9 mmol/L (> 200–250 mg/dL)|> 30.0 mmol/L (> 600 mg/dL)|
|**Serum Ketones & Acidosis**|β-hydroxybutyrate > 3.0 mmol/L; pH < 7.30; HCO3 < 15–18 mmol/L|Ketones < 3.0 mmol/L; pH > 7.30; HCO3 > 15–18 mmol/L|
|**Serum Osmolality**|Variable / Mildly elevated|Severe hyperosmolality (> 320 mOsm/kg)|
|**Average Fluid Deficit**|~6 Liters|9–12 Liters|
#### Protocols
1. **Intravenous Fluid Resuscitation**:
    - **DKA**: Infuse 0.9% NaCl (1 L in 1st hour, faster if hypotensive), followed by 2–4 L over subsequent hours. Switch to 10% (or 5%) dextrose when blood glucose falls below **14 mmol/L (250 mg/dL)** while maintaining insulin infusion to clear ketosis.
    - **HHS**: Rehydrate with 0.9% NaCl (or 0.45% NaCl if corrected sodium > 155 mmol/L), aiming for a positive fluid balance of 2–3 L in the first 6 hours and 3–6 L by 12 hours.
2. **Insulin Therapy**:
    - **DKA**: Continuous regular IV insulin infusion at **0.1 U/kg/hr**. Target a steady blood glucose fall of **3–6 mmol/L/hr (55–110 mg/dL/hr)**.
    - **HHS**: Low-dose IV insulin (**0.05–0.1 U/kg/hr**) introduced once fluid resuscitation is established or if significant ketonemia is present.
3. **Potassium Management**:
    - Total body potassium is depleted. Add **20–40 mmol KCl per liter of IV fluid** once serum K+ falls below 5.2–5.5 mmol/L.
    - If serum K+ is **< 3.3–3.5 mmol/L**, withhold insulin until potassium is restored to prevent cardiac arrhythmias.
4. **Bicarbonate**: Routine IV bicarbonate is **not recommended** in DKA as it fails to improve outcomes, can cause paradoxical CSF acidosis, and may trigger cerebral edema; reserved only for severe acidemia with **pH < 6.9–7.0**.
5. **Thromboprophylaxis**: Prophylactic **low-molecular-weight heparin (LMWH)** is indicated due to severe hyperviscosity and thromboembolic risk.
## 5. Management of Hypoglycemia
- **Definition**: Capillary or plasma glucose **< 3.9 mmol/L (< 70 mg/dL)** or **< 4.0 mmol/L ("4 is the floor")**.
- **Conscious Patient (Self-Treated)**:
    - Administer **10–20 g of fast-acting oral carbohydrate** (e.g., 5–7 glucose tablets, 150–200 mL pure fruit juice or sugary drink).
    - Recheck blood glucose after 15 minutes; if still < 4.0 mmol/L, repeat treatment.
    - Once glucose > 4.0 mmol/L, follow with a long-acting complex carbohydrate snack.
- **Unconscious / Severe Hypoglycemia**:
    - Administer **75–100 mL of 20% dextrose (or 150–200 mL of 10% dextrose)** IV over 15 minutes, or **1 mg IM Glucagon**.
## 6. Chronic Complications & Cardiovascular Risk Management
- **Diabetic Nephropathy (Diabetic Kidney Disease)**:
    - **Screening**: Annual urinary albumin-to-creatinine ratio (ACR) and eGFR. Microalbuminuria is defined as ACR 2.5–30 mg/mmol in men and 3.5–30 mg/mmol in women.
    - **Management**: Glycemic control, BP control using **ACE inhibitors or ARBs** (reduces efferent arteriolar constriction and intraglomerular pressure), **SGLT2 inhibitors**, and non-steroidal mineralocorticoid antagonists (**Finerenone**).
- **Diabetic Retinopathy**:
    - **Screening**: Annual digital retinal photography or dilated eye examination.
    - **Management**: Glycemic and BP control. **Pan-retinal laser photocoagulation** for proliferative retinopathy; **intravitreal anti-VEGF injections** (e.g., Ranibizumab) for clinically significant macular edema.
- **Diabetic Neuropathy**:
    - **Distal Symmetric Sensory Polyneuropathy**: Symptomatic pain management using **Pregabalin, Gabapentin, Duloxetine, Amitriptyline**, or topical **Capsaicin**.
    - **Autonomic Neuropathy**:
        - _Gastroparesis_: Small, frequent, low-fat/low-fiber meals; prokinetics such as **Metoclopramide** or **Erythromycin**.
        - _Postural Hypotension_: Fludrocortisone, Midodrine, fluid/salt optimization, and compression stockings.
        - _Erectile Dysfunction_: Phosphodiesterase-5 (PDE-5) inhibitors (Sildenafil, Tadalafil).
- **The Diabetic Foot**:
    - **Screening**: Annual risk assessment using 10 g monofilament testing and pedal pulse palpation.
    - **Management**: Patient education, callus debridement by podiatry, bespoke orthotic footwear, prompt empiric broad-spectrum antibiotics for infections, surgical debridement, and vascular revascularization for ischemic limbs.
## 7. Management in Special Situations
- **Pregnancy (Gestational & Pre-existing DM)**:
    - **Pre-conception**: Achieve HbA1c < 6.0%–6.5% and initiate high-dose folic acid (5 mg/day).
    - **Glycemic Targets**: Fasting < 5.1–5.3 mmol/L (92–95 mg/dL), 1-hr postprandial < 7.8 mmol/L (140 mg/dL), and 2-hr postprandial < 6.4–6.7 mmol/L (114–120 mg/dL).
    - **Management**: MNT is first-line; **Insulin** is the drug of choice. Metformin or Glibenclamide can be used in select gestational DM guidelines.
    - **Postpartum**: Perform a 75 g OGTT at 6–12 weeks postpartum.
- **Perioperative Management / Surgery**:
    - **Preoperative**: Target HbA1c ≤ 64–75 mmol/mol (8%–9%).
    - **Minor Surgery (Single Meal Missed)**: Omit oral antidiabetic agents and short-acting insulin on the morning of surgery; continue long-acting basal insulin; resume normal regimen with first meal.
    - **Major Surgery / Prolonged Fast**: Initiate an **Intravenous Variable Rate Insulin Infusion (VRII)** with IV dextrose-saline-potassium infusion on the morning of surgery, continuing until normal oral intake resumes. Hold Metformin if eGFR < 30 mL/min/1.73m² or if IV radiocontrast is administered.

---

# Glucagon and Management of Hypoglycemia

**Hypoglycemia** is a critical, life-threatening complication of anti-diabetic therapy, most commonly associated with insulin and sulfonylureas. 
*   Symptoms include sweating, palpitations, tremors, anxiety (sympathetic response), followed by confusion, ataxia, and coma (neuroglycopenic response).
*   *Note*: Beta blockers can mask the sympathetic warning signs of hypoglycemia (except sweating).

### Role of Glucagon
*   **Glucagon** is a counter-regulatory polypeptide hormone synthesized by the alpha cells of the pancreatic islets. 
*   **Mechanism of Action**: It raises blood glucose levels by binding to G-protein coupled receptors on hepatocytes, increasing intracellular cAMP, which stimulates hepatic [[glycogenolysis]] and gluconeogenesis. It also relaxes intestinal smooth muscle and exerts positive inotropic and chronotropic effects on the heart.
*   **Therapeutic Use**: Used as an emergency rescue injection (IM, SC, or IV) for severe hypoglycemia when the patient is unconscious or unable to safely ingest oral carbohydrates, and intravenous access for dextrose is unavailable.

---
### Pharmacological Mnemonics

*   **Suffix Recognition for OHA Classes**:
    *   **-ide** = Sulfonylureas (Glipizide, Glyburide)
    *   **-glinide** = Meglitinides (Repaglinide)
    *   **-glitazone** = Thiazolidinediones (Pioglitazone)
    *   **-gliptin** = DPP-4 inhibitors (Sitagliptin)
    *   **-gliflozin** = SGLT-2 inhibitors (Empagliflozin)
    *   **-tide** = GLP-1 receptor agonists (Liraglutide)

*   **Mnemonic for SGLT-2 Inhibitor Side Effects (PIE)**:
    *   **P**olyuria
    *   **I**nfections (genital mycotic and UTIs)
    *   **E**uglycemic Diabetic Ketoacidosis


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
