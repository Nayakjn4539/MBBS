---
status: pending
tags: []
subject: Pharmacology
topic: Antimalarial Drugs
up: 1183
---

# Antibiotuics as Antimalarials

### Antibiotics as Antimalarials

Antibiotics represent a highly effective class of antimalarial drugs when used correctly in the clinical setting. Though typically known for their antibacterial properties, specific antibiotics possess potent antiprotozoal activity against the [[Plasmodium]] parasite. 

#### Overview & Pharmacological Profile
*   **Classification:** Antibiotics fall under the category of **slow-acting blood schizonticides**. 
*   **Monotherapy limitation:** Because their onset of action is inherently delayed, they are **never** used as monotherapy for the acute treatment of [[malaria]]. They must always be paired with a fast-acting antimalarial (like [[Quinine]], Pharmacology/Jignotes/Cvs-Antiarrythmic Drugs/Quinidine, or an [[Artesunate]] derivative) to rapidly control parasitemia and alleviate clinical symptoms.
*   **Target Species:** Highly effective against the asexual erythrocytic stages of multidrug-resistant *Plasmodium falciparum*. They lack significant activity against the primary or latent liver stages (hypnozoites).

#### Mechanism of Action
*   **Protein Synthesis Inhibition:** Antimalarial antibiotics penetrate the parasite and bind to the [[ribosomes]] within the parasitic organelles (specifically the apicoplast and mitochondria). 
*   This binding disrupts the synthesis of nascent proteins essential for the survival and replication of the Plasmodium parasite during its erythrocytic stage, eventually causing parasite death.

> [!warning] Diagram Alert
> Flowchart depicting the mechanism of action of antibiotics on plasmodium ribosomes and their synergistic combination with fast acting schizonticides

#### Specific Agents in Antimalarial Therapy

##### 1. [[Doxycycline]]
*   **Role:** The most commonly utilized antibiotic for malaria, favored for its once-daily dosing and excellent tissue penetrability.
*   **Treatment:** Used in combination with Quinine or Artesunate to treat acute attacks of uncomplicated or severe *Plasmodium falciparum* malaria, especially in regions with high resistance to [[Chloroquine]] and [[Mefloquine]].
*   **Prophylaxis:** Highly effective for short-term [[Influenza#Chemoprophylaxis|chemoprophylaxis]] in travelers visiting multi-drug resistant endemic areas. 
    *   *Regimen:* 100 mg daily, started 1 to 2 days before travel, continued daily during the stay, and for 4 weeks after leaving the endemic area.

##### 2. [[Antibacterials that Cause misreading of m-RNA|Tetracycline]]
*   **Role:** Similar efficacy to Doxycycline but less frequently used due to the inconvenience of its required multiple-times-a-day dosing schedule.
*   **Treatment:** Acts as a slow blood schizonticide given concurrently with Quinine (usually a 7-day course) to ensure the complete eradication of resistant *Plasmodium falciparum* strains. 

##### 3. [[Clindamycin]]
*   **Role:** A lincosamide antibiotic that serves as a crucial alternative to tetracyclines in vulnerable patient populations.
*   **Treatment:** Used as an adjunct to Quinine or Artesunate primarily for patients who cannot tolerate tetracyclines. 
*   **Key Advantage:** It is the antibiotic of choice for treating multidrug-resistant malaria in **pregnant women** and **young children** (under 8 years of age).

#### Summary of Antimalarial Antibiotics

| Drug | Primary Antimalarial Use | Clinical Advantage | Target Population |
| :--- | :--- | :--- | :--- |
| **Doxycycline** | Treatment adjunct & Chemoprophylaxis | Once-daily dosing; highly effective prophylaxis | Adults and children > 8 years; Non-pregnant travelers |
| **Tetracycline** | Treatment adjunct | Highly effective combined with Quinine | Adults and children > 8 years |
| **Clindamycin** | Treatment adjunct | Safe for fetal and neonatal development | Pregnant women and children < 8 years |

#### Adverse Effects & Contraindications

**Doxycycline & Tetracycline**
*   **Teratogenicity & Bone/Teeth Issues:** Both drugs have a high affinity for [[calcium]] and deposit in growing bones and teeth, causing irreversible yellowish-brown discoloration of teeth and bone dysplasia.
*   **Contraindications:** Strictly contraindicated in **pregnant women**, breastfeeding mothers, and **children under 8 years of age**.
*   **Gastrointestinal Distress:** Can cause [[esophagitis]] or esophageal ulceration. Patients must take the drug with plenty of water and remain upright for at least 30 minutes.
*   **Photosensitivity:** Patients taking Doxycycline for prophylaxis should be warned about severe sunburns and advised to use appropriate sun protection.

**Clindamycin**
*   **[[Pseudomembranous colitis]]:** The most severe adverse effect, caused by the overgrowth of *[[Clostridium difficile]]* in the gastrointestinal tract. 
*   **Gastrointestinal Upset:** Diarrhea, nausea, and abdominal pain are common. 

> **Mnemonic for Antimalarial Antibiotics:**
> **C**an **D**efeat **T**rophozoites!
> **C** = Clindamycin (Safe for kids/pregnancy)
> **D** = Doxycycline (Prophylaxis & treatment)
> **T** = Tetracycline (Treatment)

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
