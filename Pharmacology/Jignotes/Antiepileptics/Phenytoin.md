---
status: pending
tags: []
subject: Pharmacology
topic: Antiepileptics
up: 414
---

# Phenytoin

### Mechanism of Action
Phenytoin is a major antiepileptic drug belonging to the hydantoin class. It suppresses abnormal brain electrical activity without causing general depression of the [[central nervous system]].
* **Primary Mechanism:** It acts by blocking voltage-gated sodium channels. 
* **State-Dependent Binding:** Phenytoin selectively binds to the sodium channel in its **inactivated state**, significantly slowing and delaying its rate of recovery.
* **Functional Consequence:** This membrane-stabilizing effect prevents the generation of repetitive action potentials, reduces neuronal excitability, and inhibits the high-frequency firing characteristic of seizures while leaving normal low-frequency neuronal activity largely unaffected.

> [!warning] Diagram Alert
> Flowchart demonstrating the state-dependent blockade of voltage-gated sodium channels by Phenytoin, highlighting the transition from resting to activated to inactivated states

### Pharmacokinetics
The pharmacokinetic profile of phenytoin is highly unique and clinically critical due to its non-linear metabolism and narrow safety margin. 
* **Absorption:** Oral absorption is slow and variable due to its poor water solubility. Intramuscular (IM) administration of phenytoin is contraindicated because absorption is highly unpredictable, and the drug precipitates in the muscle, causing local tissue damage. 
* **Protein Binding:** It is highly bound to plasma proteins (approximately 90%), primarily to [[albumin]]. Drugs like valproic acid can compete for these binding sites, displacing phenytoin and increasing the risk of toxicity.
* **Metabolism:** Metabolized primarily in the liver by cytochrome P450 enzymes (CYP2C9 and CYP2C19).
* **Saturation Kinetics:** Phenytoin is one of the few drugs that switches from **first-order kinetics** to **zero-order kinetics** (saturation kinetics) within the therapeutic dosage range. 
* **Clinical Implication:** Because the hepatic hydroxylation system becomes saturated, even small increments in the daily dose can produce unexpectedly large, disproportionate increases in plasma concentration, leading to severe neurotoxicity. 
* **Enzyme Induction:** Phenytoin is a potent inducer of CYP2C, CYP3A, and UDP glucuronosyltransferase (UGT) enzyme systems, which accelerates the clearance of other lipid-soluble drugs (e.g., [[oral contraceptives]], [[Warfarin Sodium\|warfarin]], [[Topical and Systemic Corticosteroids|corticosteroids]]).
* **Half-Life:** Variable, ranging from 12 to 36 hours, and becomes progressively longer at higher plasma concentrations.

> [!warning] Diagram Alert
> Graph illustrating the non-linear dose-plasma concentration curve of Phenytoin, showing the steep exponential rise in plasma concentration once hepatic enzymes are saturated

### Therapeutic Indications
Phenytoin is considered a narrow-spectrum, first-line antiepileptic agent for specific seizure disorders. 
* **Focal seizures (Partial seizures):** Highly effective in focal aware and focal with impaired awareness seizures.
* **Generalized tonic-clonic seizures (GTCS):** Highly effective.
* **[[Treatment of Epilepsies#Status Epilepticus|Status epilepticus]]:** Given intravenously (or as fosphenytoin) for acute control.
* **[[Trigeminal neuralgia]]:** Used as a second-line alternative to [[carbamazepine]].
* **[[Cardiac arrhythmias]]:** Occasionally used, particularly for digoxin-induced ventricular tachycardia.

**Contraindications:** Phenytoin is contraindicated and should not be prescribed for **[[absence seizures]]**, as it may exacerbate them. It can also worsen [[myoclonic seizures]] and [[atonic seizures]].

### Adverse Effects and Toxicity
Phenytoin possesses a narrow therapeutic index (target therapeutic range: 10-20 mg/L). Symptoms of toxicity correlate directly with plasma concentrations. 

#### Mnemonic: **HYDANTOIN** 
This is a high-yield memory aid for the adverse effects associated with long-term phenytoin use:
* **H** – **[[Hirsutism]]** / **Hyperplasia of gums** (due to over-expression of PDGF and defective collagen catabolism) / **Hyperglycemia** (due to inhibition of insulin release).
* **Y** – **Yields Lymphadenopathy** (can mimic Hodgkin's lymphoma / pseudolymphoma).
* **D** – **[[Diplopia]]** (double vision).
* **A** – **Ataxia**.
* **N** – **[[Nystagmus]]** (often the earliest sign of neurotoxicity).
* **T** – **Teratogenicity** (Causes fetal hydantoin syndrome: hypoplastic phalanges, cleft lip, cleft palate, and microcephaly).
* **O** – **[[Osteomalacia]]** (due to altered vitamin D metabolism and decreased intestinal calcium absorption).
* **I** – **Increased bleeding in newborns** (due to [[Vitamin K#Vitamin K Deficiency|vitamin K deficiency]]; treated by giving pregnant mothers Vitamin K1 during the last month of gestation).
* **N** – **[[Neutropenia]]** / **[[Megaloblastic anemia]]** (due to altered folate metabolism; treated with [[Folic Acid|folic acid]]).

#### Intravenous Administration Toxicities
Rapid IV administration of phenytoin can provoke severe cardiovascular events:
* **Cardiac arrhythmias** and **Cardiovascular collapse / Hypotension** (must be infused slowly, max rate 50 mg/min).
* **Purple glove syndrome**: A rare but severe complication involving distal limb edema, discoloration, and pain following peripheral IV injection.

### Fosphenytoin: The Safer Parenteral Alternative
Fosphenytoin is a water-soluble prodrug of phenytoin developed specifically to overcome the parenteral administration difficulties associated with phenytoin.

| Feature | Phenytoin | Fosphenytoin |
| :--- | :--- | :--- |
| **Water Solubility** | Poor (precipitates easily) | High (water-soluble) |
| **Routes of Administration** | Oral, slow IV | IV, IM |
| **Compatible IV Fluids** | Normal saline only (precipitates in glucose) | Normal saline or glucose |
| **Local Tissue Irritation** | High (Risk of phlebitis / Purple glove syndrome) | Significantly lower |
| **Maximal IV Infusion Rate** | 50 mg/minute | 150 mg PE (phenytoin equivalents)/minute |

*Note: Even with fosphenytoin, rapid infusion above 150 mg PE/min carries a risk of hypotension and cardiac arrhythmias.*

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
