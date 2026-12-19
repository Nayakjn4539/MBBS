---
status: pending
tags: []
subject: Pharmacology
topic: Antimalarial Drugs
up: 1174
---

# Sulfamethopyrazine

### Sulfamethopyrazine in Antimalarial Therapy

**Sulfamethopyrazine** is a long-acting sulfonamide antibiotic. In the context of [[malaria]] treatment, it is utilized almost exclusively in a synergistic fixed-dose combination with **[[pyrimethamine]]** to enhance its antimalarial efficacy against the erythrocyte stage of the parasite.

> [!warning] Diagram Alert
> Folate synthesis pathway in the Plasmodium parasite showing sequential enzymatic blockade by sulfonamides and pyrimethamine

#### Mechanism of Action
The combination of sulfamethopyrazine and pyrimethamine provides a sequential, synergistic blockade of the folate synthesis pathway, which is essential for the survival and replication of the Plasmodium parasite:

*   **Sulfamethopyrazine**: Acts as a competitive **dihydropteroate synthase inhibitor**. Because its chemical structure closely resembles **para-aminobenzoic acid** (PABA), it competitively inhibits the incorporation of PABA with pteridine residue into dihydropteroate, thereby halting the synthesis of dihydrofolic acid.
*   **Pyrimethamine**: Acts as a **tetrahydrofolate reductase inhibitor**, blocking the subsequent conversion of dihydrofolic acid to the active tetrahydrofolic acid.

#### Formulations and Dosing
This combination is highly effective as a single-dose therapy to clear the blood stages of susceptible parasites.

| Drug Component | Drug Class | Strength per Tablet |
| :--- | :--- | :--- |
| **Sulfamethopyrazine** | Long-acting sulfonamide | 500 mg |
| **Pyrimethamine** | Tetrahydrofolate reductase inhibitor | 25 mg |

*   **Standard Adult Dose:** Administered as a **single dose of three tablets** simultaneously. This yields a total single dose of 1500 mg sulfamethopyrazine and 75 mg pyrimethamine. 

#### Therapeutic Uses
*   **Plasmodium falciparum malaria**: Highly useful in clinical settings for treating chloroquine-resistant P. falciparum malaria, specifically targeting the erythrocyte stage of the parasite.
*   **[[Toxoplasmosis]]**: This specific combination is also clinically indicated for the treatment of infections caused by *[[Toxoplasma gondii]]*.
*   *Note on inefficacy:* It is **not effective** against **Plasmodium vivax malaria**.

#### Adverse Effects
The adverse effect profile of this combination is primarily driven by the sulfonamide moiety. 
*   **Severe Dermatological Reactions:** Exfoliative dermatitis and [[Stevens-Johnson syndrome]] are the most dreaded and life-threatening complications.
*   **Allergic Reactions:** Hypersensitivity reactions can occur in susceptible populations.

**Mnemonic for Sulfamethopyrazine/Pyrimethamine characteristics:**
**"SULFAS"**
*   **S**tevens-Johnson syndrome (major adverse effect)
*   **U**nusable in Plasmodium vivax malaria
*   **L**ong-acting sulfonamide combination
*   **F**olate synthesis sequential blockade 
*   **A**llergic reactions (contraindicated in sulfa allergy)
*   **S**kin reactions (Exfoliative dermatitis)

#### Contraindications
*   Strictly contraindicated in individuals with a known hypersensitivity or allergy to **[[sulfonamides]]**.

#### Resistance
Resistance to this synergistic combination has emerged over time in clinical settings. 
*   **Mechanism of Resistance:** Driven primarily by specific point mutations in the **dihydropteroate synthase gene** of the malaria parasite, which reduces the binding affinity of the sulfonamide to the target enzyme.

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
