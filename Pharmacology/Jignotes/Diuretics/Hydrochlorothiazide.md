---
status: pending
tags: []
subject: Pharmacology
topic: Diuretics
up: 642
---

# Hydrochlorothiazide

### **Hydrochlorothiazide (HCTZ)**

**Hydrochlorothiazide** is a widely prescribed thiazide diuretic primarily used in the management of [[Systemic hypertension|hypertension]] and various forms of [[edema]]. It belongs to the class of sulfonamide derivatives and acts selectively on the kidneys to alter electrolyte excretion and fluid balance.

---

### **Mechanism of Action**
*   **Primary Target:** Inhibits the **Na+-Cl- symporter** (cotransporter) located at the luminal membrane of the **early distal convoluted tubule** (DCT).
*   **Ion Excretion:** 
    *   Increases the urinary excretion of **[[sodium]]** ($Na^+$), **chloride** ($Cl^-$), and **water** ($H_2O$).
    *   Increases the excretion of **[[potassium]]** ($K^+$) and **[[Chemical acid-base buffer systems|hydrogen ions]]** ($H^+$) downstream in the [[collecting duct]] due to increased sodium load, leading to [[hypokalemia]] and [[metabolic alkalosis]].
    *   Decreases **calcium excretion** by promoting calcium reabsorption in the DCT, which can lead to [[hypercalcemia]].

> [!warning] Diagram Alert
> illustration of a nephron highlighting the early distal convoluted tubule with a zoomed-in cellular view of the na-cl symporter blocked by hydrochlorothiazide

---

### **Pharmacokinetics**
*   **Absorption:** Well absorbed orally with a bioavailability of approximately 71% (Â± 15%).
*   **Distribution:** High plasma protein binding (around 58%).
*   **Metabolism & Excretion:** Cleared primarily by the kidneys. It undergoes **proximal tubular secretion** via the organic anion transporter (OAT). It is excreted largely unchanged in the urine. 
*   **Half-life:** Around 2.5 hours, though terminal half-life can stretch longer depending on chronicity and patient parameters.
*   **Efficacy Limit:** Becomes largely ineffective if the **glomerular filtration rate (GFR)** or **creatinine clearance** falls below 30 mL/min/mÂ² (in such cases, [[loop diuretics]] are preferred).

---

### **Clinical Indications**
| Indication | Clinical Rationale / Notes |
| :--- | :--- |
| **Essential Hypertension** | First-line therapy for mild to moderate hypertension. Reduces [[Blood Volume Measurement\|blood volume]] initially, then decreases peripheral vascular resistance. |
| **Edema** | Used for mild-to-moderate fluid retention associated with [[Heart failure\|congestive heart failure]] (CHF), [[Primary Biliary Cirrhosis\|liver cirrhosis]], or [[General Medicine/Jignotes/Renal/Nephrotic Syndrome]]. |
| **Calcium Nephrolithiasis** | Prevents recurrent calcium kidney stones by decreasing urinary calcium excretion (hypocalciuria). |
| **[[Nephrogenic Diabetes Insipidus]]** | Paradoxically reduces urine output in these patients by inducing mild volume depletion, which triggers compensatory proximal reabsorption of sodium and water. |
| **[[Osteoporosis]]** | Off-label benefit; calcium retention may help preserve bone mineral density in elderly patients. |

---

### **Adverse Effects**
The adverse effect profile of Hydrochlorothiazide is largely driven by fluid and electrolyte imbalances.

#### **Electrolyte and Metabolic Disturbances**
*   **Hypokalemia & [[Hypomagnesemia]]:** Can precipitate [[cardiac arrhythmias]] and muscle cramps.
*   **[[Hyponatremia]]:** Due to continued water retention relative to sodium loss.
*   **Hypercalcemia:** Due to enhanced calcium reabsorption.
*   **[[Gout and Hyperuricemia|Hyperuricemia]]:** HCTZ competes with [[Uric Acid Synthesis Inhibitors\|uric acid]] for the organic anion transporter in the proximal tubule, decreasing uric acid secretion. Can precipitate gout attacks.
*   **[[Diabetes Mellitus|Hyperglycemia]]:** May cause glucose intolerance and unmask diabetes mellitus. The exact mechanism involves impaired insulin release (partly due to hypokalemia).
*   **[[Hyperlipidemia]]:** Mild elevations in [[Lipid Metabolism And Transport/Cholesterol\|LDL cholesterol]] and [[triglycerides]].

#### **Other Notable Effects**
*   **Sulfonamide Hypersensitivity:** Allergic reactions ranging from skin rashes to rare [[Stevens-Johnson syndrome]].
*   **Skin Cancer Risk:** Recent data associates prolonged HCTZ use with a slightly increased risk of **nonmelanoma skin cancers** (like [[squamous cell carcinoma]] and [[basal cell carcinoma]]) due to its photosensitizing effect. 
*   **Metabolic Alkalosis:** Contraction alkalosis driven by volume depletion and H+ loss.

---

### **Contraindications & Cautions**
*   **Severe Renal Failure:** (GFR < 30 mL/min). 
*   **Gout:** Use with extreme caution due to risk of hyperuricemic flares.
*   **Diabetes Mellitus:** Requires close monitoring of blood glucose levels.
*   **Severe Hepatic Impairment:** Electrolyte imbalances can precipitate hepatic encephalopathy.

---

### **Important Drug Interactions**
| Co-administered Drug | Interaction / Clinical Consequence |
| :--- | :--- |
| **[[Lithium]]** | HCTZ induces sodium depletion, causing the kidneys to reabsorb more lithium proximally, leading to dangerous **lithium toxicity**. |
| **NSAIDs** | NSAIDs inhibit prostaglandin synthesis, promoting salt and water retention, which blunts the antihypertensive efficacy of thiazides. |
| **[[Digoxin]]** | HCTZ-induced hypokalemia increases the binding of digoxin to the Na+/K+ ATPase pump, heavily increasing the risk of **digoxin toxicity** (arrhythmias). |
| **ACE Inhibitors / [[Angiotensin Receptor Blockers\|ARBs]]** | Synergistic BP lowering, but minimizes HCTZ-induced hypokalemia (beneficial interaction). |

---

### **Mnemonic for Thiazide Adverse Effects**

**"Hyper GLUC"** and **"Hypo NK"** 
*(Think: Thiazides make your GLUCose high and your N/K low!)*

**Hyper** (Increased in blood):
*   **G** = [[Glucose]] (Hyperglycemia)
*   **L** = [[Lipids]] (Hyperlipidemia)
*   **U** = [[Uric Acid Synthesis Inhibitors|Uric Acid]] (Hyperuricemia)
*   **C** = [[Calcium]] (Hypercalcemia)

**Hypo** (Decreased in blood):
*   **N** = Natrium / Sodium (Hyponatremia)
*   **K** = Kalium / Potassium (Hypokalemia)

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
