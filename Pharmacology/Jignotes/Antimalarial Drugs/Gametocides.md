---
status: pending
tags: []
subject: Pharmacology
topic: Antimalarial Drugs
up: 1162
---


# Gametocides (Antimalarial Drugs)

Gametocides are a specific class of antimalarial drugs designed to destroy the sexual erythrocytic forms of the malaria parasite (gametocytes) in the human bloodstream. 

### Core Objectives of Gametocidal Therapy
* **Block Transmission:** By destroying gametocytes, these drugs prevent the transmission of the [[Plasmodium]] parasite from the human host to the female *Anopheles* mosquito vector.
* **Reduce Human Reservoir:** They act as a public health tool to diminish the human reservoir of the disease, thereby controlling the spread of [[malaria]] in endemic regions.
* **Adjunct Therapy:** Because most standard treatments for an acute episode of falciparum malaria effectively clear asexual blood stages but allow gametocytes to persist, gametocides are required to halt onward transmission.

> [!warning] Diagram Alert
> Flowchart illustrating the malaria life cycle, specifically highlighting the transition from merozoites to gametocytes in the human bloodstream, and the subsequent uptake by the Anopheles mosquito, with a clear "X" marking where gametocidal drugs interrupt the cycle.

---

### Classification of Antimalarial Drugs by Gametocidal Activity

Antimalarial drugs exhibit considerable stage selectivity. Not all drugs used for clinical cure have gametocidal properties.

| Drug / Drug Class | Activity Against Gametocytes | Notes |
| :--- | :--- | :--- |
| **8-Aminoquinolines** ([[Primaquine]], [[Tafenoquine]]) | **High (+)** | The only highly effective gametocides that kill mature gametocytes of all *Plasmodium* species. |
| **Artemisinins** | **Moderate (+)** | Reduce gametocyte carriage but do not kill all gametes; must be paired with a dedicated gametocide for complete transmission blockade. |
| **[[Proguanil]]** | **Low to Moderate (+/-)** | Has some ability to destroy gametocytes and prevent transmission. |
| **[[Chloroquine]]** | **Low to Moderate (+/-)** | Partial activity; ineffective against mature *P. falciparum* gametocytes. |
| **[[Quinine]] / [[Pharmacology/Jignotes/Cvs-Antiarrythmic Drugs/Quinidine\|Quinidine]]** | **Low to Moderate (+/-)** | Weak gametocidal activity. |
| **[[Mefloquine]]** | **None (-)** | Strictly a blood schizonticide; lacks gametocidal activity. |
| **[[Sulfadoxine]] / [[Antibacterials that Cause misreading of m-RNA\|Tetracycline]]** | **None (-)** | Inactive against gametocytes. |

---

### Key Gametocidal Drugs

#### 1. Primaquine
Primaquine is the prototype 8-aminoquinoline and the most clinically important gametocide in widespread use. 
* **Mechanism of Action:** While its exact mechanism is not fully elucidated, it acts strongly against both the primary/latent hepatic stages (hypnozoites) and the sexual erythrocytic stages (gametocytes) of all *Plasmodium* species.
* **Clinical Application for Transmission Blockade:** 
  * Mostly used as a single dose alongside an Artemisinin-based combination therapy (ACT) or Chloroquine to kill *P. falciparum* gametes.
  * **Dosage:** Historically, a single 45 mg (0.75 mg/kg) dose was used. However, recent [[World Health Organization#World Health Organization|World Health Organization]] (WHO) guidelines advise a lower **15 mg (0.25 mg/kg) single dose** to reduce transmission safely without requiring prior [[Glucose-6-Phosphate dehydrogenase Deficiency|G6PD deficiency]] testing.
  * In the 14-day regimen used for the radical cure of Plasmodium vivax and Plasmodium ovale, it simultaneously eliminates the hypnozoites and the circulating *P. vivax* gametocytes.
* **Adverse Effects & Contraindications:**
  * **Hemolysis/[[Methemoglobinemia|Methemoglobinemia]]:** Can cause severe acute hemolytic anemia in patients with G6PD deficiency. 
  * **Contraindications:** Avoid in pregnancy (the fetus is relatively G6PD deficient) and in patients with known severe G6PD deficiency.

#### 2. Tafenoquine
A newer, long-acting 8-aminoquinoline developed primarily as a single-dose radical curative for relapsing malaria.
* **Pharmacokinetics:** Has a highly prolonged plasma half-life of 14–19 days (compared to 6-8 hours for Primaquine).
* **Gametocidal Action:** Highly active against all stages, including gametocytes, thereby blocking transmission. 
* **Toxicity:** Shares the same risk of hemolysis in G6PD deficiency as Primaquine; testing is mandatory before administration.

#### 3. Artemisinins (e.g., [[Artesunate]], [[Artemether]])
While primarily highly potent blood schizonticides, artemisinins display notable gametocidal properties.
* **Action:** They target early-stage gametocytes, significantly reducing the total gametocyte carriage in treated patients. 
* **Limitation:** They fail to clear all mature gametocytes. Therefore, for *P. falciparum* infections, a single dose of Primaquine is often added to the Artemisinin-based combination therapy (ACT) regimen to achieve complete transmission blockade.

---

### Clinical Guidelines for Gametocidal Therapy

1. **Uncomplicated Falciparum Malaria:**
   * Administer the standard 3-day course of an appropriate Artemisinin-based combination therapy (ACT).
   * **ADD:** A single dose of Primaquine (0.25 mg/kg) on Day 1 to eliminate persistent gametocytes and prevent transmission to the mosquito vector.
2. **Vivax Malaria / Ovale Malaria:**
   * The 14-day course of Primaquine (15 mg/day) given for radical cure (to eradicate hypnozoites) concurrently functions as a highly effective gametocide, eliminating *P. vivax* gametocytes from the blood.

***

**Mnemonic to remember drugs with gametocidal activity:**
**"P**arasites **P**erish **A**t **T**ransmission"
* **P**rimaquine (Most potent)
* **P**roguanil (Weak/Moderate)
* **A**rtemisinins (Early gametocytes)
* **T**afenoquine (Long-acting)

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
