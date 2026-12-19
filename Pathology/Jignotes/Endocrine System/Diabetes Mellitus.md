---
status: pending
tags: []
subject: Pathology
topic: Endocrine System
up: 882
---
# Diabetes Mellitus

### Definition
Diabetes mellitus is a heterogeneous group of metabolic disorders characterized by persistent [[Diabetes Mellitus|hyperglycemia]] resulting from defects in insulin secretion, insulin action, or both. This leads to profound derangements in the metabolism of carbohydrates, proteins, and fats, and over time, results in long-term damage to various organs.

> [!warning] Diagram Alert
> Flowchart demonstrating normal insulin synthesis from preproinsulin to insulin and C-peptide in the pancreatic beta cells, and its subsequent actions on target tissues
```mermaid
graph TD
    subgraph Synthesis["1. Insulin Biosynthesis in Pancreatic β-Cell"]
        A["Insulin Gene Transcription & Translation (RER)"] --> B["Preproinsulin (110 AA)"]
        B -->|Signal Peptidase Cleavage| C["Proinsulin (86 AA)"]
        C -->|Disulfide Bond Formation & Folding in RER| D["Folded Proinsulin"]
        D -->|Transport to Golgi & Secretory Granules| E["Proteolytic Cleavage (PC1/PC3, PC2, CPE)"]
        E --> F["Equimolar Products: Mature Insulin (51 AA) + C-Peptide (31 AA)"]
        F --> G["Storage in Secretory Granules with Zinc"]
    end

    subgraph Secretion["2. Glucose-Stimulated Insulin Secretion"]
        H["Hyperglycemia / Meal Ingestion"] --> I["Glucose Entry via GLUT1/GLUT2"]
        I --> J["Phosphorylation by Glucokinase & Glycolysis"]
        J --> K["Mitochondrial ATP Production (↑ ATP/ADP Ratio)"]
        K --> L["Closure of ATP-Sensitive K+ Channels"]
        L --> M["Membrane Depolarization"]
        M --> N["Opening of Voltage-Gated Ca2+ Channels"]
        N --> O["Ca2+ Influx Triggers Exocytosis of Granules"]
        G -.-> O
    end

    subgraph Signaling["3. Receptor Binding & Signal Transduction"]
        O --> P["Release of Insulin & C-Peptide into Portal Circulation"]
        P --> Q["Insulin Binds Extracellular α-Subunits of Insulin Receptor"]
        Q --> R["Autophosphorylation of Intracellular β-Subunits (Tyrosine Kinase)"]
        R --> S["Phosphorylation of Insulin Receptor Substrates (IRS-1 to IRS-4)"]
        S --> T["PI3K / Akt Pathway Activation"]
        S --> U["MAPK / Ras Pathway Activation (Gene Expression & Cell Growth)"]
    end

    subgraph TargetActions["4. Actions on Target Tissues"]
        T --> V["Skeletal Muscle"]
        T --> W["Adipose Tissue"]
        T --> X["Liver"]

        %% Muscle Actions (Stacked Vertically)
        V --> V1["GLUT4 Translocation → ↑ Glucose Uptake"]
        V --> V2["Glycogen Synthase Activation → ↑ Glycogenesis"]
        V --> V3["↑ Amino Acid Uptake & Protein Synthesis"]
        V1 ~~~ V2
        V2 ~~~ V3

        %% Adipose Actions (Stacked Vertically)
        W --> W1["GLUT4 Translocation → ↑ Glucose Uptake"]
        W --> W2["Lipoprotein Lipase (LPL) Activation → ↑ FFA Entry"]
        W --> W3["Hormone-Sensitive Lipase (HSL) Inhibition → ↓ Lipolysis"]
        W --> W4["↑ Glycerol-3-Phosphate & Triglyceride Esterification"]
        W1 ~~~ W2
        W2 ~~~ W3
        W3 ~~~ W4

        %% Liver Actions (Stacked Vertically)
        X --> X1["Glucokinase Induction & ↑ Glycolysis"]
        X --> X2["Glycogen Synthase Activation → ↑ Glycogenesis"]
        X --> X3["Inhibition of Glycogen Phosphorylase → ↓ Glycogenolysis"]
        X --> X4["Suppression of PEPCK & G6Pase → ↓ Gluconeogenesis"]
        X --> X5["Acetyl-CoA Carboxylase Activation → ↑ Lipogenesis"]
        X1 ~~~ X2
        X2 ~~~ X3
        X3 ~~~ X4
        X4 ~~~ X5
    end
```
### Metabolic Actions of Insulin
[[Insulin]] is the major hormone regulating the [[Blood glucose homeostasis|blood glucose level]] and is synthesized by the [[beta cells]] of the [[pancreas]]. Its major actions include:
*   **Increases:** Uptake of glucose in skeletal muscle and adipose tissue, [[glycogenesis]] in the liver and muscle, fatty acid and triglyceride synthesis in the liver and adipose tissue, and protein synthesis.
*   **Opposing Hormones:** The action of insulin is actively opposed by stress hormones such as [[glucagon]], [[glucocorticoids]] (e.g., cortisol), [[growth hormone]], and adrenaline. 

### Classification
![[DM and its Management#Classification of Diabetes Mellitus]]

### Pathogenesis
- **Type 1 Diabetes Mellitus (T1DM)**
	Type 1 diabetes is primarily a T-cell-mediated autoimmune disease resulting in the progressive, targeted destruction of insulin-producing pancreatic $\beta$-cells in the islets of Langerhans.
	- **Immune-Mediated $\beta$-Cell Destruction:** The hallmark lesion is **insulitis**, an inflammatory infiltration of pancreatic islets by mononuclear cells including CD8+ cytotoxic T lymphocytes, CD4+ helper T cells, macrophages, natural killer (NK) cells, and B lymphocytes. $\beta$-cell death is mediated directly by CD8+ T-cell cytotoxicity and local exposure to proinflammatory cytokines (such as interleukin-1, tumor necrosis factor-$\alpha$, and interferon-$\gamma$) and reactive oxygen species. Surrounding $\alpha$-cells (producing glucagon) and $\delta$-cells (producing somatostatin) remain intact.
	- **Stages of T1DM Development:**
	    - **Stage 1 (Presymptomatic Autoimmunity):** Development of two or more islet autoantibodies with normal glucose tolerance.
	    - **Stage 2 (Presymptomatic Dysglycemia):** Persistent autoimmunity with emerging dysglycemia due to declining $\beta$-cell mass.
	    - **Stage 3 (Overt Clinical Diabetes):** Classical hyperglycemic symptoms appear only after 80–90% of functional $\beta$-cell capacity is destroyed.
	- **Islet Autoantibodies (Biomarkers):** Humoral markers of autoimmune destruction include autoantibodies against ==glutamic acid decarboxylase (**anti-GAD65**), protein tyrosine phosphatase-like protein (**IA-2 / ICA-512**), zinc transporter 8 (**ZnT8**), insulin (**IAA**), and islet cell cytoplasm (**ICA**)==. These autoantibodies reflect ongoing immune activity but are not directly cytotoxic.
	- **Genetic Predisposition:** Genetic factors account for roughly one-third of disease susceptibility, showing a 30–50% concordance rate in monozygotic twins. The major genetic locus resides in the **Human Leukocyte Antigen (HLA) class II region** on chromosome 6p21, particularly the haplotypes **HLA-DR3** and **HLA-DR4** (DQA1*0301, DQB1*0302, and DQB1*0201). Non-HLA risk loci include polymorphisms in the insulin gene (_INS_ promoter), _CTLA4_, _PTPN22_, _IL2RA_ (CD25), and _IL10_. Protective haplotypes (such as HLA-DQB1*0602) also exist.
	- **Environmental Triggers:** Potential environmental precipitants in susceptible individuals include:
	    - **Viruses:** Enteroviruses (e.g., Coxsackievirus B4), mumps, congenital rubella, cytomegalovirus (CMV), and Epstein–Barr virus (EBV).
	    - **Dietary Toxins & Antigens:** Early exposure to bovine serum albumin (BSA) in cow’s milk, dietary nitrosamines (found in cured meats), and coffee.
	    - **Hygiene Hypothesis & Vitamin D:** Reduced early childhood exposure to microbes ("hygiene hypothesis") and low vitamin D levels.
	- **Idiopathic Type 1 DM:** A minority of patients exhibit absolute insulin deficiency and a propensity for ketoacidosis without detectable autoimmune markers or HLA associations.
- **Type 2 Diabetes Mellitus (T2DM)**
	Type 2 diabetes is a heterogeneous polygenic disorder characterized by a dual pathophysiological defect: peripheral **insulin resistance** coupled with progressive **pancreatic $\beta$-cell dysfunction/failure**.
	- A. Insulin Resistance
		Insulin resistance refers to the impaired ability of insulin to act effectively on its primary target tissues (skeletal muscle, liver, and adipose tissue).
		- **Adipose Tissue & Free Fatty Acids (FFAs):** Central (visceral/abdominal) adiposity plays a primary role. Visceral adipocytes undergo accelerated lipolysis, releasing abundant FFAs directly into the portal circulation. FFAs compete with glucose for cellular oxidation (Randle cycle) and accumulate as toxic lipid intermediates (diacylglycerol, ceramides) in skeletal muscle and hepatocytes, directly impairing post-receptor insulin signaling (IRS-1 / PI3-kinase pathway).
		- **Adipokines & Inflammation:** Obese adipose tissue demonstrates infiltration by proinflammatory M1 macrophages, resulting in altered adipokine secretion:
		    - Decreased levels of **adiponectin** (an anti-inflammatory, insulin-sensitizing peptide).
		    - Increased secretion of proinflammatory cytokines (**TNF-$\alpha$**, **IL-6**, **resistin**, **RBP4**) that worsen systemic insulin resistance.
		- **Hepatic Insulin Resistance:** Failure of insulin to suppress hepatic gluconeogenesis and glycogenolysis leads directly to excessive hepatic glucose production, the main driver of elevated fasting blood glucose.
		- **Skeletal Muscle Insulin Resistance:** Impaired GLUT4 glucose transporter translocation to the plasma membrane reduces postprandial glucose uptake and glycogen synthesis.
		- **Physical Inactivity:** Sedentary behavior downregulates insulin-sensitive intracellular kinases and suppresses non-insulin-dependent glucose uptake.
	- B. Pancreatic $\beta$-Cell Dysfunction and Failure
		Insulin resistance initially leads to compensatory hyperinsulinemia to maintain normal glucose tolerance. T2DM develops only when $\beta$-cells fail to sustain this high secretion rate:
		- **Loss of First-Phase Secretion:** Early $\beta$-cell dysfunction involves a selective loss of the rapid first-phase glucose-stimulated insulin release.
		- **Islet Amyloid Deposition:** Cytotoxic accumulation of **islet amyloid polypeptide (IAPP / amylin)** forms fibrillar deposits within islets, causing progressive loss of $\beta$-cell mass.
		- **Glucolipotoxicity:** Chronic exposure to high glucose and FFA levels exerts direct toxic effects on $\beta$-cells, suppressing insulin gene expression and accelerating apoptosis.
		- **$\alpha$-Cell Hypersecretion:** Paradoxical hyperglucagonemia persists despite elevated blood glucose, driven by impaired intra-islet insulin paracrine suppression, further promoting hepatic glucose output.
	- C. Genetics & Environment
		T2DM has a strong polygenic basis (concordance in monozygotic twins approaches 100%). Genome-wide association studies have identified over 70–100 susceptibility loci (e.g., _**TCF7L2**_, _PPARG_, _KCNJ11_, _KCNQ1_), most of which influence $\beta$-cell development, mass, and insulin secretion. These genetic traits interact strongly with environmental risk factors including overeating, high-carbohydrate/high-fat diets, aging, and central obesity.
- **Hybrid and Atypical Variants of Diabetes**
	- **Latent Autoimmune Diabetes in Adults (LADA):** A slow-onset variant of autoimmune T1DM occurring in adults. Patients are often initially misdiagnosed as having T2DM because they do not present with acute ketoacidosis and may respond briefly to oral agents; however, they possess circulating autoantibodies (predominantly **anti-GAD**) and undergo progressive $\beta$-cell failure requiring insulin.
	- **Ketosis-Prone Diabetes (Flatbush Syndrome):** An atypical form seen frequently in African-American and Hispanic populations. Patients present acutely with severe hyperglycemia and diabetic ketoacidosis (DKA), but lack autoimmune markers. Following resolution of the acute glucolipotoxicity, $\beta$-cell function recovers substantially, allowing patients to discontinue insulin and maintain control on oral agents or diet alone.
- **Monogenic Diabetes (Single-Gene Defects)**
	Monogenic forms of diabetes represent ~1–4% of cases and result from single-gene mutations affecting $\beta$-cell function, development, or insulin action.
	- A. Maturity-Onset Diabetes of the Young (MODY)
		MODY is characterized by autosomal dominant inheritance (spanning $\ge 3$ consecutive generations), non-insulin dependency at onset, and presentation typically before 25 years of age:
	- **MODY 2 (_GCK_ mutation):** Loss-of-function mutation in **glucokinase**, the pancreatic $\beta$-cell "glucose sensor". This elevates the glycemic threshold required to trigger insulin release, causing lifelong, stable, mild fasting hyperglycemia that rarely requires treatment or causes microvascular complications.
	- **MODY 3 (_HNF1A_ mutation) & MODY 1 (_HNF4A_ mutation):** Mutations in hepatocyte nuclear transcription factors required for $\beta$-cell development and function. These cause progressive $\beta$-cell failure with onset during adolescence or early adulthood; patients are characteristically hypersensitive to low doses of **sulfonylurea** drugs.
	- **MODY 5 (_HNF1B_ mutation):** Associated with progressive diabetes, **renal cystic disease**, congenital genital tract malformations (e.g., uterine anomalies), pancreatic atrophy, and hypomagnesemia.
	- **Other Subtypes:** MODY 4 (_IPF1/PDX1_), MODY 6 (_NEUROD1_), MODY 8 (_CEL_), MODY 9 (_PAX4_), and MODY 10 (_INS_).
- **Neonatal Diabetes Mellitus**
	Defined as diabetes presenting in the first 6 months of life:
	- **$K_{ATP}$ Channel Mutations:** Activating mutations in _KCNJ11_ (encoding Kir6.2) or _ABCC8_ (encoding SUR1) prevent the ATP-sensitive potassium channel from closing in response to glucose metabolism. The $\beta$-cell remains hyperpolarized, preventing voltage-gated calcium influx and insulin secretion. Most patients can be successfully transitioned from insulin to high-dose oral **sulfonylureas**, which close the mutant channels directly.
	- **Other Causes:** Mutations in the insulin gene (_INS_, causing proinsulin misfolding / MIDY) or _GATA6_ (causing pancreatic agenesis).
- **Genetic Defects in Insulin Action & Lipodystrophies**
	- **Insulin Receptor Mutations:** Inactivating mutations in the insulin receptor gene result in extreme insulin resistance syndromes, including **Type A insulin resistance**, **Donohue syndrome (leprechaunism)**, and **Rabson–Mendenhall syndrome**. Features include severe hyperinsulinemia, acanthosis nigricans, hirsutism, and dental/nail dysplasia.
	- **Lipodystrophic Diabetes:** Congenital or acquired, partial or generalized lipodystrophies (e.g., _LMNA_, _PPARG_, or _BSCL2_ mutations). Inability to safely store lipids in subcutaneous adipose tissue leads to massive ectopic lipid deposition in liver and skeletal muscle, severe insulin resistance, hepatic steatosis, and extreme hypertriglyceridemia.
- **Exocrine Pancreatic Diabetes (Pancreatogenic / Type 3c DM)**
	Pancreatogenic diabetes arises from global inflammation, structural destruction, or surgical removal of exocrine and endocrine pancreatic tissue:
	- **Etiologies:** Chronic pancreatitis (alcoholic), **Fibrocalculous Pancreatic Diabetes (FCPD)** (a severe chronic calcific pancreatitis seen in tropical regions), **Cystic Fibrosis–Related Diabetes (CFRD)** (viscous secretions obstruct ducts, inducing progressive tissue fibrosis and islet loss), **Hemochromatosis** ("bronze diabetes" from toxic parenchymal iron accumulation), pancreatic adenocarcinoma, total/partial pancreatectomy, and IgG4-related autoimmune pancreatitis.
	- **Pathophysiological Distinction:** Unlike T1DM or T2DM, there is simultaneous destruction of **$\beta$-cells (insulin)** and **$\alpha$-cells (glucagon)**, alongside exocrine enzyme deficiency. The loss of counter-regulatory glucagon creates a state of "brittle" diabetes characterized by enhanced insulin sensitivity, rapid fluctuations in blood glucose, and a marked vulnerability to severe hypoglycemia, combined with fat and protein malabsorption.
- **Gestational Diabetes Mellitus (GDM)**
	Gestational diabetes is defined as glucose intolerance with first onset or recognition during pregnancy.
	- **Pathogenesis:** In the second half of pregnancy, maternal counter-regulatory placental hormones—including **human placental lactogen (hPL)**, progesterone, estrogen, prolactin, and cortisol—induce pronounced systemic insulin resistance.
	- **Mechanism:** In healthy pregnancy, maternal pancreatic $\beta$-cells undergo hyperplasia and increase insulin secretion to compensate. GDM develops when a woman's underlying pre-existing insulin resistance or latent $\beta$-cell dysfunction prevents the necessary compensatory increase in insulin production.
- **Drug- and Chemical-Induced Diabetes**
	Multiple pharmacological agents impair glucose homeostasis via distinct mechanisms:
	- **Glucocorticoids:** Increase hepatic gluconeogenesis, inhibit peripheral glucose uptake in skeletal muscle and adipose tissue, exacerbate lipolysis, and antagonize insulin signaling.
	- **Calcineurin Inhibitors (Tacrolimus, Ciclosporin):** Directly toxic to pancreatic $\beta$-cells, suppressing insulin transcription and secretion.
	- **Immune Checkpoint Inhibitors (ICIs):** Anti-PD-1, anti-PD-L1, or anti-CTLA-4 monoclonal antibodies used in cancer immunotherapy can trigger sudden, fulminant T-cell-mediated destruction of pancreatic $\beta$-cells, causing rapid-onset T1DM and severe DKA.
	- **Atypical Antipsychotics (e.g., Olanzapine, Clozapine):** Induce rapid weight gain, severe insulin resistance, and direct inhibition of $\beta$-cell function.
	- **Thiazide Diuretics & $\beta$-Blockers:** Thiazides induce hypokalemia (which impairs ATP-sensitive potassium channel closure and insulin release); $\beta$-blockers impair insulin secretion and blunt peripheral glucose disposal.
- Endocrinopathy-Induced Diabetes
	Endogenous excess of hormones that act as functional antagonists to insulin can induce secondary diabetes by overriding normal insulin action:
	- **Acromegaly (Growth Hormone Excess):** GH antagonizes peripheral insulin action, stimulates lipolysis, and markedly increases hepatic gluconeogenesis.
	- **Cushing’s Syndrome (Cortisol Excess):** Cortisol promotes proteolysis, gluconeogenesis, and visceral adiposity while impairing peripheral glucose uptake.
	- **Pheochromocytoma (Catecholamine Excess):** Epinephrine and norepinephrine inhibit insulin secretion via $\alpha_2$-adrenergic receptors on $\beta$-cells and stimulate hepatic glycogenolysis and gluconeogenesis via $\beta$-receptors.
	- **Glucagonoma:** An $\alpha$-cell tumor producing massive amounts of glucagon, driving relentless hepatic glycogenolysis and gluconeogenesis.
	- **Somatostatinoma:** A $\delta$-cell tumor secreting somatostatin, which directly inhibits insulin and glucagon secretion from adjacent islet cells.
	- **Thyrotoxicosis:** Excess thyroid hormones accelerate gut glucose absorption and enhance hepatic glucose output.
- **Diabetes Associated with Genetic Syndromes & Autoimmune Conditions**
	- **Genetic Syndromes:** Diabetes occurs at increased frequency in **Down syndrome**, **Klinefelter syndrome**, **Turner syndrome**, **Friedreich ataxia**, **Myotonic dystrophy**, and **Prader-Willi syndrome** (where central hyperphagia leads to extreme obesity and severe insulin resistance).
	- **Wolfram Syndrome (DIDMOAD):** Rare autosomal recessive neurodegenerative disorder caused by _WFS1_ gene mutations (encoding wolframin in the endoplasmic reticulum) causing non-autoimmune selective $\beta$-cell apoptosis, **Diabetes Insipidus**, **Diabetes Mellitus**, **Optic Atrophy**, and **Deafness**.
	- **Autoimmune Polyendocrine Syndromes (APS):**
	    - **APS Type 1 (APECED):** Autosomal recessive mutation in the _AIRE_ gene; causes autoimmune hypoparathyroidism, Addison’s disease, chronic mucocutaneous candidiasis, and T1DM.
	    - **APS Type 2 (Schmidt Syndrome):** Polygenic/HLA-DR3/DR4 associated; defined by Addison’s disease combined with autoimmune thyroid disease and/or T1DM.
	- **Type B Insulin Resistance:** Caused by circulating autoantibodies directed against the **insulin receptor**, blocking insulin binding or causing severe fluctuating glucose levels (alternating between refractory insulin resistance and severe hypoglycemia).
	- **IPEX Syndrome:** X-linked loss-of-function mutation in _FOXP3_, causing an absence of regulatory T cells (Tregs) leading to severe, neonatal-onset autoimmune T1DM, enteropathy, and dermatitis.

| Diabetes Type                | Primary Site of Defect                           | Key Pathophysiologic Mechanism                                                                              | Autoimmunity       | Typical Inheritance    |
| :--------------------------- | :----------------------------------------------- | :---------------------------------------------------------------------------------------------------------- | :----------------- | :--------------------- |
| **Type 1 DM**                | Pancreatic $\beta$-cell                          | T-cell-mediated autoimmune destruction of $\beta$-cells $\rightarrow$ absolute insulin deficiency           | Present            | Polygenic (HLA-linked) |
| **Type 2 DM**                | Skeletal muscle, Liver, Adipocytes, $\beta$-cell | Peripheral insulin resistance (ectopic lipid, adipokines) + progressive $\beta$-cell failure                | Absent             | Polygenic              |
| **LADA**                     | Pancreatic $\beta$-cell                          | Slow-onset autoimmune destruction of $\beta$-cells in adults                                                | Present (anti-GAD) | Polygenic              |
| **MODY**                     | Pancreatic $\beta$-cell                          | Single-gene mutations impairing $\beta$-cell development, sensing (_GCK_), or function (_HNF1A_)            | Absent             | Autosomal Dominant     |
| **Neonatal DM**              | Pancreatic $\beta$-cell                          | Activating $K_{ATP}$ channel mutations (_Kir6.2_, _SUR1_) preventing insulin release                        | Absent             | Monogenic              |
| **Type 3c (Pancreatogenic)** | Exocrine & Endocrine Pancreas                    | Structural destruction of islets $\rightarrow$ loss of both insulin ($\beta$) and glucagon ($\alpha$) cells | Variable           | Acquired / Secondary   |
| **Gestational DM**           | Systemic / $\beta$-cell                          | Placental hormone-induced insulin resistance outpacing $\beta$-cell compensation                            | Absent             | Complex / Polygenic    |
| **Endocrinopathy / Drug**    | Systemic / Liver / $\beta$-cell                  | Excess insulin antagonists (GH, Cortisol) or direct drug toxicity to $\beta$-cells                          | Absent             | Acquired               |

### Clinical Features
Patients generally present with classic symptoms due to the osmotic diuresis and catabolic state caused by hyperglycemia. 

**Mnemonic to remember the classic triad of Diabetes:** **The 3 Ps**
*   **P**olyuria (excessive urination)
*   **P**olydipsia (excessive thirst)
*   **P**olyphagia (excessive hunger)

Other common features include unexplained weight loss (especially in Type 1), fatigue, and increased susceptibility to infections (e.g., skin, respiratory tract, and urinary tract).

### Complications of Diabetes Mellitus
#### Acute Metabolic Complications
1.  **Diabetic Ketoacidosis (DKA):** 
    *   Primarily seen in Type 1 DM.
    *   Triggered by severe insulin deficiency leading to uncontrolled [[lipolysis]] and generation of [[free fatty acids]]. These are converted by the liver into [[ketone bodies]] (acetoacetic acid, beta-hydroxybutyrate, acetone), causing severe [[metabolic acidosis]].
    *   Presents with Kussmaul's respiration, abdominal pain, fruity breath odor, and drowsiness.
2.  **Hyperosmolar Hyperglycemic State (HHS):** 
    *   Primarily seen in older patients with Type 2 DM.
    *   Characterized by extreme hyperglycemia (>600 mg/dL), leading to severe osmotic diuresis, profound dehydration, and altered mental status (stupor/coma).
    *   Ketosis is absent or mild because the small amount of circulating insulin is sufficient to prevent lipolysis.

#### Comparison between DKA and HHS

| Parameter | Diabetic Ketoacidosis (DKA) | Hyperosmolar Hyperglycemic State (HHS) |
| :--- | :--- | :--- |
| **Common Patient** | Type 1 DM, younger age | Type 2 DM, older age |
| **Plasma Glucose** | 250–600 mg/dL | > 600 mg/dL |
| **Blood pH** | < 7.30 (Acidosis) | > 7.30 (Normal/mild) |
| **Serum Bicarbonate** | < 15 mEq/L | > 15 mEq/L |
| **Blood/Urine Ketones** | Markedly increased (++++) | Absent or mild trace (+/-) |
| **Serum Osmolarity** | < 320 mOsm/L | > 330 mOsm/L |

#### Chronic Complications
*   **Microvascular Complications:**
    *   **[[Diabetic Nephropathy]]:** Evolves from [[Proteinuria|microalbuminuria]] to overt proteinuria and eventually end-stage renal disease. A hallmark histologic feature is the presence of Kimmelstiel-Wilson lesions (nodular glomerulosclerosis).
    *   **[[Diabetic Retinopathy]]:** Damage to retinal blood vessels leading to vision loss.
    *   **Diabetic Neuropathy:** Demyelinating peripheral neuropathy causing numbness, paresthesia, and increasing the risk of foot injuries.
*   **Macrovascular Complications:** Accelerated [[atherosclerosis]] leading to increased risk of [[Myocardial Infarction)|myocardial infarction]], cerebrovascular accidents, and peripheral vascular disease causing wet gangrene (diabetic foot).

### Laboratory Diagnosis and Monitoring
> [!warning] Diagram Alert
> Flowchart illustrating the diagnostic algorithm for Diabetes Mellitus including fasting, post-prandial, and HbA1c testing pathways

#### 1. Blood Glucose Estimation
Diagnostic criteria (WHO/ADA guidelines):
*   **Fasting Plasma Glucose (FPG):** $\ge$ 126 mg/dL (fasting defined as no caloric intake for at least 8 hours).
*   **Random Plasma Glucose:** $\ge$ 200 mg/dL in a patient with classic symptoms of hyperglycemia.
*   **2-Hour Post-Prandial Glucose (Oral GTT):** $\ge$ 200 mg/dL during an oral glucose tolerance test (using 75g anhydrous glucose).

#### 2. [[Glycated Hemoglobin]] (HbA1c)
*   Measures the non-enzymatic glycosylation of hemoglobin over the 120-day lifespan of a red blood cell.
*   Reflects the average blood glucose level over the preceding 2-3 months.
*   **Diagnostic Criterion:** $\ge$ 6.5%.
*   Target for monitoring control in diagnosed patients is usually < 7.0% to minimize microvascular complications.

#### 3. Urine Examination
*   **[[Glycosuria]]:** Tested using Benedict's test (copper reduction) or reagent dipsticks (glucose oxidase method).
*   **Ketonuria:** Tested using Rothera's test (detects acetoacetate and acetone) or reagent strips. Present in DKA.
*   **Microalbuminuria:** Crucial early marker for diabetic nephropathy. Defined as urinary albumin excretion between 30-300 mg/day.

#### 4. Autoantibodies and Peptides
*   **[[C-peptide]]:** Cleaved from [[proinsulin]] in equimolar amounts to insulin. Helpful to differentiate endogenous insulin production (high/normal C-peptide in Type 2 DM) from exogenous administration or absolute deficiency (low C-peptide in Type 1 DM).
*   **Islet Autoantibodies:** Useful as a marker for confirming Type 1 DM.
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
