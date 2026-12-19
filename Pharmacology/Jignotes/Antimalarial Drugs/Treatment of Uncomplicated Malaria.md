---
status: pending
tags: []
subject: Pharmacology
topic: Antimalarial Drugs
up: 1184
---

# Treatment of Uncomplicated Malaria

### General Principles in Uncomplicated Malaria
Uncomplicated malaria is characterized by fever, chills, and other systemic symptoms without any signs of severe organ dysfunction or life-threatening complications. The treatment relies exclusively on orally administered antimalarial drugs. The choice of therapeutic agent is governed by the infecting species ([[Malaria\|Plasmodium vivax]], Plasmodium falciparum, Plasmodium ovale, Plasmodium malariae, or Plasmodium knowlesi), the geographic resistance patterns, and the patient's clinical profile (e.g., pregnancy, age, or [[Glucose-6-Phosphate dehydrogenase Deficiency|G6PD deficiency]]).

The therapeutic goals include:
1. **Clinical Cure:** Rapid elimination of the asexual erythrocytic stage parasites to resolve symptoms.
2. **Radical Cure:** Eradication of the dormant liver stages (hypnozoites) seen in *P. vivax* and *P. ovale* to prevent relapse.
3. **Gametocidal Action:** Elimination of sexual stages (gametocytes) to cut down human-to-mosquito transmission.

> [!warning] Diagram Alert
> Algorithm detailing the step-by-step diagnosis and drug selection pathway for uncomplicated malaria based on species identification and local resistance patterns

### Treatment of P. vivax, P. ovale, P. malariae, and Chloroquine-Sensitive P. falciparum

For regions where the parasite remains sensitive, [[Chloroquine]] (CQ) is the drug of choice for the clinical cure of uncomplicated malaria. 

#### Chloroquine Regimen
*   **Total Dose:** 25 mg/kg of Chloroquine base administered over 3 days.
*   **Day 1:** 600 mg base (10 mg/kg) stat.
*   **Day 2:** 600 mg base (10 mg/kg).
*   **Day 3:** 300 mg base (5 mg/kg).

#### Radical Cure (For *P. vivax* and *P. ovale*)
Because Chloroquine does not act on the liver stages, a tissue schizonticide must be added to prevent relapses.
*   **[[Primaquine]]:** 15 mg base (0.25 mg/kg) daily for 14 days. 
*   **[[Tafenoquine]]:** A newer, long-acting 8-aminoquinoline that provides a radical cure with a single 300 mg dose.

*Caution:* Both Primaquine and Tafenoquine can cause severe hemolysis and [[methemoglobinemia]] in patients with G6PD deficiency. Testing for G6PD enzyme levels is strictly mandatory before initiation. 

### Treatment of Chloroquine-Resistant P. falciparum (and P. vivax)

For chloroquine-resistant malaria, monotherapy is strictly prohibited due to the high risk of recrudescence and development of further drug resistance. The standard of care is Artemisinin-based combination therapy ([[ACT regimens for Uncomplicated Falciparum Malaria|ACT]]). 

ACT combines a highly potent, rapidly acting artemisinin derivative (which quickly reduces the parasite burden) with a slower-acting, long-half-life partner drug (which clears the remaining parasites and prevents resistance). 

#### Commonly Recommended ACT Regimens

| ACT Combination | Clinical Features & Usage |
| :--- | :--- |
| **Artemether-lumefantrine (AL)** | Widely used oral ACT. Lumefantrine has a long half-life. High efficacy against multi-drug resistant *P. falciparum*. Administered twice daily for 3 days. |
| **[[Artesunate]] + Sulfadoxine-pyrimethamine (AS+SP)** | First-line in many regions of India for *P. falciparum* (except in certain Northeast states where SP resistance is high). |
| **Artesunate + [[Amodiaquine]] (AS+AQ)** | Used extensively in Africa and approved in India. Highly effective but prolonged use of AQ is avoided for prophylaxis due to risks of [[agranulocytosis]] and [[Alcohol Toxicity\|hepatotoxicity]]. |
| **Artesunate + [[Mefloquine]] (AS+MQ)** | Used for highly resistant strains (e.g., Southeast Asia). Avoided in patients with a history of psychiatric disorders or cerebral malaria due to neuropsychiatric side effects. |
| **Dihydroartemisinin-piperaquine (DHA+PPQ)** | Highly effective with a prolonged post-treatment prophylactic effect lasting up to 6 weeks. |

*Mnemonic to remember ACT Partner Drugs:*
**S**top **M**alaria **A**nd **L**ive **P**eacefully 
*   **S**ulfadoxine-pyrimethamine
*   **M**efloquine
*   **A**modiaquine
*   **L**umefantrine
*   **P**iperaquine

#### Gametocidal Therapy in P. falciparum
Artemisinins reduce gametocyte carriage, but to completely halt transmission, a single dose of **Primaquine** (0.25 mg/kg to 0.75 mg/kg, depending on national guidelines) is administered on day 2 or alongside the ACT. (Note: A single low dose does not require G6PD testing).

### Alternative Regimens (Non-ACT)

If ACT is unavailable, contraindicated, or fails, the following combinations are utilized:

1.  **[[Quinine]] + Antibiotic:**
    *   **Quinine sulfate:** 10 mg/kg 8-hourly for 7 days.
    *   *Plus* **[[Doxycycline]]:** 100 mg daily for 7 days (or 3 mg/kg/day). 
    *   *OR* **[[Clindamycin]]:** 10 mg/kg 12-hourly for 7 days.
2.  **Atovaquone-proguanil (Malarone):** 
    *   Administered once daily for 3 consecutive days. Effective for both chloroquine-resistant *P. falciparum* and *P. vivax*.

### Special Populations

#### Pregnancy and Lactation
*   **First Trimester:** Quinine combined with Clindamycin is the treatment of choice for *P. falciparum*. If unavailable, ACT can be given to save the mother's life. 
*   **Second and Third Trimesters:** Artemisinin-based combination therapy (ACT) is considered safe and effective. Chloroquine is safe for sensitive *P. vivax* throughout pregnancy.
*   **Contraindicated Drugs:** Primaquine, Tafenoquine, and [[Antibacterials that Cause misreading of m-RNA|Tetracycline]]/Doxycycline are strictly contraindicated in pregnancy. Primaquine is also avoided in lactating women unless the infant's G6PD status is confirmed normal.

#### Children
*   Dosages must be carefully calculated by body weight.
*   Doxycycline and Tetracycline are strictly contraindicated in children under 8 years of age due to dental discoloration and bone growth inhibition; Clindamycin is the preferred antibiotic partner for Quinine in this age group.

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
