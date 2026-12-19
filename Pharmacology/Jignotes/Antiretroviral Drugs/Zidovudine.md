---
status: pending
tags: []
subject: Pharmacology
topic: Antiretroviral Drugs
up: 1125
---

# Zidovudine

### Zidovudine (AZT, ZDV)

Zidovudine (commonly known as AZT or ZDV) is a synthetic thymidine analogue and the first FDA-approved antiretroviral drug. It belongs to the class of [[Nucleoside reverse transcriptase inhibitors]] (NRTIs) and remains an important agent in the pharmacotherapy of [[HIV  AIDS|HIV infection]] and the prevention of mother-to-child transmission. 

> [!warning] Diagram Alert
> mechanism of action of Zidovudine showing sequential phosphorylation to the triphosphate form, competitive inhibition of viral reverse transcriptase, and subsequent premature DNA chain termination

#### Mechanism of Action
*   **Intracellular Activation**: As a prodrug, zidovudine diffuses into the host cell where it relies on host cellular enzymes (such as thymidine kinase) to be sequentially phosphorylated into its active anabolite, zidovudine 5′-triphosphate.
*   **Target Enzyme Inhibition**: The active triphosphate form acts as a competitive inhibitor of the viral reverse transcriptase (an RNA-dependent DNA polymerase).
*   **Chain Termination**: Because zidovudine 5′-triphosphate lacks a 3′-hydroxyl group, its incorporation into the nascent proviral DNA prevents the formation of 3′-5′-phosphodiester bonds, leading to premature chain termination and halting viral replication.
*   **Host Enzyme Interaction**: While it weakly inhibits cellular DNA polymerase alpha, it is a potent inhibitor of mitochondrial DNA polymerase gamma, a factor chiefly responsible for its cellular toxicity.
*   **Eradication Limitations**: Zidovudine successfully prevents the infection of newly susceptible cells but cannot eradicate integrated proviral DNA from cells that are already infected.

#### Antimicrobial Spectrum and Resistance
*   **Spectrum**: Potent activity against a broad spectrum of retroviruses, including HIV-1, HIV-2, and human T-cell lymphotrophic virus (HTLV I and HTLV II). It is notably more active in activated lymphocytes than resting ones due to the S-phase specificity of the phosphorylating enzyme thymidine kinase.
*   **Resistance Mechanism**: Clinical resistance occurs via specific point mutations in the [[reverse transcriptase]] gene, primarily at codons 41, 44, 67, 70, 210, 215, and 219. 
*   **Cross-Resistance**: These mutations are termed thymidine analogue mutations (TAMs) because they confer cross-resistance to other thymidine analogues (e.g., stavudine). 
*   *Clinical Pearl*: The acquisition of the **M184V substitution** (typically induced by therapy with [[lamivudine]] or [[emtricitabine]]) significantly restores viral sensitivity to zidovudine in resistant strains. 

#### Pharmacokinetics (ADME)
| Parameter | Characteristic Details |
| :--- | :--- |
| **Absorption** | Rapidly absorbed from the gastrointestinal tract, reaching peak plasma concentrations within 1 hour. Oral bioavailability is approximately 65%. |
| **Distribution** | Widely distributed throughout the body. Unlike many other drugs, it effectively crosses the [[Blood-Brain Barrier\|blood-brain barrier]] and is detectable in [[cerebrospinal fluid]], [[Breast milk is ideal & only food for infants till 6 months of age\|breast milk]], semen, and fetal tissue. |
| **Metabolism** | Rapidly cleared through hepatic glucuronidation with a short plasma half-life of ~1 hour. |
| **Excretion** | Predominantly renal; 15–20% of the drug is excreted unchanged in the urine along with its glucuronidated metabolite. |
| **Pregnancy** | Pharmacokinetic profile is not altered significantly during pregnancy; [[fetal circulation]] concentrations approach maternal levels, making it highly effective for fetal protection. |

#### Therapeutic Uses and Dosage
*   **Treatment of HIV**: FDA-approved for the management of HIV infection in adults and children. It must be used in combination with at least two other antiretroviral drugs to prevent rapid resistance.
*   **Perinatal Prophylaxis**: A core agent for preventing mother-to-child transmission of HIV.
*   **Postexposure Prophylaxis**: Previously recommended for exposed healthcare workers, though its use for this indication has declined due to toxicities relative to newer alternatives.
*   **Dosage**: 
    *   *Adults*: 300 mg twice daily (BD).
    *   *Children*: 180 mg/m2 (maximum 200 mg) every 8 hours.

#### Adverse Effects
Most toxicities are closely linked to the inhibition of mitochondrial DNA polymerase gamma in select tissues.
*   **Hematological Toxicity**: Dose-related bone marrow suppression leading to severe [[Definition and Classification of Anemia|anemia]] and [[neutropenia]]. Erythrocytic macrocytosis occurs in about 90% of patients, though it does not always progress to symptomatic anemia.
*   **Muscular Toxicity**: Long-term use can precipitate skeletal myopathy associated with the depletion of [[mitochondrial DNA]].
*   **Hepatic/Metabolic Toxicity**: Rare but potentially fatal [[Alcohol Toxicity|hepatotoxicity]] characterized by [[Metabolic Acidosis|lactic acidosis]] and hepatomegaly with steatosis. 
*   **General/Initial Symptoms**: Fatigue, malaise, myalgia, nausea, anorexia, headache, and insomnia are extremely common upon initiation but frequently resolve within a few weeks.
*   **Dermatological**: Chronic administration is associated with nail hyperpigmentation.

> **Mnemonic for Zidovudine (AZT) Side Effects:**
> **A** - **A**nemia (Macrocytic) / **A**norexia
> **Z** - **Z**zz (Insomnia and severe fatigue)
> **T** - **T**oxicity to mitochondria (Myopathy, Lactic acidosis, Steatosis)

#### Drug Interactions
Zidovudine metabolism and clearance can be markedly affected by concomitant medication use:
*   **[[Paracetamol]] (Acetaminophen)**: Increases zidovudine toxicity, likely by competing for the hepatic glucuronidation pathway.
*   **Azole antifungals**: Can inhibit the metabolism of zidovudine, thereby elevating plasma levels.
*   **Stavudine**: Exhibits direct mutual antagonism with zidovudine as both are thymidine analogues competing for the same intracellular phosphorylation activation pathways; they should not be co-administered.
*   **Probenecid & Myelosuppressants**: Administration with probenecid or other nephrotoxic and myelosuppressive agents enhances the systemic toxicity of zidovudine.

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
