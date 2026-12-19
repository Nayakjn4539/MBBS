---
status: pending
tags: []
subject: Pharmacology
topic: Antiviral Drugs
up: 1109
---
# Anti Hepatitis C Drugs

### Overview of Hepatitis C Therapeutics
[[Hepatitis C|Hepatitis C Virus]] (HCV) is an RNA virus that causes chronic hepatitis. Unlike the [[Viral Hepatitis B and C\|Hepatitis B Virus]], HCV does not integrate into host chromosomal DNA. The primary treatment for HCV has shifted dramatically from poorly tolerated [[interferons]] to highly effective, targeted Direct-Acting Antivirals (DAAs). 

> [!warning] Diagram Alert
> HCV life cycle within a hepatocyte showing targets for NS3/NS4A protease inhibitors, NS5A replication complex inhibitors, and NS5B polymerase inhibitors

During replication, the HCV RNA genome is translated into a single polyprotein. This polyprotein is then cleaved into individually active structural and nonstructural proteins by cellular and viral proteases, creating key targets for drug therapy.

---

### Direct-Acting Antivirals (DAAs)

DAAs are the mainstay of modern HCV therapy. They are divided into three primary classes based on the specific nonstructural (NS) viral protein they target.

> **Mnemonic for DAA Classes & Suffixes:** 
> * **-P**revir = **P**rotease inhibitor (NS3/NS4A)
> * **-A**svir = NS5**A** inhibitor 
> * **-B**uvir = NS5**B** polymerase inhibitor

#### 1. NS3/NS4A Protease Inhibitors
*   **Examples:** [[Simeprevir]], [[Glecaprevir]], Grazoprevir, Paritaprevir, Voxilaprevir.
*   **Mechanism of Action:** Block the NS3/NS4A viral protease, preventing the cleavage and processing of the single HCV polyprotein into individually active functional proteins.
*   **Pharmacokinetics & Toxicity:** 
    *   Primarily eliminated via biliary excretion (feces).
    *   **Class Effect Warning:** Exposure to these drugs increases significantly in severe hepatic impairment. They are contraindicated in patients with decompensated cirrhosis due to the potential for severe [[Alcohol Toxicity|hepatotoxicity]] or liver failure.

#### 2. NS5A Replication Complex Inhibitors
*   **Examples:** [[Ledipasvir]], Ombitasvir, Elbasvir, [[Velpatasvir]], [[Pibrentasvir]], [[Daclatasvir]].
*   **Mechanism of Action:** Inhibit the NS5A viral protein, which is essential for HCV RNA replication and assembly. It normally forms a membranous web that serves as a structural platform for viral replication.
*   **Pharmacokinetics & Drug Interactions:**
    *   Extensively metabolized via [[Cytochrome P450]] enzymes (especially CYP3A4) and inhibit P-glycoprotein (P-gp).
    *   *Drug Interaction Alert:* Daclatasvir dose must be reduced when coadministered with strong CYP3A4 inhibitors, and increased with moderate CYP3A4 inducers.
    *   *Gastric pH Dependency:* The absorption of ledipasvir is sharply reduced at an increased gastric pH. Patients should avoid proton-pump inhibitors (PPIs) during therapy, or take them under strictly fasted conditions simultaneously with the DAA.

#### 3. NS5B Polymerase Inhibitors
*   **Examples:** [[Sofosbuvir]], [[NS5B polymerase and its inhibitors#Dasabuvir|Dasabuvir]].
*   **Mechanism of Action:** Inhibit the NS5B RNA-dependent RNA polymerase, directly halting HCV viral replication.
*   **Pharmacokinetics & Toxicity:** 
    *   Sofosbuvir undergoes sequential activation to a pharmacologically active nucleoside analogue triphosphate. 
    *   Systemic exposure to its metabolites increases substantially in severe renal impairment, necessitating caution and potential dosage adjustments in these patients.

---

### Combination DAA Therapy

To maximize the sustained virologic response (SVR) and prevent resistance, DAAs are typically formulated in fixed-dose combinations that target multiple steps in the HCV life cycle. 

| Combination Formulation | Drug Classes Combined | Key Clinical Notes |
| :--- | :--- | :--- |
| **Ledipasvir / Sofosbuvir** | NS5A + NS5B | Standard first-line therapy; watch for PPI interactions with Ledipasvir. |
| **Elbasvir / Grazoprevir** | NS5A + NS3/4A | Excellent for treatment-naive patients; predominantly fecal elimination. |
| **Sofosbuvir / Velpatasvir** | NS5B + NS5A | Pangenotypic efficacy (active across multiple HCV genotypes). |
| **Sofosbuvir / Velpatasvir / Voxilaprevir** | NS5B + NS5A + NS3/4A | Potent second-line triple therapy reserved for patients who have previously failed a primary DAA regimen. |

**Management of Resistant or Complicated Cases:** 
*   Patients with **genotype 3 HCV** and concurrent cirrhosis have historically lower cure rates and often require the addition of [[Ribavirin]] to combination regimens (like Sofosbuvir/Velpatasvir/Voxilaprevir) to achieve maximal SVR. 

---

### Other Anti-HCV Agents

While DAAs dominate modern HCV treatment, older agents still have specific adjunctive roles or historical relevance:

*   **Ribavirin:** A nonselective antiviral that is sometimes used as an adjunct to DAA therapy for difficult-to-treat genotypes (e.g., genotype 3 with cirrhosis). Its use is limited by toxicities such as hemolytic anemia.
*   **Interferons (e.g., Peginterferon alfa-2a):** Previously the standard of care for HCV, but largely abandoned due to high failure rates and severe adverse effects (flu-like symptoms, depression, myelosuppression).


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
