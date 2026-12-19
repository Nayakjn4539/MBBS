---
status: pending
tags: []
subject: Pharmacology
topic: Antimalarial Drugs
up: 1180
---
# Lumefantrine

**Lumefantrine** is a highly lipophilic, orally active, and long-acting erythrocytic schizontocide used exclusively in combination with an artemisinin derivative for the treatment of [[malaria]]. It is chemically and mechanistically related to halofantrine and [[mefloquine]]. 

#### Mechanism of Action
*   **Target Site:** Acts within the digestive vacuole of the intraerythrocytic Plasmodium parasite.
*   **Action:** It is a slow-acting blood schizonticide that inhibits the formation of hemozoin (malaria pigment) by preventing the detoxification of free heme, similar to [[quinine]] and mefloquine. The accumulation of toxic free heme ultimately kills the parasite.
*   **Spectrum:** Active against the asexual erythrocytic stages of all species of the malarial parasite, including chloroquine-resistant Plasmodium falciparum.
*   **Limitation:** It has no activity against the hepatic tissue stages (hypnozoites) of Plasmodium vivax or Plasmodium ovale. 

> [!warning] Diagram Alert
> Flowchart illustrating the mechanism of action of Lumefantrine inside the digestive vacuole of the Plasmodium parasite, showing the blockage of heme conversion to hemozoin

#### Pharmacokinetics
The pharmacokinetic profile of lumefantrine is critical for its clinical efficacy, particularly its absorption requirements and elimination half-life.

| Pharmacokinetic Parameter | Characteristics |
| :--- | :--- |
| **Absorption** | Highly lipophilic. Oral absorption starts slowly (after 2 hours) and peaks at 6–8 hours. **Crucial:** Absorption is significantly enhanced (up to 2-fold) when taken with a fatty meal. |
| **Distribution** | High [[volume of distribution]]; 99% bound to [[plasma proteins]]. |
| **Metabolism** | Metabolized predominantly in the liver by the [[cytochrome P450]] isoenzyme CYP3A4. |
| **Excretion/Half-life** | Terminal half-life ($t_{1/2}$) is 2–3 days in healthy individuals but is prolonged to **4–6 days in malaria patients**. |

#### Clinical Uses: Artemisinin-Based Combination Therapy (ACT)
Lumefantrine is never used as a monotherapy. It is co-formulated with [[artemether]] to form a highly effective Artemisinin-based combination therapy (ACT). 
*   **Synergistic Action:** Artemether is rapid-acting and clears the majority of the parasite burden quickly but has a short half-life. Lumefantrine is slow-acting but has a long half-life, remaining in the blood long enough to clear residual parasites and prevent recrudescence.
*   **Indications:** First-line treatment for [[Malaria#Uncomplicated Malaria|uncomplicated malaria]] caused by Plasmodium falciparum (including multi-drug resistant strains) and Plasmodium vivax. 
*   **Standard Adult Dosage:** Formulated as a fixed-dose combination tablet (20 mg artemether / 120 mg lumefantrine). The standard adult dose is 4 tablets orally per dose for a total of 6 doses over 3 days.

#### Adverse Effects
Lumefantrine is generally well-tolerated, but patients may experience mild to moderate side effects:
*   **Central Nervous System:** Headache, dizziness, asthenia (weakness), and fatigue.
*   **Gastrointestinal:** Gastrointestinal disturbances including nausea, vomiting, and anorexia.
*   **Musculoskeletal:** Arthralgia (joint pain) and myalgia (muscle pain).
*   **Cardiovascular Advantage:** Unlike its close chemical relative halofantrine and other drugs like mefloquine, lumefantrine **does not significantly prolong the [[QT interval]]**, making it much safer from a cardiac standpoint.

#### Drug Interactions
*   Since it is metabolized by CYP3A4, co-administration with strong CYP3A4 inhibitors (e.g., [[ketoconazole]], [[ritonavir]]) or inducers (e.g., [[rifampin]], [[phenytoin]]) can alter the plasma concentrations of lumefantrine, potentially leading to toxicity or therapeutic failure.

---
**Mnemonic: LUME** for Lumefantrine characteristics
*   **L** - **L**ong half-life (prevents recrudescence)
*   **U** - **U**ncomplicated malaria (used for treatment, not severe)
*   **M** - **M**eals with high fat dramatically increase absorption
*   **E** - **E**rythrocytic schizontocide (no action on hypnozoites)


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
