---
status: pending
tags: []
subject: Pharmacology
topic: Antiretroviral Drugs
up: 1127
---


# Abacavir (ABC)

## Class and Mechanism of Action
*   **Drug Class**: Nucleoside Reverse Transcriptase Inhibitor (NRTI).
*   **Chemical Nature**: It is a synthetic purine analogue specifically functioning as a guanosine analogue.
*   **Activation**: Like all NRTIs, it requires intracellular phosphorylation by host cellular kinases. It is uniquely converted into its active metabolite, carbovir 5'-triphosphate.
*   **Mechanism**: The active triphosphate form acts as a competitive inhibitor of the HIV reverse transcriptase enzyme. It gets incorporated into the growing proviral DNA chain. Because it lacks a 3'-hydroxyl group, no further nucleotides can be added, resulting in premature chain termination.

> [!warning] Diagram Alert
> Flowchart showing the intracellular phosphorylation of Abacavir to its active carbovir triphosphate form and its subsequent incorporation into viral DNA causing chain termination

## Pharmacokinetics

| Parameter | Clinical Characteristics |
| :--- | :--- |
| **Absorption** | Exhibits high oral bioavailability (~80%). Its absorption is not significantly affected by food intake. |
| **Distribution** | Good tissue penetration. The [[cerebrospinal fluid]] to plasma AUC ratio is approximately 0.3. |
| **Metabolism** | Unlike many other antiretrovirals, it is neither a substrate nor an inhibitor of [[cytochrome P450]] (CYP) enzymes. It is extensively metabolized via alcohol dehydrogenase and glucuronidation. |
| **Half-Life** | The plasma half-life is relatively short (1 to 1.5 hours), but the intracellular half-life of the active metabolite is much longer (>12 hours), which permits convenient once or twice daily dosing. |

## Clinical Uses and Dosing
*   **Indication**: Used exclusively in combination with other antiretroviral drugs for the treatment of [[human immunodeficiency virus]] (HIV) infection in adults and pediatric patients.
*   **Regimen Selection**: It is often utilized as a backbone NRTI in combination regimens, especially as an alternative to [[Tenofovir]] when the latter is contraindicated (e.g., due to baseline renal impairment or nephrotoxicity).
*   **Standard Dose**: 300 mg twice daily (BD) or 600 mg once daily (OD).

## Adverse Effects and Toxicity

### 1. Abacavir Hypersensitivity Syndrome
This is the most critical, defining, and potentially fatal toxicity of the drug, affecting approximately 2% to 5% of adult patients.
*   **Pathogenesis**: It is a genetically mediated immune response strongly linked to the HLA-B5701 allele (and the M493T allele in the heat-shock locus Hsp70-Hom) which results in a massive release of tumor necrosis factor alpha (TNF-α).
*   **Clinical Presentation**: Typically presents within the first 6 weeks of initiating therapy. It is characterized by [[fever]], maculopapular rash, [[Inflammatory Bowel disease#Gastrointestinal Symptoms|gastrointestinal symptoms]] (nausea, vomiting, abdominal pain), severe malaise, and respiratory distress (cough, pharyngitis, dyspnea).
*   **Management & Clinical Protocol**:
    1.  **Mandatory Screening**: A genetic test for the HLA-B5701 locus *must* be performed prior to starting therapy. Patients testing positive must never be prescribed the drug.
    2.  **Immediate Discontinuation**: If hypersensitivity is suspected clinically, the drug must be stopped immediately.
    3.  **Absolute Contraindication for Rechallenge**: Sensitized individuals must *never* be rechallenged with the drug. Restarting the medication can trigger a rapid, severe, and fatal anaphylactic reaction.

### 2. Other Adverse Effects
*   **Cardiovascular**: Observational studies have associated the drug with an increased risk of [[Myocardial Infarction)|myocardial infarction]]. Therefore, it should be used with caution in patients with existing cardiovascular risk factors.
*   **Metabolic**: It generally lacks the severe mitochondrial toxicities (such as severe lipoatrophy, [[Metabolic Acidosis|lactic acidosis]], or [[Inherited Peripheral Neuropathy\|peripheral neuropathy]]) that are historically associated with older NRTIs like Stavudine and [[Didanosine]].

## Drug Interactions
*   **[[Effects of Alcohol|Ethanol]]**: Co-administration with a large dose of alcohol increases the Abacavir AUC by 41% and prolongs its elimination half-life by 26%. This interaction occurs because both substances compete for hepatic metabolism by the enzyme alcohol dehydrogenase. Total avoidance of alcohol is generally advised during therapy.

## Viral Resistance
*   Resistance develops slowly and typically requires the accumulation of multiple mutations.
*   Key substitutions in the reverse transcriptase gene associated with clinical resistance include **K65R**, **L74V**, **Y115F**, and **M184V**.
*   The **K65R mutation** confers broad cross-resistance to most other NRTIs (like Tenofovir, [[Lamivudine]], and [[Emtricitabine]]), with the notable exception of [[Zidovudine]].

### Mnemonic for Abacavir: **A-B-C**
*   **A** – **A**lcohol interaction (metabolized by alcohol dehydrogenase)
*   **B** – **B*5701** (mandatory HLA-B*5701 genetic screening to prevent hypersensitivity)
*   **C** – **C**arbovir (the active triphosphate metabolite) & **C**ardiovascular risk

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
