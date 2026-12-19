---
status: pending
tags: []
subject: Pharmacology
topic: Antiseptics, Disinfectants And Ectoparasiticides
up: 1364
---

# Lindane

*Please note: The provided sources mention Lindane strictly as an organochlorine pesticide and list its chemical abbreviation Benzene hexachloride (BHC). Detailed pharmacological data (mechanism, specific clinical uses, and toxicity) regarding its role as an ectoparasiticide is not fully detailed in the provided text. The following comprehensive notes supplement the source material with standard medical knowledge to fully cover the topic, which you may want to independently verify.*

#### Overview and Chemistry
*   **Classification:** Lindane is a broad-spectrum organochlorine pesticide. 
*   **Chemical Name:** Gamma-benzene hexachloride (gamma-BHC).
*   **Role:** Historically used as an ectoparasiticide to eradicate external human parasites, though its medical use has heavily declined due to toxicity profiles and the availability of safer alternatives like [[Permethrin]].

#### Mechanism of Action
*   **Target:** Lindane exerts its lethal effects directly on the nervous system of the parasite.
*   **Action:** It penetrates the chitinous exoskeleton of the arthropod and binds to the GABA-gated chloride channels in the neuronal membranes.
*   **Effect:** By blocking these inhibitory [[Gamma-Aminobutyric Acid|GABA]] channels, it prevents chloride influx, leading to uncontrolled neuronal hyperexcitability, spastic paralysis, and subsequent death of the parasite.

> [!warning] Diagram Alert
> visual flowchart of Lindane absorption through parasite exoskeleton and subsequent blockage of GABA-gated chloride channels leading to spastic paralysis

#### Clinical Uses
Despite being relegated to a second-line or alternative agent, it has specific classical indications:
1.  **[[Scabies]]**: Infestation caused by the mite *Sarcoptes scabiei*.
2.  **[[Pediculosis]]**: Lice infestations including *Pediculus humanus capitis* (head lice), *Pediculus humanus corporis* (body lice), and *Phthirus pubis* (pubic/crab lice).

#### Application Guidelines
Proper application is critical to minimize systemic absorption and toxicity.
*   **For Scabies (Lotion/Cream):**
    *   Apply a thin layer over the entire body from the neck down.
    *   Leave on for **8 to 12 hours** (usually overnight).
    *   Wash off thoroughly. *Do not reapply immediately* even if itching persists, as post-scabietic pruritus can last for weeks.
*   **For Pediculosis (Shampoo):**
    *   Apply to dry hair and massage thoroughly.
    *   Leave on for exactly **4 minutes** (prolonged contact increases toxicity risk).
    *   Lather with water and rinse thoroughly. Use a fine-tooth comb to remove dead nits.

#### Adverse Effects and Toxicity
Lindane is highly lipid-soluble and can be absorbed through the human skin, especially if the skin is excoriated, inflamed, or if the drug is left on for too long.
*   **Neurotoxicity (Most severe):** Causes CNS stimulation leading to irritability, dizziness, tremors, and severe generalized [[seizures]].
*   **Hepatotoxicity:** Can cause liver damage upon systemic accumulation.
*   **Local Irritation:** Contact [[Atopic Dermatitis|dermatitis]] and localized pruritus.

#### Contraindications
Due to its high potential for systemic toxicity, Lindane is strictly contraindicated in:
*   **Premature infants and neonates** (due to highly permeable skin and underdeveloped hepatic enzymes).
*   **Children and the elderly** (high risk of neurotoxicity).
*   **Pregnant women and lactating mothers** (crosses placenta and enters breast milk).
*   **Patients with a history of [[epilepsy]]** or seizure disorders.
*   **Patients with severely inflamed or broken skin** (increases systemic absorption).

#### Mnemonic for Lindane Key Facts
**LINDANE**
*   **L** - **Lipid soluble** (highly absorbed systemically)
*   **I** - **Infants** contraindicated (causes severe toxicity)
*   **N** - **Neurotoxic** (watch out for seizures)
*   **D** - **Down from the neck** application for scabies
*   **A** - **Avoid** in broken skin or severe eczema
*   **N** - **Not** for pregnant or lactating women
*   **E** - **Epilepsy** is a strict contraindication 

#### Comparison: Lindane vs. Permethrin

| Feature | Lindane | Permethrin |
| :--- | :--- | :--- |
| **Chemical Class** | Organochlorine | Pyrethroid |
| **Mechanism** | Blocks GABA-gated chloride channels | Delays closure of voltage-gated sodium channels |
| **Efficacy** | Effective but increasing resistance | Highly effective (Current Drug of Choice) |
| **Systemic Absorption** | High (~10%) | Very Low (<2%) |
| **Major Toxicity** | Neurotoxicity (Seizures) | Mild local irritation |
| **Use in Pregnancy/Infants** | Absolutely Contraindicated | Safe to use |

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
