---
status: pending
tags: []
subject: Pharmacology
topic: Antimalarial Drugs
up: 1181
---

# Atovaquone

Atovaquone is a synthetic naphthoquinone derivative with potent antimalarial and antiprotozoal properties. It functions as a rapidly acting erythrocytic schizontocide and is also highly active against the pre-erythrocytic (hepatic) stages of [[Malaria|Plasmodium falciparum]] and other plasmodial species. 

#### Mechanism of Action
Atovaquone exhibits selective toxicity against parasitic organisms by disrupting their energy production and essential biosynthetic pathways:
*   **Target Site:** It is a highly lipophilic analogue of [[ubiquinone]] (also known as [[coenzyme Q]]). It competitively binds to the Qo site of the cytochrome bc1 complex located on the [[ATP Synthase|inner mitochondrial membrane]] of the parasite.
*   **Electron Transport Disruption:** Binding to this complex completely inhibits the mitochondrial electron transport chain, leading to the collapse of the mitochondrial membrane potential and preventing the regeneration of ubiquinone.
*   **Pyrimidine Starvation:** Oxidized ubiquinone is the essential electron acceptor for the enzyme dihydroorotate dehydrogenase. Inhibition of this enzyme directly blocks pyrimidine biosynthesis, depriving the parasite of the nucleic acids necessary for replication and survival.
*   **Selective Toxicity:** The drug selectively affects parasites over the human host due to specific structural differences in the amino-terminal regions of the plasmodial and human cytochrome b.

> [!warning] Diagram Alert
> Flowchart illustrating the mechanism of action of atovaquone, depicting the blockade of the cytochrome bc1 complex, the resulting depletion of ubiquinone, and the downstream inhibition of dihydroorotate dehydrogenase leading to stalled pyrimidine biosynthesis

#### Mechanism of Resistance
When used as monotherapy, parasites rapidly develop resistance to atovaquone. 
*   Resistance is primarily mediated by specific point mutations in the gene encoding the mitochondrial cytochrome b subunit. 
*   To prevent the emergence of resistant strains and to potentiate its antimalarial action, atovaquone is almost always co-formulated with [[proguanil]] (marketed as Malarone).

#### Clinical Indications
Atovaquone has a broad spectrum of antiprotozoal activity and is indicated for the following conditions:

| Indication | Drug Regimen & Clinical Context |
| :--- | :--- |
| **Uncomplicated falciparum malaria** | The fixed-dose combination of atovaquone and proguanil is used as a 3-day treatment for acute attacks of chloroquine-resistant Plasmodium falciparum and [[Malaria\|Plasmodium vivax]]. Adult treatment dose is typically 1 gram of atovaquone combined with 400 mg of proguanil daily for 3 days. |
| **Malaria chemoprophylaxis** | Used effectively as a suppressive prophylactic agent by nonimmune travelers visiting areas with multidrug-resistant malaria. Administration typically begins 1-2 days prior to travel, continues daily during exposure, and is taken for 7 days post-travel. |
| **Pneumocystis jirovecii pneumonia (PCP)** | Serves as a second-line therapeutic and prophylactic alternative to [[cotrimoxazole]] for [[AIDS#Opportunistic Infections\|opportunistic infections]] in immunocompromised hosts (e.g., [[AIDS]] patients). |
| **[[Toxoplasmosis]]** | Effective as an alternative therapy for infections caused by [[Toxoplasma gondii]]. |
| **[[Babesiosis]]** | The combination of atovaquone and [[azithromycin]] is the drug of choice for treating [[Babesia]] infections. |

#### Pharmacokinetics
The pharmacokinetic profile of atovaquone is notable for its poor aqueous solubility and long biological half-life:

*   **Absorption:** Atovaquone is poorly absorbed from the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] when fasting. However, its oral bioavailability is significantly enhanced (by up to 3-fold) when the medication is administered with a high-fat meal.
*   **Distribution:** The drug is heavily protein-bound in the blood, with >99% bound to [[plasma proteins]]. 
*   **Metabolism & Excretion:** It undergoes minimal hepatic metabolism and is subjected to extensive [[enterohepatic circulation]]. It is primarily cleared via biliary excretion and eliminated unchanged in the feces, with negligible urinary excretion (<1%).
*   **Half-life:** The elimination half-life is prolonged, typically ranging from 31 to 85 hours in adults, contributing to its sustained efficacy.

#### Adverse Effects and Contraindications
Atovaquone is generally well-tolerated, but the following adverse effects and contraindications should be noted:
*   **Gastrointestinal:** Abdominal pain, nausea, vomiting, and [[Epidemiology & control of acute diarrheal disease|diarrhea]] are the most common side effects. 
*   **Systemic/Neurological:** Headache, dizziness, drug fever, and allergic skin rashes can occur.
*   **Contraindications:** Its use is contraindicated during pregnancy and in women who are breastfeeding infants weighing less than 5 kg. When co-formulated with proguanil, it is contraindicated in patients with severe renal impairment (e.g., creatinine clearance < 30 mL/min).

#### Mnemonic for Atovaquone Uses
Remember the acronym **"PABST"** for the major organisms Atovaquone covers:
*   **P** - Plasmodium falciparum / Plasmodium vivax (Malaria)
*   **A** - Azithromycin combination for...
*   **B** - Babesiosis
*   **S** - Schizontocidal action (fast-acting erythrocytic schizontocide)
*   **T** - Toxoplasma gondii & [[HIV  AIDS|Pneumocystis jirovecii]] (formerly *P. carinii*, affecting the T-cell depleted/AIDS population).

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
