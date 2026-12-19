---
status: pending
tags: []
subject: Pharmacology
topic: Sulfonamides, Cotrimoxazole And Quinolone
up: 919
---

# Sulfadoxine

### Overview and Classification

Sulfadoxine is a long-acting antimicrobial and antiprotozoal agent belonging to the [[Sulfonamides]] class. It functions primarily as an antifolate drug and is most notably utilized in the treatment of parasitic infections, particularly [[malaria]]. Due to the widespread emergence of antimicrobial resistance, it is rarely used as a monotherapy and is instead formulated in fixed-dose combinations.

### Mechanism of Action

As a structural congener of para-aminobenzoic acid (PABA), sulfadoxine acts as a competitive inhibitor of the bacterial and protozoal enzyme dihydropteroate synthase.
*   This enzyme is responsible for incorporating PABA into dihydropteroic acid, which is the immediate precursor of [[Folic Acid|folic acid]].
*   Sensitive microorganisms are those that must synthesize their own folic acid *de novo* for purine and pyrimidine synthesis (DNA and RNA replication). Mammalian cells are unaffected because they utilize preformed dietary folate.
*   **Synergism:** Sulfadoxine is almost exclusively administered with [[pyrimethamine]], a drug that competitively inhibits the downstream enzyme dihydrofolate reductase. This combination produces a sequential, synergistic blockade of the folate synthesis pathway, exerting a cidal effect on the pathogen.

> [!warning] Diagram Alert
> Flowchart illustrating the folate synthesis pathway, highlighting the sequential inhibition by Sulfadoxine at dihydropteroate synthase and Pyrimethamine at dihydrofolate reductase

### Pharmacological Actions in Malaria

Sulfadoxine exhibits strict stage-selectivity in the lifecycle of the [[Plasmodium]] parasite. It acts as a blood schizonticide.

| Malarial Developmental Stage | Susceptibility to Sulfadoxine |
| :--- | :--- |
| Sporozoites | No activity (-) |
| Primary Liver Stages | No activity (-) |
| Latent Hepatic Stages (Hypnozoites) | No activity (-) |
| Asexual Blood Stages | Clinically important activity (+) |
| Gametocytes | No activity (-) |

*Note: Data derived from stage susceptibility of malarial parasites to antifolates.*

### Therapeutic Uses

*   **Treatment of Malaria:** Formulated as Sulfadoxine-Pyrimethamine (SP), it is used for the treatment of uncomplicated malaria. To combat drug-resistant [[Malaria\|Plasmodium falciparum]], SP is currently recommended as a partner drug in Artemisinin-based combination therapy ([[ACT regimens for Uncomplicated Falciparum Malaria|ACT]]), specifically as the fixed-dose combination Artesunate-SP. 
*   **[[Toxoplasmosis]]:** The combination of sulfadoxine and pyrimethamine is also utilized for the treatment of tissue infections caused by [[Toxoplasma gondii]].

### Adverse Effects

Since sulfadoxine is a sulfonamide, it carries the risk of classic sulfa-related toxicities. 

**Mnemonic to remember Sulfonamide toxicities: SULFA**
*   **S**tevens-Johnson syndrome: Severe hypersensitivity reactions including toxic epidermal necrolysis and maculopapular rashes.
*   **U**rine precipitation: Can cause crystalluria leading to acute renal failure.
*   **L**eukopenia: Bone marrow depression, agranulocytosis, and aplastic anemia.
*   **F**etal [[Pre-Hepatic Jaundice|kernicterus]]: Sulfonamides displace bilirubin from plasma albumin; contraindicated in neonates and late pregnancy due to the risk of bilirubin crossing the blood-brain barrier.
*   **A**nemia: Specifically, it can precipitate acute hemolytic anemia in patients with underlying G-6-PD deficiency.

### Drug Resistance

Resistance to sulfadoxine in *Plasmodium* species and bacteria develops rapidly when the drug is used alone. 
*   The primary mechanism of resistance involves genetic point mutations in the gene encoding dihydropteroate synthase, which decreases the affinity of the enzyme for the drug. 
*   Other mechanisms include decreased cellular permeability to the drug, active drug efflux, or the pathogen developing an alternative metabolic pathway to bypass the blockade.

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
