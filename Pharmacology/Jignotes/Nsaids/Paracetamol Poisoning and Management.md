---
status: pending
tags: []
subject: Pharmacology
topic: Nsaids
up: 181
---

# Paracetamol Poisoning and Management

### Pathophysiology of Paracetamol Toxicity

[[Paracetamol]] (also known as [[acetaminophen]]) is generally safe at therapeutic doses but causes severe, potentially fatal hepatic necrosis in overdose. The mechanism of toxicity revolves around the saturation of normal metabolic pathways and the accumulation of a highly reactive, toxic intermediate.

*   **Normal Metabolism:** At standard therapeutic doses (1-3 g/day), paracetamol is primarily metabolized in the liver via glucuronidation and sulfation into non-toxic metabolites. A very small fraction (approximately 5%) is oxidized by the cytochrome P450 system (specifically the isoenzyme CYP2E1) to form N-acetyl-p-benzoquinone imine (NAPQI). Under normal circumstances, this small amount of NAPQI is rapidly detoxified by conjugation with hepatic glutathione ([[Glutathione|GSH]]) and subsequently excreted in the urine as mercapturic acid.
*   **Overdose Mechanism:** When a patient ingests a toxic amount (e.g., >4 g/day), the sulfation pathway and glucuronidation pathway quickly become saturated. The excess drug is shunted to the oxidative cytochrome P450 pathway, generating massive amounts of NAPQI. 
*   **Cellular Damage:** The overproduction of NAPQI rapidly depletes intracellular glutathione stores. The unbound, highly reactive NAPQI then binds covalently to nucleophilic cellular macromolecules. This disrupts enzymatic systems, leading to severe [[oxidative stress]], [[apoptosis]], and ultimately hepatocellular death. 

> [!warning] Diagram Alert
> Flowchart comparing normal paracetamol metabolism (glucuronidation/sulfation) versus overdose metabolism (saturation of primary pathways, CYP2E1 shunting, massive NAPQI formation, glutathione depletion, and subsequent hepatocyte destruction)

### Clinical and Histological Features

*   **Histopathology:** Toxicity typically presents as centrilobular necrosis with relative periportal sparing in the liver. 
*   **Extrahepatic manifestations:** Extreme toxicity can also cause renal tubular necrosis and severe hypoglycemic coma.
*   **Toxic Dose Thresholds:** The general toxic dose is 150 to 450 mg/kg or approximately 10 grams total ingestion, while doses exceeding 80 grams are universally fatal without immediate intervention. Toxicity is described as progressing through four clinical phases.

### Risk Factors for Enhanced Toxicity

Certain patient profiles are at a much higher risk of developing [[Alcohol Toxicity|hepatotoxicity]] at lower doses due to enzyme induction or baseline glutathione depletion. 

| Risk Factor | Mechanism of Exacerbated Toxicity |
| :--- | :--- |
| **Chronic Alcoholism** | Chronic [[Alcohol - Acute and Chronic\|ethanol]] intake acts as a potent inducer of CYP2E1, increasing the conversion of the drug into NAPQI. It also causes baseline depletion of glutathione. *(Note: Acute alcohol co-ingestion may paradoxically be protective by competing for CYP2E1 binding sites)*. |
| **Fasting / [[Integrated Child Development Services\|Malnutrition]]** | Markedly reduces endogenous glutathione reserves, allowing NAPQI to cause damage earlier. |
| **Enzyme-Inducing Drugs** | Drugs like [[isoniazid]] directly induce CYP2E1 activity, shunting a higher fraction of the drug into the toxic oxidative pathway. |

### Diagnosis and Monitoring 

The cornerstone of predicting toxicity and guiding treatment in acute ingestions is the **Rumack-Matthew nomogram**. 

*   **Function:** It is a logarithmic graph that plots the serum acetaminophen level against the time since ingestion.
*   **Timing:** To be clinically useful and accurate, blood levels must be obtained between **4 and 24 hours post-ingestion**. 
*   **Interpretation:** If the plotted coordinate falls above the established "treatment line," the patient is at high risk for hepatic necrosis and requires immediate antidote therapy. 

### Medical Management and Treatment 

Effective management relies on a stepwise care approach involving decontamination, specific antidotes, and supportive measures. 

**1. Specific Antidote: N-acetylcysteine (NAC)**
N-acetylcysteine is the definitive antidote for paracetamol poisoning and acts primarily as a sulfhydryl donor. 
*   **Mechanisms of Action:** 
    *   Functions as a glutathione precursor to stimulate endogenous synthesis.
    *   Acts directly as a glutathione substitute to conjugate with and detoxify NAPQI.
    *   Assists with the saturated sulfation pathway.
    *   Serves as an antioxidant to aid in hepatic recovery.
*   **Optimal Timing:** NAC is remarkably effective at preventing liver damage if initiated within **8 to 10 hours** of the ingestion.

> **Mnemonic for NAC Actions: "NAC saves the MACromolecules"**
> **N**ormalizes glutathione levels (acts as a precursor/substitute)
> **A**ntioxidant properties to aid liver recovery
> **C**onjugates directly with NAPQI via sulfhydryl group donation 

**2. Surgical Intervention**
*   If the patient progresses to fulminant liver failure and does not respond to N-acetylcysteine therapy, the definitive and life-saving intervention is an emergency liver transplantation.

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
