---
status: pending
tags: []
subject: Pharmacology
topic: Antiamoebic Drugs
up: 1211
---

# Miltefosine

Miltefosine is an alkyl phosphocholine derivative and represents a major breakthrough as the first orally active drug approved for the treatment of [[visceral leishmaniasis]] (kala-azar). 

#### Mechanism of Action
While the precise mechanism remains incompletely understood, miltefosine exerts its antiparasitic effects through the following proposed pathways:
*   **Membrane Disruption:** It interacts with and interferes with [[phospholipids]] and sterols in the parasitic cell membrane.
*   **Cell Death:** The disruption of the membrane structure induces [[apoptosis]] within the parasite.
*   **Targeted Synthesis:** It may prevent the synthesis of critical cell surface anchor molecules and alter signal transduction within the parasite.

> [!warning] Diagram Alert
> flowchart showing the interaction of miltefosine with parasitic cell membrane lipids leading to apoptosis

#### Pharmacokinetics
| Parameter | Description |
| :--- | :--- |
| **Absorption** | Rapidly and completely absorbed following oral administration. |
| **Distribution** | Widely distributed throughout the body tissues. |
| **Elimination Phase 1** | Early phase half-life (t½) is approximately 7 days. |
| **Elimination Phase 2** | Terminal half-life (t½) is extensively prolonged, lasting around 4 weeks. |

#### Clinical Indications and Usage
*   **Visceral Leishmaniasis (Kala-azar):** It is a first-line treatment, especially in regions like India (under the [[National Vector Borne Disease Control Program - Malaria\|National Vector Borne Disease Control Programme]]) where [[sodium stibogluconate]] (SSG) resistance is widespread. A 4-week course achieves a >95% cure rate in India.
*   **[[Cutaneous Leishmaniasis]] & [[Leishmaniasis#Mucocutaneous Leishmaniasis|Mucocutaneous Leishmaniasis]]:** Can also be effectively cured with a standard 4-week oral therapy.

**Standard Dosage Regimen:**
*   **Adults (>12 years, >25 kg):** 100 mg/day (given as a 50 mg capsule twice daily) administered orally with meals for 28 days.

#### Resistance
*   [[Leishmaniasis|Leishmania]] parasites can develop resistance to miltefosine.
*   This is primarily due to a genetic mutation that limits the transport of the drug into the parasite cell.
*   To prevent the emergence of resistant strains, [[Palonosetron#Combination Therapy|combination therapy]] with agents like [[paromomycin]] or [[amphotericin B]] is strongly promoted.

#### Adverse Effects
Miltefosine is generally effective, but patients must be monitored for several key side effects:
*   **Gastrointestinal (GI):** Anorexia, nausea, vomiting, and [[Epidemiology & control of acute diarrheal disease|diarrhea]] are the most common adverse reactions (occurring in >50% of patients). These are typically brief and resolve despite continued use. Taking the medication with meals helps minimize GI upset.
*   **Hepatic:** Mild and reversible elevation of hepatic transaminases indicating transient hepatic derangement.
*   **Renal:** Reversible kidney dysfunction characterized by an isolated rise in serum creatinine.
*   **Dermatological:** Mild skin allergy.

#### Contraindications and Precautions
*   **Teratogenicity:** Miltefosine is strictly contraindicated in pregnant women due to severe embryotoxicity and teratogenic effects. 
*   **Contraception Requirement:** Female patients of childbearing age must use strict [[Human Immunodeficiency Virus#Contraception|contraception]] during the treatment and continue for at least **3 months** after completing the miltefosine course due to the drug's long terminal half-life.

***

**Mnemonic for Miltefosine Adverse Effects and Precautions:**
**"VOMIT"**
*   **V**omiting & nausea (Most common GI side effect)
*   **O**ral administration (First of its kind for leishmaniasis)
*   **M**onitor liver enzymes and serum creatinine
*   **I**nterferes with membrane lipids 
*   **T**eratogenic (Strict pregnancy avoidance for 3 months post-treatment)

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
