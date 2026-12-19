---
status: pending
tags: []
subject: Pharmacology
topic: Antiviral Drugs
up: 1110
---
# Ribavirin

Ribavirin is a broad-spectrum antiviral agent utilized in the management of both respiratory viral infections and hepatic viral infections, specifically [[Hepatitis C|Hepatitis C virus]] (HCV). 

#### Pharmacokinetics (ADME)
The pharmacokinetic profile of Ribavirin showcases its wide distribution and specific transporter requirements for cellular entry.

*   **Absorption:** 
    *   Average oral bioavailability is approximately 45% to 50%.
    *   Co-administration with food substantially increases plasma levels.
*   **Distribution:** 
    *   Widely distributed throughout the body with a large [[volume of distribution]] (9.3 ± 1.5 L/kg).
    *   Acts as a substrate for equilibrative and concentrative nucleoside uptake transporters, specifically ENT1 (SLC29A1), CNT2 (SLC28A2), and CNT3 (SLC28A3).
    *   Highly concentrates in [[Red Cells|erythrocytes]] (red blood cells) and peripheral blood mononuclear cells, achieving a red blood cell-to-plasma concentration ratio of ~60 at steady state.
    *   Plasma protein binding is 0%.
*   **Metabolism:** 
    *   Undergoes extensive hepatic metabolism via deribosylation and hydrolysis to a triazole carboxamide.
    *   Metabolized into mono-, di-, and triphosphate derivatives intracellularly.
*   **Excretion:** 
    *   Principal routes of elimination are renal excretion of both the parent drug (35 ± 8%) and its metabolites.
    *   The elimination half-life of the parent drug is 28 ± 7 hours, but following multiple oral dosing, clearance decreases by >50%, resulting in a prolonged terminal half-life of 150 ± 50 hours. The half-lives of its phosphorylated derivatives in red blood cells mirror the parent plasma half-life of 7–10 days.

> [!warning] Diagram Alert
> flowchart showing Ribavirin absorption, transport via ENT1/CNT2/CNT3 into cells, hepatic metabolism into triazole carboxamide, and renal excretion

#### Therapeutic Uses and Routes of Administration
Ribavirin is highly versatile and can be administered via multiple routes depending on the target viral infection.

| Route of Administration | Indication / Viral Target | Clinical Notes |
| :--- | :--- | :--- |
| **Oral** | Hepatitis C virus (HCV) | Used in combination with Direct-acting antivirals (DAAs) (e.g., [[sofosbuvir]] + [[ledipasvir]] or [[velpatasvir]]) for treating HCV in scenarios like decompensated cirrhosis or genotype 1a HCV with preexisting NS5A resistance-associated substitutions (RASs). |
| **Inhalation (Aerosol)** | [[Respiratory syncytial virus]] (RSV) | Used for a variety of respiratory viruses. |
| **Intravenous (IV)** | Hemorrhagic fever & Severe [[Influenza]] | Reserved for severe, life-threatening viral infections. |

#### Adverse Effects and Precautions
*   **Renal Impairment:** Due to significant [[Excretion of Drugs#Renal Excretion|renal excretion]], the dosage of Ribavirin must be reduced in patients with renal impairment. Even with dose adjustments, patients with compromised [[Renal Function Tests|renal function]] often have difficulty tolerating the drug.

#### 🧠 Mnemonic for Ribavirin
To remember the key routes and indications, think of **RIBA**:
*   **R** - **R**espiratory syncytial virus (Inhaled)
*   **I** - **I**ntravenous for Influenza & hemorrhagic fever
*   **B** - **B**ioavailability increases with food
*   **A** - **A**djust dose in renal impairment 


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
