---
status: pending
tags: []
subject: Pharmacology
topic: Antiviral Drugs
up: 1115
---

# Velpatasvir

Velpatasvir is a direct-acting antiviral (DAA) drug specifically designed for the treatment of [[Hepatitis C|Hepatitis C virus]] (HCV) infection. It is classified as an NS5A replication complex inhibitor. 

#### Mechanism of Action
*   **Target Protein:** Velpatasvir targets the NS5A protein, a viral non-structural protein.
*   **Function:** Normally, the NS5A protein forms a membranous web along with another viral protein, NS4B. This membranous web serves as an essential platform for HCV RNA replication and viral assembly.
*   **Inhibition:** By inhibiting NS5A, velpatasvir prevents the formation of this membranous web, effectively halting viral replication and assembly.

> [!warning] Diagram Alert
> mechanism of action of NS5A inhibitors blocking the formation of the membranous web in HCV replication

#### Drug Combinations and Formulations
To prevent viral resistance and maximize efficacy, velpatasvir is not used as monotherapy. It is coformulated with other direct-acting antivirals.
*   **Sofosbuvir/velpatasvir (SOF/VEL):** A common fixed-dose combination used for HCV infection.
*   **Sofosbuvir/velpatasvir/voxilaprevir (SOF/VEL/VOX):** A triple-combination therapy consisting of 400 mg [[sofosbuvir]], 100 mg velpatasvir, and 100 mg voxilaprevir.

#### Clinical Indications
*   **General Use:** Management and treatment of hepatic viral infections, exclusively Hepatitis C virus.
*   **Salvage Therapy (SOF/VEL/VOX):** The 12-week SOF/VEL/VOX regimen is specifically indicated as second-line treatment for patients with HCV genotypes 1-6 who have previously failed a DAA regimen. 
*   **Genotype-Specific Considerations:** In patients suffering from HCV genotype 3 combined with cirrhosis, the addition of [[ribavirin]] to the SOF/VEL/VOX regimen is required to maximize the sustained virologic response (SVR).

#### Pharmacokinetics and Drug Interactions
*   **Metabolism & Transport:** [[NS5A inhibitors]], including velpatasvir, are metabolized by hepatic CYP450 isoenzymes. 
*   **P-glycoprotein (P-gp):** They also act as inhibitors of P-glycoprotein. 
*   **Clinical Significance:** Due to their effects on CYP450 and P-gp, these agents carry a high risk of clinically significant drug-drug interactions.

#### Adverse Effects
When utilized in the SOF/VEL/VOX fixed-dose combination, the most commonly reported adverse reactions include:
*   Headache (21%)
*   Fatigue (17%)
*   [[Acute Diarrhoeal Diseases|Diarrhea]] (13%)
*   Nausea (13%)

#### Resistance
*   The presence of NS5A resistance-associated substitutions (RASs) or other substitutions (like NS3 or NS5B) prior to treatment does *not* negatively influence the likelihood of achieving sustained virologic response (SVR) when utilizing the SOF/VEL/VOX regimen.

---

### HCV Direct-Acting Antiviral (DAA) Naming Convention

| Drug Class | Suffix | Target | Example |
| :--- | :--- | :--- | :--- |
| **NS5A Inhibitors** | **-asvir** | NS5A replication complex | Velpatasvir, [[Ledipasvir]], [[Daclatasvir]] |
| **NS3/4A Protease Inhibitors** | **-previr** | NS3/4A protease | Voxilaprevir, [[Simeprevir]], [[Glecaprevir]] |
| **NS5B Polymerase Inhibitors** | **-buvir** | NS5B RNA-dependent RNA polymerase | Sofosbuvir, [[NS5B polymerase and its inhibitors#Dasabuvir\|Dasabuvir]] |

> **Mnemonic:** 
> **A S**mart **V**iral **I**nhibito**R** 
> **-asvir** targets N**S5A** (Notice the "**A**" and "**S**" in both the suffix and the target).
> **P**rotease **R**eplication **E**vading **VIR**us
> **-previr** targets **PR**otease.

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
