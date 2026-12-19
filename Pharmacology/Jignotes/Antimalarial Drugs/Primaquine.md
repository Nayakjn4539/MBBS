---
status: pending
tags: []
subject: Pharmacology
topic: Antimalarial Drugs
up: 1172
---

# Primaquine

Primaquine is the prototype drug belonging to the 8-aminoquinolines class of antimalarial agents. It is unique among antimalarials for its specific activity against the latent liver stages and sexual blood stages of the malaria parasite.

#### Mechanism of Action and Antimalarial Spectrum
While the exact molecular mechanism of action of 8-aminoquinolines has not been completely elucidated, its antimalarial spectrum is well established:
*   **Tissue Schizonticide:** It acts specifically against the primary and latent hepatic stages of *Plasmodium* species, effectively eradicating the hypnozoites of *[[Malaria|Plasmodium vivax]]* and *Plasmodium ovale*. 
*   **Gametocytocidal Action:** It possesses potent gametocidal activity against *Plasmodium falciparum* and other *Plasmodium* species, rendering the patient non-infectious to mosquitoes.
*   **Lack of Erythrocytic Activity:** It is completely inactive against the asexual blood-stage parasites. Therefore, it is never used as a monotherapy for the treatment of an acute malarial episode.

> [!warning] Diagram Alert
> Plasmodium life cycle illustrating the sites of action of various antimalarial drugs, specifically highlighting Primaquine's action on the hepatic hypnozoites and circulating gametocytes in the bloodstream

#### Pharmacokinetics (ADME)
*   **Absorption:** Oral absorption from the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] approaches 100%.
*   **Distribution:** Peak plasma concentrations are reached within 3 hours. 
*   **Metabolism:** It is rapidly and extensively metabolized in the liver, meaning only a small fraction is excreted as the parent drug. Primaquine acts as an inducer of the CYP1A2 enzyme. The major generated metabolite is carboxyprimaquine, which is pharmacologically inactive.
*   **Excretion:** It has a relatively short and variable elimination half-life averaging 7 hours.

#### Therapeutic Indications and Dosages

| Indication | Regimen & Clinical Notes |
| :--- | :--- |
| **Radical Cure / Terminal Prophylaxis** | Eradicates hypnozoites to prevent relapses in *P. vivax* and *P. ovale* malaria. Always given alongside a blood schizonticide like [[chloroquine]] to eliminate erythrocytic stages and prevent resistance.<br><br>**Dose:** 15 mg/day (0.25 mg/kg/day) for 14 days. |
| **Transmission Blocking Therapy** | Used to kill circulating gametocytes in *P. falciparum* malaria to cut down transmission to the mosquito.<br><br>**Dose:** Single dose of 0.25 mg/kg (15 mg) given concurrently with artemisinin-based combination therapy (ACT). *Note: Historically, a 45 mg single dose was used in India*. |
| **Opportunistic Infections** | Used as an alternative, second-line therapy in combination with [[clindamycin]] for the treatment of *Pneumocystis jirovecii pneumonia* (PCP) in patients with [[AIDS]]. |

#### Adverse Effects
*   **Gastrointestinal:** Mild-to-moderate abdominal distress, nausea, and vomiting are common. Taking the medication with food significantly alleviates these symptoms.
*   **Hematological Toxicity (Severe):** The most dangerous adverse effect is acute hemolysis leading to severe hemolytic anemia in patients with [[glucose-6-phosphate dehydrogenase deficiency]] (G6PD deficiency). 
*   **Other Blood Disorders:** Can cause [[methemoglobinemia]] (manifesting as cyanosis), mild anemia, and leukocytosis.
*   **Rare Effects:** Overdosage can lead to granulocytopenia, [[agranulocytosis]], hypertension, and [[cardiac arrhythmias]].

#### Contraindications and Precautions
*   **G6PD Screening:** It is mandatory to rule out G6PD deficiency prior to initiating the 14-day radical cure regimen to prevent life-threatening hemolytic crises.
*   **Pregnancy:** Absolutely contraindicated in pregnant women. The developing fetus is inherently G6PD deficient, and placental transfer of the drug poses a severe risk of fatal fetal hemolysis.
*   **Drug Interactions:** Should be used cautiously with other oxidative drugs that induce methemoglobinemia or hemolysis, such as [[dapsone]] and chloroquine.

#### Mnemonic for Primaquine
**PRIMA**
*   **P** - Kills **P**rimary and latent hepatic forms (hypnozoites)
*   **R** - **R**adical cure of *P. vivax* and *P. ovale*
*   **I** - **I**ntestinal distress (nausea/abdominal pain)
*   **M** - **M**ethemoglobinemia / **M**osquito transmission blocked (gametocytes killed)
*   **A** - **A**nemia (Severe hemolytic anemia in G6PD deficiency)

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
