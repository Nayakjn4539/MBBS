---
status: pending
tags: []
subject: Pharmacology
topic: Antiviral Drugs
up: 1121
---

### NS5A Inhibitors

NS5A inhibitors are a crucial class of Direct-Acting Antivirals (DAAs) used extensively in the modern treatment of [[Hepatitis C|Hepatitis C Virus]] (HCV) infections. They target specific viral proteins to halt the replication cycle and cure the infection.

#### Mechanism of Action
*   **Target Protein:** These drugs specifically inhibit the viral NS5A protein. 
*   **Function of NS5A:** The NS5A protein is an essential, multifunctional zinc-binding phosphoprotein required for both HCV RNA replication and viral assembly.
*   **Replication Blockade:** Along with the viral protein NS4B, NS5A facilitates the formation of a membranous web within the host hepatocyte. This web serves as a necessary physical platform for viral replication. By inhibiting NS5A, these drugs prevent the formation of this membranous web, thereby completely disrupting the viral replication complex.

> [!warning] Diagram Alert
> Mechanism of action of NS5A inhibitors blocking the formation of the membranous web in HCV replication

#### Drugs in the Class
All drugs in this class share a common naming convention, making them easy to identify on exams.

**Mnemonic to remember NS5A Inhibitors:**
> Look for the suffix **"-ASVIR"**. 
> *Think:* "A for NS5**A**" = **ASVIR**
> **L-O-V-E P-D** (Love PD):
> **L**edipasvir, **O**mbitasvir, **V**elpatasvir, **E**lbasvir, **P**ibrentasvir, **D**aclatasvir

| Drug Name | Common Co-formulation (DAA combinations) |
| :--- | :--- |
| **[[Ledipasvir]]** | Formulated with [[Sofosbuvir]] |
| **Ombitasvir** | Formulated with Paritaprevir, [[Ritonavir]], and often [[NS5B polymerase and its inhibitors#Dasabuvir\|Dasabuvir]] |
| **[[Velpatasvir]]** | Formulated with Sofosbuvir (and sometimes Voxilaprevir) |
| **Elbasvir** | Formulated with Grazoprevir |
| **[[Pibrentasvir]]** | Formulated with [[Glecaprevir]] |
| **[[Daclatasvir]]** | *Exception:* Not strictly coformulated; can be administered as a standalone pill but must be combined clinically with other DAAs like Sofosbuvir. |

*Note: Monotherapy is never used for HCV treatment to prevent resistance; NS5A inhibitors are always used in combination regimens.*

#### Pharmacokinetics and Drug Interactions
NS5A inhibitors possess a number of clinically significant drug-drug interactions, primarily due to their metabolism and effects on transport proteins.

*   **Metabolism:** They are primarily metabolized by hepatic [[cytochrome P450]] isoenzymes (especially CYP3A4). 
*   **Transporter Inhibition:** They act as inhibitors of P-glycoprotein (P-gp), which can alter the plasma levels of co-administered medications that are P-gp substrates.
*   **Daclatasvir Specifics:**
    *   Extensively metabolized by CYP3A4.
    *   **Contraindication:** Do not use with strong CYP3A4 inducers (e.g., [[Rifampin]], [[Phenytoin]]), as this leads to subtherapeutic antiviral levels and potential treatment failure.
    *   **Dose Modifications:** The dose must be *decreased* when given with strong CYP3A4 inhibitors and *increased* when given with moderate CYP3A4 inducers.
*   **Ledipasvir Specifics (pH-Dependent Absorption):**
    *   The absorption of Ledipasvir is significantly reduced when gastric pH is increased.
    *   **Clinical Management:** Patients taking proton-pump inhibitors (PPIs) must either discontinue the PPI during HCV therapy or take the PPI simultaneously with the Ledipasvir-containing regimen under *fasted conditions* (when gastric pH is at its lowest) to ensure adequate drug absorption.

#### Clinical Profile & Adverse Effects
*   **Efficacy:** Highly efficacious, leading to Sustained Virologic Response (SVR) (essentially a clinical cure) in over 90-95% of patients when combined with other DAAs (like NS5B polymerase inhibitors or NS3/NS4A protease inhibitors).
*   **Adverse Effects:** These agents are generally well-tolerated. The most commonly reported side effects across DAA regimens are mild and include fatigue, headache, nausea, and diarrhea. 
*   **Safety Warning:** Caution is warranted in patients co-infected with [[Viral Hepatitis B and C\|Hepatitis B Virus]] (HBV), as clearance of HCV with DAAs can lead to reactivation of HBV.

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
