---
status: pending
tags: []
subject: Pharmacology
topic: Antimicrobials
up: 907
---
# Sulfones

Sulfones are a class of synthetic antimicrobial agents that are structurally and mechanistically related to [[sulfonamides]]. The most prominent and widely used drug in this class is **[[Dapsone]]** (diaminodiphenyl sulfone or DDS), which serves as the prototype.

#### Mechanism of Action
Sulfones share their mechanism of action with sulfonamides. 
*   They act as competitive inhibitors of the bacterial enzyme **dihydropteroate synthase**.
*   By mimicking **para-aminobenzoic acid (PABA)**, they prevent its incorporation into dihydropteroic acid, which is the immediate precursor for the *de novo* synthesis of **[[Folic Acid|folic acid]]**.
*   This deprives the susceptible microorganisms of essential [[Folate|folate]] coenzymes needed for [[DNA Replication\|DNA synthesis]] and cellular replication, leading to a bacteriostatic effect.

#### Pharmacokinetics (ADME)
*   **Absorption**: Dapsone is well absorbed after oral administration, with a high bioavailability of approximately 93%.
*   **Distribution**: It is widely distributed throughout body tissues and fluids and is highly bound to plasma proteins (approx. 73%).
*   **Metabolism**: Dapsone undergoes extensive hepatic metabolism via two primary pathways:
    1.  **Acetylation**: It undergoes reversible metabolism to a monoacetyl metabolite catalyzed by the enzyme **N-acetyltransferase 2 (NAT2)**.
    2.  **N-hydroxylation**: Mediated by [[cytochrome P450]] enzymes (such as CYP3A4 and CYP2C9), leading to the formation of a toxic hydroxylamine metabolite.
*   **Excretion**: The drug and its metabolites are primarily eliminated in the urine. 

#### Therapeutic Uses
Dapsone is primarily utilized for its antimicrobial properties against specific bacteria and protozoa:
*   **[[Leprosy]] (Hansen's Disease)**: Dapsone is a cornerstone drug in the standard **[[multidrug therapy]]** (MDT) regimens for leprosy caused by *[[Mycobacterium leprae]]*. It is typically combined with **[[Rifampicin]]** and **[[Clofazimine]]** to prevent the emergence of resistance.
*   **Pneumocystis jirovecii pneumonia (PJP)**: Used in combination with [[Trimethoprim]] for the prophylaxis and treatment of PJP, particularly in [[HIV  AIDS|HIV/AIDS]] patients or in individuals who are intolerant to the first-line agent, [[cotrimoxazole]].
*   **[[Malaria]]**: It acts as an antifolate antimalarial drug and can be used in combination with other agents (like [[Pyrimethamine]]) against *[[Plasmodium]]* species.

#### Adverse Effects
Dapsone toxicity is primarily driven by its N-hydroxylated metabolites, leading to significant hematological issues:
*   **[[Auto-immune hemolytic anemia\|Hemolytic Anemia]]**: This is the most common and significant adverse effect. It occurs at therapeutic doses and is extremely severe in patients with an underlying **[[Glucose-6-phosphate dehydrogenase deficiency]] (G6PD deficiency)**.
*   **[[Methemoglobinemia|Methemoglobinemia]]**: The toxic metabolites oxidize hemoglobin, which can manifest clinically as cyanosis and shortness of breath.
*   **Sulfone Syndrome**: A potentially fatal hypersensitivity reaction characterized by fever, malaise, exfoliative dermatitis, jaundice, lymphadenopathy, and anemia. 
*   **Other Effects**: Nausea, vomiting, headache, and skin rashes.

#### Pharmacogenetics and Contraindications
The clinical use of Dapsone is heavily influenced by patient genetics:
*   **G6PD Deficiency**: Dapsone is absolutely contraindicated in patients with this enzyme deficiency due to the risk of massive and life-threatening hemolysis. 
    *   *Mnemonic for drugs causing hemolysis in G6PD deficiency*: **Dr. MANISH**
        *   **D**apsone
        *   **A**ntimalarials (Primaquine, Chloroquine, Quinine)
        *   **N**itrofurantoin / **N**alidixic acid
        *   **I**soniazid
        *   **S**ulfonamides
        *   **M**ethylene blue
*   **NAT2 Polymorphism**: The acetylation of Dapsone is subject to genetic polymorphism. Individuals classified as **slow acetylators** (due to NAT2 gene variants) may have altered drug clearance, though the clinical impact is more directly tied to the oxidative pathway that causes hematological toxicity.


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
