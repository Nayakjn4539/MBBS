---
status: pending
tags: []
subject: Pharmacology
topic: Antiretroviral Drugs
up: 1154
---
# First Line ART regimens for Children

### Principles of Pediatric ART Initiation
The current national and global approach for the management of Children Living with HIV (CLHIV) is the **"TREAT ALL" policy**. Antiretroviral Therapy (Antiretroviral Drugs) should be initiated rapidly in all diagnosed individuals regardless of their [[Antiretroviral Drugs\|CD4 count]] or WHO clinical stage. 

The primary goals of pediatric ART are to maximally and durably suppress [[Human Immunodeficiency Virus]] ([[HIV  AIDS|HIV]]) replication, restore the immature immune system, prevent [[HIV  AIDS\|Opportunistic Infections]] (OIs), and ensure normal physical and cognitive growth.

### Preferred First-Line ART Regimens
The selection of a first-line regimen for a child is strictly dictated by **age** and **body weight bands**. The current shift in guidelines strongly favors [[Dolutegravir]] (DTG) based regimens for eligible children due to a higher genetic barrier to resistance, better viral suppression rates, and fewer long-term metabolic toxicities compared to older regimens.

| Patient Criteria | Preferred Anchor Drug | Key Considerations |
| :--- | :--- | :--- |
| **Age < 6 years** AND **Body weight < 20 kg** | **Lopinavir/ritonavir (LPV/r)** | Serves as the primary anchor drug combined with an NRTI backbone (usually [[Abacavir]] + [[Lamivudine]] or [[Zidovudine]] + Lamivudine). |
| **Age > 6 years** AND **Body weight > 20 kg** | **Dolutegravir (DTG)** | Preferred anchor drug. Children currently stable on LPV/r who cross the 6 years/20 kg threshold (with viral load < 1000 copies/mL) should be transitioned to DTG to simplify the regimen and avoid long-term metabolic consequences. |
| **Adolescents (>10 years & >30 kg)** | **Dolutegravir (DTG)** | Typically treated with adult-equivalent fixed-dose combinations like **TLD** ([[Tenofovir]] + Lamivudine + Dolutegravir). |

> [!warning] Diagram Alert
> Flowchart detailing the selection of pediatric first-line ART regimens based on age (<6 years vs >6 years) and weight (<20 kg vs >20 kg) cutoffs

### Management of First-Line ART with TB Co-Infection
[[Tuberculosis]] ([[National Tuberculosis Elimination Program|TB]]) is a common co-infection in CLHIV. Treating both conditions simultaneously presents pharmacological challenges due to profound drug-drug interactions. [[Rifampicin]] is a potent inducer of hepatic [[Cytochrome P450]] enzymes and drug transporters, which significantly reduces the bioavailability of many Antiretroviral Drugs.

*   **Timing of ART:** Initiate Anti-Tubercular Therapy ([[Antitubercular Drugs|ATT]]) first. Start ART within 2 weeks of initiating ATT (except in TB meningitis, where ART must be delayed 4-8 weeks to prevent severe [[Immune Reconstitution Inflammatory Syndrome]]).
*   **Regimen Modifications During Rifampicin Therapy:**
    1.  **For Children on Dolutegravir (DTG):** Increase the dose to **50 mg twice daily** (from once daily) to overcome increased metabolism.
    2.  **For Children on Lopinavir/ritonavir (LPV/r):** Use **Super-boosted Lopinavir/ritonavir**. This involves adding extra [[Ritonavir]] to achieve a 1:1 ratio of Lopinavir to Ritonavir, combating the rapid clearance induced by Rifampicin.
    3.  **For Children on [[Efavirenz]] (EFV):** No dose modification is required, as Efavirenz maintains therapeutic plasma levels despite enzyme induction.

*Mnemonic for TB-HIV drug adjustments:*
> **R**ifampicin **R**equires **R**itonavir (super-boosting) or **D**ouble **D**olutegravir!

**Important Clinical Pearl:** These dose modifications (super-boosted LPV/r or double-dose DTG) must be continued for **2 weeks after stopping Rifampicin-based ATT** to account for the time needed for hepatic enzyme levels to return to baseline.

### Pharmacological Overview of Preferred Pediatric Drugs

*   **[[Nucleoside Reverse Transcriptase Inhibitors]] (NRTIs):** 
    *   *Zidovudine (AZT):* Can cause dose-related bone marrow suppression (anemia, neutropenia).
    *   *Abacavir (ABC):* Risk of fatal hypersensitivity reaction (screen for HLA-B*5701 where possible).
    *   *Lamivudine (3TC):* Highly tolerated, low systemic toxicity, forms the core of almost all NRTI backbones.
*   **[[Protease Inhibitors]] (PIs):**
    *   *Lopinavir/ritonavir (LPV/r):* Co-formulated with sub-therapeutic Ritonavir as a pharmacokinetic enhancer (booster) to inhibit CYP3A4 and prolong the half-life of [[Lopinavir]]. Associated with long-term dyslipidemia, lipodystrophy, and insulin resistance. 
*   **Integrase Strand Transfer Inhibitors (INSTIs):**
    *   *Dolutegravir (DTG):* Blocks the catalytic activity of HIV-integrase, preventing integration of proviral DNA into the host chromosome. Highly potent, well-tolerated, with a high barrier to resistance. Side effects are mild (insomnia, headache).

### Adherence, Monitoring, and Follow-Up 
*   **Weight-Based Dosing:** The first 6 months of ART are critical as children rapidly recover and gain weight. Doses must be meticulously documented and adjusted according to weight bands at every single visit to prevent under-dosing and subsequent virologic failure.
*   **Step-Up Counseling:** If a child's Plasma Viral Load exceeds 1,000 copies/mL despite being on ART, intensive "step-up" adherence counseling should be provided for 3 months with caregiver involvement. If the repeat viral load remains >1,000 copies/mL with >95% adherence, the child should be evaluated for treatment failure and referred to a clinical expert panel (SACEP) for second-line ART.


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
