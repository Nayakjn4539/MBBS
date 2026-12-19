---
status: pending
tags: []
subject: Pharmacology
topic: Antimalarial Drugs
up: 1176
---

# Artesunate

Artesunate is a potent, fast-acting blood schizonticide derived from artemisinin (a natural compound extracted from the plant *Artemisia annua*). It is the drug of choice for the treatment of severe malaria and a core component of Artemisinin-based combination therapy (ACT) for [[Malaria#Uncomplicated Malaria|uncomplicated malaria]]. 

#### Mechanism of Action
Artesunate contains a highly reactive endoperoxide bridge that is essential for its antimalarial activity. 
1. **Accumulation:** The drug concentrates in the acidic food vacuole of the Plasmodium parasite.
2. **Activation:** The endoperoxide bridge undergoes iron-catalyzed cleavage mediated by heme-iron (released during the parasite's digestion of host [[hemoglobin]]).
3. **Free Radical Generation:** This cleavage generates highly toxic free radicals and [[reactive oxygen species]].
4. **Parasite Death:** The free radicals cause irreversible oxidative damage to the parasite's phospholipid membranes, [[Protein|proteins]], and [[nucleic acids]], leading to rapid lysis of both the parasite and the infected red blood cell.

> [!warning] Diagram Alert
> mechanism of action of artesunate showing iron-mediated cleavage of the endoperoxide bridge and subsequent generation of free radicals inside the parasite food vacuole

#### Pharmacokinetics
* **Routes of Administration:** Can be administered via intravenous route (IV), intramuscular route (IM), oral, and rectal routes. 
* **Absorption:** Oral bioavailability is relatively low (~30%), but it rapidly achieves high plasma concentrations. 
* **Metabolism:** Converted in the liver via [[cytochrome P450]] enzymes (specifically CYP2B6 and CYP3A4) into its active metabolite, [[dihydroartemisinin]] (DHA). It acts as a microsomal enzyme autoinducer, meaning it enhances its own clearance over time.
* **Half-life:** Very short (approximately 1 hour for the parent drug and a few hours for the metabolite). Due to this short half-life, it is strictly **not used for [[Influenza#Chemoprophylaxis|chemoprophylaxis]]**.

#### Clinical Uses and Dosing

##### 1. Severe / Complicated Malaria (e.g., [[Malaria|Cerebral Malaria]])
Artesunate is the superior, first-line agent for severe Plasmodium falciparum infection, significantly reducing mortality compared to [[quinine]].
* **Regimen:** 2.4 mg/kg via IV or IM route on admission (Time = 0), followed by doses at 12 hours and 24 hours. After the first 24 hours, the dose is given once daily until the patient can tolerate oral medication. 
* **Transition:** Once the patient is conscious and able to swallow, IV therapy must be stepped down to a full 3-day course of an oral Artemisinin-based combination therapy (ACT).
* **Preparation Note:** The artesunate powder must be properly reconstituted, typically using 5% [[Sodium bicarbonate]] provided in the specific drug pack.

##### 2. Uncomplicated Malaria
To prevent the emergence of [[drug resistance]], oral artesunate must **never** be used as monotherapy. It is combined with slower-acting partner drugs in ACT regimens.
* **Common ACT Regimens:**
  * Artesunate + Sulfadoxine-Pyrimethamine (AS+SP)
  * Artesunate + [[Amodiaquine]] (AS+AQ)
  * Artesunate + [[Mefloquine]] (AS+MQ)
* **Duration:** Therapy is typically administered over 3 days.

#### Artesunate vs. Quinine in Severe Malaria

| Feature | Artesunate | Quinine |
| :--- | :--- | :--- |
| **Mortality Rate** | Lower risk of death | Higher comparatively |
| **Parasite Clearance** | Very rapid | Slower |
| **Administration** | Bolus IV or IM allowed | Must be slow, rate-controlled IV infusion |
| **Cardiac Monitoring** | Not routinely required | Continuous monitoring required (risk of [[Common pre-operarive problems and management#Arrhythmias\|arrhythmias]]) |
| **Hypoglycemia Risk** | Very low | High (stimulates [[insulin]] release) |

#### Adverse Effects
Artesunate is generally very well tolerated, making it a highly favorable agent. 
* **Gastrointestinal:** Mild nausea, vomiting, [[Epidemiology & control of acute diarrheal disease\|diarrhea]], and [[Chronic abdominal pain|abdominal pain]].
* **Cardiac:** High doses may cause prolongation of the [[QT interval]] on an electrocardiogram.
* **Hematologic:** Delayed hemolysis (occurring weeks after treatment), transient reticulocytopenia, and [[neutropenia]].
* **Other:** [[Hypersensitivity#Hypersensitivity Reactions|Hypersensitivity reactions]], skin rash, and drug fever.

#### Contraindications and Special Considerations
* **Pregnancy:** 
  * **2nd and 3rd Trimesters:** IV Artesunate is safe and is the preferred agent.
  * **1st Trimester:** Parenteral quinine is traditionally the drug of choice due to potential early teratogenic effects seen in animal studies. However, if quinine is unavailable or the mother's life is in immediate danger, artesunate is administered without delay.
* **Monotherapy:** Absolutely contraindicated for oral therapy due to high risk of developing artemisinin resistance and high recrudescence rates from its short half-life.

#### Mnemonic
To remember the core concepts of **ARTESUNATE**, think **"ART"**:
* **A** - **A**cute and severe malaria (Drug of choice, IV/IM).
* **R** - **R**adical formation (Cleavage of the endoperoxide bridge generates free radicals).
* **T** - **T**hree-day course (Must be paired as a 3-day Artemisinin-based combination therapy).

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
