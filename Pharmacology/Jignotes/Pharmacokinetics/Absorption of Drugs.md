---
status: pending
tags: []
subject: Pharmacology
topic: Pharmacokinetics
up: 12
Date: 2026-09-18
Time: 19:13
video link:
---

# Absorption of Drugs

# Drug Absorption

Drug absorption is defined as the passage of a drug from its site of administration into the systemic circulation. For any drug to produce its specific therapeutic response, it must be absorbed and distributed in adequate concentrations to its site of action.

## Mechanisms of Drug Transport Across Biological Membranes

Drugs must cross multiple lipid bilayers to enter the bloodstream. The movement of drug molecules occurs via several distinct physiological processes:

*   **Passive Diffusion**: This is the most common mechanism for drug absorption. It occurs along a concentration gradient and requires the drug to be lipid soluble and in a unionized state (non-polar).
*   **Carrier-Mediated Transport**: Involves specialized transmembrane proteins and can be further divided into:
    *   *[[Facilitated Diffusion]]*: Moves drugs down their concentration gradient without the expenditure of cellular energy.
    *   *[[Active Transport]]*: Requires energy to pump drugs against a concentration gradient and is subject to saturation and competitive inhibition.
*   **[[Endocytosis]] and [[Exocytosis]]**: These processes involve the invagination of the [[cell membrane]] to engulf and transport large molecular weight substances, such as [[Protein|proteins]] and [[Vitamin B12\|vitamin B12]] (which relies on intrinsic factor for uptake).

> [!warning] Diagram Alert
> Flowchart depicting the different mechanisms of drug transport across the cell membrane: Passive Diffusion, Facilitated Diffusion, Active Transport, and Endocytosis

## Factors Affecting Drug Absorption

The rate and extent of absorption depend heavily on the [[L-Asparaginase#Route of Administration|route of administration]], physicochemical properties of the drug, and physiological variables.

### 1. pH and Ionization
The absorption of a drug is highly dependent on the pH of the surrounding medium and the drug's acid dissociation constant (pKa). 
*   **Weakly Acidic Drugs** (e.g., [[Aspirin#Aspirin|Aspirin]], [[Barbiturates]]): These remain unionized in an acidic environment like the stomach (pH ~1.5-2.5) and are rapidly absorbed there.
*   **Weakly Basic Drugs** (e.g., [[Pethidine]], Ephedrine): These remain unionized in an alkaline environment like the small intestine and are optimally absorbed in this region.
*   **[[Influence of pH on Drugs#Ion Trapping|Ion Trapping]]**: If a basic drug is administered intravenously, it may diffuse from the blood into the acidic environment of the stomach, rapidly ionize, and become trapped there. Strong acids and bases remain highly ionized in all physiological pH ranges and are poorly absorbed.

> **Mnemonic**: Remember **LUNA** for ideal absorption conditions across lipid membranes:
> **L**ipid soluble
> **U**nionized
> **N**on-polar
> **A**bsorbed

### 2. Absorbing Surface Area
Despite the ionization rules, the absolute maximum absorption of *both* acidic and basic drugs occurs in the small intestine. This is due to its massive surface area provided by the intestinal microvilli. Conversely, conditions like short bowel syndrome (surgical resection of the small intestine) severely decrease the available surface area, leading to poor drug absorption and requiring dosage adjustments or alternative routes of administration.

### 3. Pharmaceutical Formulation
For solid dosage forms, absorption first requires the disintegration of the tablet or capsule, followed by the dissolution of the active drug into the surrounding biological fluids. 

| Factor | Effect on Absorption |
| :--- | :--- |
| **Particle Size** | Smaller particle size increases the surface area for dissolution, leading to faster absorption. |
| **Lipid Solubility** | High lipid solubility massively favors rapid passive diffusion across the gut wall. |
| **Molecular Size** | Very large molecules (like peptides or [[monoclonal antibodies]]) have poor oral absorption. |

## Bioavailability and First-Pass Metabolism

**Bioavailability (F)** describes the fractional extent to which an administered dose of a drug reaches its site of action or the systemic circulation in an unchanged, active form. 
*   **Intravenous Route**: Provides 100% bioavailability since the drug is delivered directly into the bloodstream.
*   **Oral Route**: Generally offers less than 100% bioavailability because the drug must navigate the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] and the portal circulation.

Important pharmacokinetic parameters used to evaluate absorption include:
*   **Cmax**: The maximum plasma concentration achieved after a dose is administered.
*   **Tmax**: The time required to reach the maximum plasma concentration, which reflects the *rate* of absorption.
*   **Area Under the Curve (AUC)**: Reflects the total *extent* of absorption and overall drug exposure over time.

**First-Pass Metabolism (Presystemic Metabolism)**
When a drug is administered orally, it is absorbed across the intestinal epithelium and enters the portal vein, which routes it directly through the Liver before it can reach the systemic circulation. If the drug is highly susceptible to metabolic degradation by intestinal or hepatic enzymes, a significant portion of it will be destroyed during this "first pass". This phenomenon severely reduces the drug's oral bioavailability.

> [!warning] Diagram Alert
> Anatomical illustration showing the path of an orally ingested drug through the gastrointestinal tract, entering the portal vein, undergoing first-pass metabolism in the liver, and finally entering the systemic circulation

## Role of ABC Transporters (P-glycoprotein)

The **ATP-binding cassette (ABC)** transporters, most notably **P-glycoprotein (P-gp / MDR-1)**, act as powerful protective efflux pumps located in the [[intestinal mucosa]], Liver, and the Blood-Brain Barrier.
*   **In the Gastrointestinal Tract**: P-gp actively pumps absorbed drug molecules back into the intestinal lumen, significantly limiting their net absorption and systemic bioavailability.
*   **In the Blood-Brain Barrier**: It limits drug exposure to the [[central nervous system]]. For example, the antidiarrheal drug [[Loperamide]] is a strong P-gp substrate; it is efficiently pumped out of the brain, preventing central opioid effects.
*   **In Pathological States**: [[Clinical Aspects of Neoplasia|Cancer cells]] and bacteria can utilize these pumps to expel drugs, thereby conferring Multidrug Resistance.

### Drug Interactions at the P-glycoprotein Pump
Co-administration of drugs can alter P-gp function, leading to dangerous clinical consequences:
*   **P-gp Inhibitors** (e.g., [[Clarithromycin]], Verapamil, [[Cyclosporine]]): Block the efflux pump, leading to increased systemic absorption and potential Drug Toxicity (e.g., Clarithromycin given with [[Digoxin]] causes severe Digoxin Toxicity).
*   **P-gp Inducers** (e.g., [[Rifampicin]], [[Phenytoin]], Phenobarbital): Upregulate the pump, leading to excessive drug expulsion and therapeutic failure.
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
