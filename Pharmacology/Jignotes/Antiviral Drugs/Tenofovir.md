---
status: pending
tags: []
subject: Pharmacology
topic: Antiviral Drugs
up: 1104
---

# Tenofovir

Tenofovir is a highly potent, broad-spectrum nucleotide reverse transcriptase inhibitor (NRTI) belonging to the class of antiviral drugs. It is formulated as a prodrug to improve oral absorption and cellular permeability.

### Formulations
It is available in two distinct oral prodrug formulations:
1. **Tenofovir disoproxil fumarate (TDF):** The older formulation, requiring a standard adult daily dose of 300 mg.
2. **Tenofovir alafenamide (TAF):** A newer formulation that achieves improved anti-viral activity at significantly lower doses (e.g., 25 mg daily).

> [!warning] Diagram Alert
> mechanism of action showing conversion of tenofovir prodrugs to tenofovir and its sequential phosphorylation to tenofovir diphosphate resulting in dna chain termination

### Mechanism of Action
* **Prodrug Activation:** Both TDF and TAF are hydrolyzed by esterases and cellular enzymes to release the parent compound, tenofovir, intracellularly. 
* **Phosphorylation:** Intracellular cellular kinases sequentially phosphorylate the drug into its active metabolite, **tenofovir diphosphate** (which is structurally a triphosphate, as the parent drug already contains one phosphate group).
* **Viral Inhibition:** Tenofovir diphosphate acts as a competitive inhibitor of the viral [[reverse transcriptase]] enzyme.
* **Chain Termination:** It competes with the natural substrate (deoxyadenosine triphosphate) for incorporation into the nascent viral DNA. Because it lacks a complete ribose ring (specifically the 3'-hydroxyl group), its incorporation leads to premature DNA chain termination.
* **Selective Toxicity:** It has a broad-spectrum affinity for viral DNA polymerases but possesses very low affinity for human DNA polymerase alpha, DNA polymerase beta, and mitochondrial DNA polymerase gamma, which accounts for its selective toxicity.

### Spectrum of Activity & Clinical Uses
Tenofovir demonstrates potent activity against several critical viruses:
* **Human Immunodeficiency Virus 1 (HIV-1)**
* **Human Immunodeficiency Virus 2 (HIV-2)**
* **[[Viral Hepatitis B and C\|Hepatitis B Virus]] (HBV)**

**Major Clinical Indications:**
* **[[HIV  AIDS|HIV infection]]:** Used as a foundational backbone in antiretroviral therapy (ART) regimens, typically combined with other agents such as [[emtricitabine]] and an integrase inhibitor or non-nucleoside reverse transcriptase inhibitor.
* **[[Rabies#Pre-Exposure Prophylaxis|Pre-exposure prophylaxis]] (PrEP):** Co-formulated with emtricitabine for adults at high risk of acquiring HIV.
* **[[Hepatitis B|Chronic Hepatitis B]]:** Considered a first-line agent due to high efficacy and low rates of viral resistance. It is highly effective even in [[lamivudine]]-resistant cases.

### Pharmacokinetics (ADME)
* **Absorption:** TDF has an oral bioavailability of approximately 25% under fasted conditions, which increases by about 40% when taken with a high-fat meal. TAF circulates primarily as the uncleaved prodrug, leading to lower systemic tenofovir levels. 
* **Distribution:** Protein binding is negligible (<8%). 
* **Metabolism:** Neither TDF nor TAF is metabolized by the hepatic [[cytochrome P450]] (CYP) system. 
* **Excretion:** Tenofovir is primarily renally excreted (70%–80% unchanged in the urine). 
* **Dose Adjustment:** Required in patients with renal impairment (e.g., creatinine clearance <50 mL/min). Approximately 10% is removed by a 4-hour hemodialysis session.

### Comparison of Tenofovir Prodrugs

| Feature | Tenofovir disoproxil fumarate (TDF) | Tenofovir alafenamide (TAF) |
| :--- | :--- | :--- |
| **Standard Dose** | 300 mg/day | 25 mg/day |
| **Intracellular Concentration** | Standard | 5- to 7-fold higher than TDF |
| **Systemic Plasma Levels** | Higher | Significantly lower |
| **Renal Toxicity Risk** | Moderate/High | Low |
| **Bone Density Impact** | Moderate bone mineral loss | Minimal bone mineral loss |

### Adverse Effects
While generally well-tolerated, notable adverse events include:
* **Gastrointestinal:** Nausea, [[Epidemiology & control of acute diarrheal disease|diarrhea]], flatulence, and abdominal discomfort.
* **Renal Toxicity:** [[Acute renal failure]] and Fanconi syndrome (proximal renal tubular dysfunction) can occur, especially with TDF. Regular monitoring of serum creatinine and [[phosphorus]] is necessary.
* **Bone Effects:** Loss of bone mineral density (osteopenia/osteoporosis), largely associated with the TDF formulation.
* **Hepatic/Systemic:** Severe [[Alcohol Toxicity|hepatotoxicity]] with steatosis and [[Metabolic Acidosis|lactic acidosis]] are rare class effects of NRTIs. 
* **HBV Flare:** Abrupt discontinuation of tenofovir in patients co-infected with Hepatitis B virus can trigger a severe rebound of viral replication and an acute exacerbation of hepatitis.

### Drug Interactions
* **[[Didanosine]]:** Tenofovir significantly increases the area under the curve (AUC) of didanosine; these two drugs should **not** be co-administered due to increased toxicity.
* **No CYP Interactions:** Since it does not inhibit or induce CYP enzymes, it avoids many classic drug-drug interactions.

### Viral Resistance
* **K65R Mutation:** Specific resistance to tenofovir occurs via the **K65R substitution** in the viral reverse transcriptase gene, which reduces virologic efficacy.
* **Cross-Resistance Dynamics:** The presence of the **M184V mutation** (which typically confers resistance to lamivudine and emtricitabine) paradoxically partially *restores* viral susceptibility to tenofovir in strains harboring the K65R mutation.

### Mnemonic for Tenofovir
**TENOFOVIR**
* **T**hree-in-one target (HIV-1, HIV-2, Hepatitis B virus)
* **E**xcreted mostly unchanged via kidneys
* **N**ephrotoxicity risk
* **O**steoporosis / Osteopenia
* **F**anconi syndrome (proximal tubular defect)
* **O**ral prodrugs (TDF and TAF)
* **V**iral DNA chain termination
* **I**ncreases didanosine toxicity (avoid combination)
* **R**everse transcriptase inhibitor (NRTI)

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
