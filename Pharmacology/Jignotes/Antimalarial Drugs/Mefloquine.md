---
status: pending
tags: []
subject: Pharmacology
topic: Antimalarial Drugs
up: 1168
---

# Mefloquine

Mefloquine is a 4-methanolquinoline derivative structurally related to [[quinine]]. It acts as a highly effective, fast-acting blood schizonticide against multiple species of the malarial parasite but lacks activity against hepatic stages or gametocytes. 

#### Mechanism of Action
The exact mechanism of Mefloquine is not completely elucidated, but it shares characteristics with [[chloroquine]] and quinine.
*   **Primary Target:** It acts as a blood schizonticide, killing the asexual intraerythrocytic stages of the parasite. 
*   **Pathogenesis of toxicity to parasite:** It associates with intraerythrocytic hemozoin. Morphological changes resemble those induced by chloroquine, suggesting it interferes with heme sequestration and promotes oxidative damage to parasitic membranes.
*   **Site of Action:** Recent evidence suggests its primary site of action resides in the parasitic cytosol rather than the acidic digestive vacuole. 
*   **Negative Actions:** It does *not* possess gametocidal activity and does *not* eradicate hypnozoites (latent liver stages of *P. vivax* and *P. ovale*). 

#### Spectrum of Activity & Resistance
*   **Spectrum:** It is highly effective against [[Malaria|Plasmodium falciparum]] and Plasmodium vivax, including multidrug-resistant and chloroquine-resistant strains. 
*   **Resistance Mechanism:** Resistance to Mefloquine has emerged prominently in Southeast Asia (borders of Thailand, Cambodia, and Myanmar). 
    *   Resistance is primarily mediated by an increased copy number of the **pfmdr1 gene**, which leads to enhanced translation of the PfMDR1 transporter and increased solute import/efflux dynamics.
    *   Resistance to Mefloquine confers cross-resistance to quinine and halofantrine.

#### Pharmacokinetics (ADME)
| Parameter | Characteristic Details |
| :--- | :--- |
| **Administration** | Given **orally** only. Parenteral preparations are avoided because they cause severe local tissue reactions and irritation. |
| **Absorption** | Rapid but highly variable. It undergoes extensive [[enterohepatic circulation]] and enterogastric circulation. Peak plasma concentration is reached in ~17 hours (biphasic rise). |
| **Distribution** | Highly bound to [[plasma proteins]] (~98%). It concentrates heavily in the liver, lungs, and intestines, and efficiently crosses the [[Blood-Brain Barrier\|blood-brain barrier]]. |
| **Metabolism** | Extensively metabolized in the liver, predominantly by **CYP3A4**. |
| **Excretion** | Predominantly eliminated via the biliary route into the feces. Only ~10% is excreted unchanged in the urine. |
| **Half-life ($t_{1/2}$)** | Unusually long elimination half-life of **13 to 24 days** (2-3 weeks). This slow elimination unfortunately fosters the emergence of drug-resistant parasite strains. |

#### Therapeutic Uses & Dosages
Mefloquine should be reserved for suspected or known chloroquine-resistant infections.
*   **Chemoprophylaxis:** Especially useful for travelers to areas with chloroquine-resistant *P. falciparum*. 
    *   *Dose:* 250 mg once weekly. 
    *   *Schedule:* Initiated 1 to 2 weeks prior to travel (to assess tolerance/side effects), continued weekly during the stay, and for 4 weeks after leaving the endemic area.
*   **Treatment of Uncomplicated Malaria:** 
    *   It is no longer considered a first-line monotherapy. To prevent resistance, it is typically combined with an artemisinin derivative as an Artemisinin-based combination therapy (e.g., Artesunate-mefloquine).
    *   *Dose:* 1250 mg total salt dose (typically 750 mg initially, followed by 500 mg given 6–12 hours later to minimize GI distress). 
    *   For *P. vivax* infections, a subsequent course of [[primaquine]] is required to achieve a radical cure and eradicate hypnozoites.

> [!warning] Diagram Alert
> A flowchart mapping the life cycle of the Plasmodium parasite, explicitly highlighting the erythrocytic phase as the sole target of Mefloquine, while showing the lack of effect on the pre-erythrocytic phase and gametocytes

#### Adverse Effects
Mefloquine has a high adverse effect potential, particularly concerning the central nervous system.
*   **Neuropsychiatric Effects (FDA Black-Box Warning):** Can cause severe, sometimes permanent neurological and psychiatric toxicity. 
    *   *Common:* Vivid dreams, dysphoria, anxiety, dizziness, insomnia, and disturbed sense of balance.
    *   *Severe (up to 0.5% in treatment doses):* Seizures, acute psychosis, confusion, disabling [[vertigo]], and hallucinations. 
*   **Gastrointestinal:** Nausea, vomiting, abdominal pain, and diarrhea. (Splitting the treatment dose helps improve tolerance).
*   **Cardiovascular:** Sinus bradycardia and QT prolongation.
*   **Rare Effects:** Hemolysis, agranulocytosis, and transient cutaneous toxicity.

#### Contraindications & Precautions
*   **Psychiatric & Neurological History:** Strictly contraindicated in patients with a history of [[seizures]], major depression, [[bipolar disorder]], or other severe neuropsychiatric conditions.
*   **Cardiac Conduction Defects:** Contraindicated in patients with known arrhythmias or prolonged QT intervals. 
*   **Occupational Hazards:** Should not be used by individuals requiring fine coordination or high cognitive function (e.g., airline pilots, heavy machinery operators).
*   **Pregnancy:** It is teratogenic at high doses in rodents. It should be **avoided in the first trimester** of pregnancy unless absolutely essential. Women are advised to use reliable contraception and avoid pregnancy for 3 months after discontinuing the drug due to its exceptionally long half-life.

#### Drug Interactions
*   **Halofantrine, Quinine, and Pharmacology/Jignotes/Cvs-Antiarrythmic Drugs/Quinidine:** Co-administration with these agents causes severe QTc prolongation and can result in fatal [[cardiac arrest]]. These drugs should *not* be administered within 12 hours of a Mefloquine dose.
*   **CYP3A4 inhibitors/inducers:** [[Ketoconazole]] (inhibitor) can increase mefloquine toxicity, whereas [[Rifampin]] (inducer) increases its clearance. 

> **Mnemonic for Mefloquine Side Effects & Features:**
> **M E F L O**
> **M** - **M**ental issues (FDA Black Box: psychosis, vivid dreams, anxiety)
> **E** - **E**CG changes (bradycardia, prolonged QT)
> **F** - **F**ood and Feces (Enterohepatic circulation & biliary excretion)
> **L** - **L**ong half-life (13-24 days)
> **O** - **O**ral administration only (IV causes severe local necrosis)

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
