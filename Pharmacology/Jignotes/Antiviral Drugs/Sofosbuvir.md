---
status: pending
tags: []
subject: Pharmacology
topic: Antiviral Drugs
up: 1111
---

# Sofosbuvir

> [!warning] Diagram Alert
> Flowchart illustrating the conversion of the Sofosbuvir prodrug into its active nucleoside analogue triphosphate form and its subsequent binding and inhibition of the HCV NS5B RNA-dependent RNA polymerase

### Overview and Classification
* **Drug Class:** Direct-acting antiviral (DAA) agent.
* **Subclass:** Nucleotide analogue / NS5B polymerase inhibitor.
* **Primary Indication:** Treatment of chronic Hepatitis C virus (HCV) infection. 

### Mechanism of Action
* **Prodrug Activation:** Sofosbuvir is administered as an oral prodrug. Upon entering the [[Bilirubin Metabolism|hepatocyte]], it undergoes sequential intracellular metabolism (hydrolysis and phosphorylation) to form a pharmacologically active uridine nucleoside analogue triphosphate (known as GS-461203).
* **Target Inhibition:** The active metabolite competitively binds to the highly conserved active site of the HCV NS5B RNA-dependent RNA polymerase.
* **Chain Termination:** Because the incorporated analogue lacks a functional 3'-hydroxyl group, it prevents further elongation of the nascent viral RNA chain. This results in premature **RNA chain termination**, effectively halting viral replication.

### Antimicrobial Spectrum and Clinical Uses
* **Pan-genotypic Activity:** The [[NS5B polymerase and its inhibitors#NS5B Polymerase|NS5B polymerase]] region is highly conserved across different strains of the virus. Consequently, sofosbuvir exhibits potent activity against **all HCV genotypes (1 through 6)**.
* **Combination Therapy:** It is *never* used as a monotherapy due to the rapid development of viral resistance. To maximize the sustained virologic response (SVR), it is co-administered (often as a fixed-dose tablet) with other DAAs targeting different viral steps, including:
  * [[NS5A inhibitors]] (e.g., [[Ledipasvir]], [[Velpatasvir]], [[Daclatasvir]]).
  * NS3/4A protease inhibitors (e.g., Voxilaprevir, [[Simeprevir]]).
  * *Note:* [[Ribavirin]] may be added for hard-to-treat cases (e.g., Genotype 3 with [[Primary Biliary Cirrhosis|liver cirrhosis]]).

### Pharmacokinetics (ADME)
| Parameter | Characteristics |
| :--- | :--- |
| **Absorption** | Administered orally (standard dose: 400 mg once daily). High-fat meals can increase systemic exposure (AUC) by 67-91%, but this is not considered clinically meaningful. Can be taken with or without food. |
| **Distribution** | Modest plasma protein binding (~60-82%). |
| **Metabolism** | Extensively metabolized in the liver to the active triphosphate. The primary inactive circulating metabolite detected in the plasma is **GS-331007**. |
| **Excretion** | Primarily eliminated via [[Excretion of Drugs#Renal Excretion\|renal excretion]] (mostly as the inactive metabolite). |
| **Special Populations** | AUC of both sofosbuvir and its metabolites increases significantly in severe renal impairment (up to 171% for the parent drug and 244% for intermediate metabolites). Requires caution and historically restricted in severe [[chronic kidney disease]]. |

### Adverse Effects
Sofosbuvir is generally highly effective and well-tolerated, especially when compared to older [[Interferons|interferon]]-based therapies.
* **Common side effects:** Fatigue, headache, nausea, [[Epidemiology & control of acute diarrheal disease\|diarrhea]], [[Chronic abdominal pain\|abdominal pain]], agitation, joint pain, and [[Definition and Classification of Anemia|anemia]].
* **Severe Cardiovascular Toxicity:** Co-administration with the antiarrhythmic drug amiodarone can cause **severe symptomatic [[bradycardia]]** and [[cardiac arrest]]. This combination should be strictly avoided.

### Important Drug Interactions
* **Efflux Transporter Substrate:** Sofosbuvir is a substrate for the intestinal efflux transporter P-glycoprotein (P-gp).
* **Contraindicated with P-gp Inducers:** Co-administration with potent P-gp inducers (such as [[Rifampin]], [[Phenytoin]], [[Carbamazepine]], and St. John's wort) will significantly decrease sofosbuvir plasma concentrations, leading to virologic failure and loss of antiviral efficacy.

### Mnemonic
To easily remember the highest-yield exam facts for Sofosbuvir, think of **"SOFOS"**:
* **S** - **S**evere bradycardia with Amiodarone!
* **O** - **O**ral prodrug
* **F** - **F**or all 6 HCV genotypes (Pan-genotypic)
* **O** - **O**nly used in combination therapy (never alone)
* **S** - **S**ubstrate of P-glycoprotein (avoid inducers like Rifampin)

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
