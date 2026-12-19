---
status: pending
tags: []
subject: Pharmacology
topic: Antiviral Drugs
up: 1123
---

# Regimen for Treatment of Chronic Hepatitis C

The treatment landscape for Chronic Hepatitis C (HCV) has shifted dramatically from poorly tolerated, interferon-based therapies to highly effective, well-tolerated, all-oral Direct-Acting Antivirals (DAAs). The primary goal of therapy is to achieve a Sustained Virologic Response (SVR), defined as undetectable HCV RNA in the blood 12 or 24 weeks after completing therapy, which is considered a virologic cure.

> [!warning] Diagram Alert
> flowchart showing the HCV life cycle and specific targets of NS3/4A, NS5A, and NS5B inhibitors

#### Classes of Direct-Acting Antivirals (DAAs)

DAAs target specific nonstructural proteins of the [[Hepatitis C|Hepatitis C virus]] necessary for viral replication and assembly. They are typically used in combination to maximize efficacy and prevent [[Abacavir#Viral Resistance|viral resistance]]. 

**Mnemonic to remember DAA drug classes:**
*   ***-previr*** = **P**rotease **I**nhibitor (NS3/4A)
*   ***-asvir*** = NS5**A** inhibitor
*   ***-buvir*** = NS5**B** polymerase inhibitor

| Drug Class | Mechanism of Action | Representative Drugs |
| :--- | :--- | :--- |
| **NS3/NS4A Protease Inhibitors** | Inhibit the viral protease responsible for cleaving the HCV polyprotein into active structural and nonstructural proteins. | [[Glecaprevir]], Grazoprevir, [[Simeprevir]], Voxilaprevir, Paritaprevir |
| **[[NS5A Inhibitors]]** | Inhibit the NS5A viral protein, essential for HCV RNA replication and formation of the membranous web (replication platform). | [[Ledipasvir]], [[Velpatasvir]], [[Pibrentasvir]], [[Daclatasvir]], Elbasvir, Ombitasvir |
| **NS5B Polymerase Inhibitors** | Inhibit the RNA-dependent RNA polymerase (RdRp) responsible for replicating the viral genome. | [[Sofosbuvir]] (nucleotide analog), [[NS5B polymerase and its inhibitors#Dasabuvir\|Dasabuvir]] (non-nucleoside analog) |

#### Standard First-Line Regimens

Treatment regimens utilize Fixed-Dose Combinations (FDCs) to simplify dosing and improve adherence. Selection depends on the HCV genotype, presence of cirrhosis, prior treatment history, and [[Renal Function Tests|renal function]].

**1. Pangenotypic Regimens (Effective against all HCV genotypes 1-6)**
*   **Glecaprevir / Pibrentasvir (GLE/PIB):**
    *   **Target:** NS3/4A protease + NS5A replication complex.
    *   **Duration:** 8 weeks for treatment-naïve patients (including those with compensated cirrhosis). 12-16 weeks for treatment-experienced patients.
    *   **Special Indication:** Highly preferred for patients with severe renal impairment or [[Chronic renal failure|end-stage renal disease]] (ESRD).
*   **Sofosbuvir / Velpatasvir (SOF/VEL):**
    *   **Target:** [[NS5B polymerase and its inhibitors#NS5B Polymerase|NS5B polymerase]] + NS5A replication complex.
    *   **Duration:** 12 weeks for treatment-naïve patients.

**2. Genotype-Specific Regimens**
*   **Elbasvir / Grazoprevir (EBR/GZR):**
    *   Targeted primarily for HCV Genotype 1 and 4.
    *   Excellent option for patients with [[chronic kidney disease]]/hemodialysis.
*   **Ledipasvir / Sofosbuvir (LDV/SOF):**
    *   Highly effective for HCV Genotype 1, 4, 5, and 6.

#### Salvage Therapy for DAA Failures

For patients who fail an initial DAA regimen (often due to the development of Resistance-Associated Substitutions or RASs):
*   **Sofosbuvir / Velpatasvir / Voxilaprevir (SOF/VEL/VOX):**
    *   A triple-combination pill targeting three different viral steps (NS5B, NS5A, NS3/4A).
    *   **Duration:** 12 weeks.
    *   *Note:* If the patient has HCV Genotype 3 and cirrhosis, [[Ribavirin]] is often added to maximize SVR rates.

#### Older & Adjunctive Therapies

*   **Ribavirin:** A broad-spectrum purine nucleoside analog. Never used as monotherapy for HCV. It is still added to certain DAA regimens for hard-to-treat cases (e.g., genotype 3 with cirrhosis or decompensated disease).
    *   **Major Adverse Effect:** Dose-dependent hemolytic anemia, strictly contraindicated in pregnancy (highly teratogenic).
*   **Pegylated Interferon alfa (PegIFN-a):** Formerly the standard of care, it is an injectable cytokine that induces a host antiviral state. Mostly obsolete in modern HCV care due to severe side effects (e.g., neuropsychiatric symptoms, myelosuppression, flu-like syndrome).

#### Important Clinical Considerations and Contraindications

*   **Decompensated Cirrhosis (Child-Pugh B and C):** 
    *   **All NS3/NS4A protease inhibitors (the "-previr" drugs) are strictly contraindicated** due to significantly increased drug exposures leading to hepatotoxicity and potential liver failure. 
    *   Patients with decompensated disease should be treated with protease-inhibitor-free regimens like Sofosbuvir/Velpatasvir, often in combination with Ribavirin.
*   **Severe Renal Impairment:**
    *   Sofosbuvir is primarily renally cleared. While recently deemed safer than previously thought in renal disease, regimens like Glecaprevir/Pibrentasvir or Elbasvir/Grazoprevir are generally preferred in end-stage renal disease since they have minimal renal excretion (<1%).
*   **Drug-Drug Interactions:**
    *   **Gastric pH modifiers:** Absorption of Ledipasvir and Velpatasvir requires an acidic environment. Co-administration with proton-pump inhibitors (PPIs) drastically reduces efficacy and should be avoided or carefully timed.
    *   **Amiodarone:** Co-administration of Sofosbuvir with the antiarrhythmic Amiodarone can cause severe, life-threatening [[bradycardia]] and [[cardiac arrest]].
    *   **CYP3A4 inducers:** Strong inducers (e.g., [[Rifampin]], [[Phenytoin]], [[Carbamazepine]], St. John's wort) significantly decrease DAA concentrations, leading to virologic failure, and are contraindicated across the board.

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
