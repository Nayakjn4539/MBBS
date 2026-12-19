---
status: pending
tags: []
subject: Pharmacology
topic: Antimalarial Drugs
up: 1171
---

# Proguanil

### Proguanil (Chloroguanide)

Proguanil (also known as chloroguanide) is an important agent in the armamentarium of antimalarial drugs, classified under the category of antifolates. 

#### Mechanism of Action
* Proguanil itself is a prodrug.
* Upon absorption, it undergoes activation via metabolism in the liver.
* It targets and inhibits the enzyme dihydrofolate reductase within the malarial parasite.
* This inhibition disrupts folate synthesis, which is an essential pathway for nucleotide synthesis and subsequent parasite replication.

#### Antimalarial Spectrum and Pharmacological Actions
* **Blood Schizonticidal Activity:** It acts as a slow-acting blood schizontocide that is effective against all four major species of [[Plasmodium]].
* **Tissue Schizonticidal Activity:** It demonstrates clinical activity against the primary hepatic stages of [[Malaria|Plasmodium falciparum]], classifying it as a true causal prophylactic.
* **Gametocytocidal Activity:** It has the ability to destroy gametocytes, thereby preventing parasite transmission by the mosquito and diminishing the human reservoir of the disease.
* **Limitations:** It has weak activity against the liver stages of Plasmodium vivax and should not be used alone due to the rapid development of [[drug resistance]].

> [!warning] Diagram Alert
> Sites of action of proguanil in the lifecycle of the malaria parasite including blood schizontocidal, primary hepatic stage, and gametocytocidal effects

#### Pharmacokinetics
| Parameter | Characteristics |
| :--- | :--- |
| **Absorption** | Slowly absorbed following oral administration. |
| **Metabolism** | Extensively metabolized in the liver to generate its active compound. |
| **Excretion** | Predominantly excreted in the urine. |

#### Clinical Uses and Indications
Due to the rapid emergence of resistance, proguanil is rarely used as a monotherapy. It is most frequently utilized in a fixed-dose combination with [[atovaquone]] (commercially known as Malarone).
* **[[Influenza#Chemoprophylaxis|Chemoprophylaxis]]:** Used for long-term malaria prophylaxis in adults and children traveling to endemic areas.
* **Treatment:** The combination is highly effective for the treatment of uncomplicated Plasmodium falciparum malaria in adults and children.

#### Dosage (Atovaquone-Proguanil Combination)
* **Adults:** 1 g/day atovaquone and 400 mg/day proguanil for 3 days. This is typically administered as 4 adult tablets (each containing 250 mg atovaquone / 100 mg proguanil) taken orally per day for 3 days.
* **Children:** Dosing is based on body weight, typically ranging from 125 mg to 1 g/day for atovaquone and 50 to 400 mg/day for proguanil. A specific pediatric tablet formulation contains 62.5 mg atovaquone and 25 mg proguanil to accommodate weight-based calculations.

#### Adverse Effects
Proguanil generally possesses a very wide margin of safety and is well tolerated by most patients. When side effects do occur, they are typically rare and mild.

* **Gastrointestinal:** Nausea, vomiting, [[diarrhoea]], and [[Chronic abdominal pain|abdominal pain]].
* **Genitourinary:** [[Haematuria]].
* **Dermatological:** Skin rashes.

*Mnemonic for Proguanil Side Effects:* **"HANDS & Vomiting"**
* **H**aematuria
* **A**bdominal pain
* **N**ausea
* **D**iarrhoea
* **S**kin rashes
* **V**omiting

#### Drug Resistance
* **Mechanism:** Resistance is primarily due to the appearance of spontaneously arising point mutations in the target protein, dihydrofolate reductase.
* **Clinical Impact:** Because resistance develops rapidly when the drug is used alone, proguanil is administered as part of a [[Palonosetron#Combination Therapy|combination therapy]] in modern practice.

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
