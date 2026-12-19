---
status: pending
tags: []
subject: Pharmacology
topic: Pharmacokinetics
up: 21
---

# Microsomal Enzyme Induction

### Definition and Mechanism

Microsomal Enzyme Induction is a pharmacokinetic process where the administration of certain drugs or chemicals stimulates the synthesis of more microsomal enzyme proteins (primarily the [[cytochrome P450]] family) in the liver. 

*   **Enzyme Kinetics:** Because there is an absolute increase in the amount of enzyme protein synthesized, the maximum reaction velocity (**Vmax**) increases, while the substrate affinity (**Km**) remains unchanged. 
*   **Result:** This leads to a faster rate of drug metabolism, increased clearance of the object drug, and typically a decrease in its plasma concentration and biological half-life.

> [!warning] Diagram Alert
> Flowchart illustrating a drug binding to a nuclear receptor, upregulating mRNA transcription, synthesizing more CYP450 enzymes, and subsequently accelerating the metabolism and excretion of a target drug

---

### Major Enzyme Inducers

To remember the most clinically significant microsomal enzyme inducers, use this funny and easy-to-remember mnemonic:

**"Barb's Car Revs Fast, Producing Great Smoke & Chronic Alcohol"**

*   **Barb's** = [[Barbiturates]] (e.g., [[Phenobarbitone]])
*   **Car** = [[Carbamazepine]]
*   **Revs** = [[Rifampicin]]
*   **Producing** = [[Phenytoin]]
*   **Great** = Griseofulvin
*   **Smoke** = St. John's wort / Smoking (polycyclic aromatic hydrocarbons)
*   **Chronic Alcohol** = Chronic alcohol consumption (Note: *Acute* alcohol consumption is an enzyme inhibitor)

---

### Clinical Consequences of Enzyme Induction

The induction of microsomal enzymes has profound clinical and pharmacological implications, frequently leading to [[drug interactions]] that require dose adjustments.

#### 1. Decreased Intensity and Duration of Drug Action
For drugs that are inactivated by hepatic metabolism, induction leads to sub-therapeutic plasma levels and potential drug failure.
*   *Example:* Co-administration of [[Rifampin]] with [[oral contraceptives]] accelerates the metabolism of estrogen/progestin, leading to contraceptive failure and unwanted pregnancy.
*   *Example:* [[HIV  AIDS\|Nevirapine]] (an anti-HIV drug) can lose its therapeutic efficacy if given with strong inducers.

#### 2. Increased Action of Prodrugs
If a drug is administered as an inactive prodrug that requires enzymatic activation, enzyme induction will accelerate its conversion into the active form, potentially causing a rapid spike in drug effects.

#### 3. Increased Toxicity from Toxic Metabolites
For drugs where the metabolic byproducts are toxic, induction significantly increases the risk of cellular damage.
*   *Example:* [[Paracetamol]] is partially metabolized by CYP2E1 into the toxic intermediate N-acetyl-p-benzoquinone imine (NAPQI). Chronic alcohol consumption induces CYP2E1, causing paracetamol toxicity and severe hepatocyte death at much lower doses.

#### 4. Autoinduction (Pharmacokinetic Tolerance)
Some drugs can induce the very enzymes responsible for their own metabolism. This leads to gradually decreasing plasma levels over the first few weeks of therapy, requiring upward dose titration.
*   *Example:* Carbamazepine and Rifampicin induce their own metabolism. 

#### 5. Precipitation of Acute Intermittent Porphyria
Enzyme induction increases overall [[porphyrin synthesis]] by derepressing the enzyme delta-aminolevulinic acid synthetase (ALA synthetase) in the mitochondria.
*   *Example:* Administration of Barbiturates can precipitate a life-threatening attack of [[acute intermittent porphyria]] in susceptible individuals.

#### 6. Faster Metabolism of Endogenous Substrates
Induction is not limited to exogenous drugs; it also accelerates the breakdown of physiological substances.
*   *Example:* Increased clearance of endogenous [[steroid hormones]], [[cholesterol]], [[bile salts]], and vitamins (like [[Vitamin D]] and [[Vitamin K]]) which can lead to conditions such as [[osteomalacia]] in patients on chronic phenytoin therapy.

---

### Important Drug-Drug Interactions (Summary Table)

| Inducer Drug | Object Drug (Substrate) | Clinical Consequence |
| :--- | :--- | :--- |
| **Rifampicin** | **Oral contraceptives** | Accelerated clearance leading to **contraceptive failure**. |
| **Phenytoin / Phenobarbitone** | **Warfarin** | Increased metabolism leading to decreased INR and **loss of anticoagulant effect**; risk of [[thrombosis]]. |
| **Chronic alcohol** | **Paracetamol** | Increased production of NAPQI leading to fulminant **hepatic necrosis**. |
| **St. John's wort** | **[[Cyclosporine]]** / **[[Digoxin]]** | Decreased plasma levels leading to **[[Keratoplasty#Graft Rejection\|graft rejection]]** or **[[heart failure]]** exacerbation. |
| **Carbamazepine** | **Carbamazepine** (itself) | **Autoinduction** resulting in dropping plasma levels over 2–4 weeks; requires dose adjustment. |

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
