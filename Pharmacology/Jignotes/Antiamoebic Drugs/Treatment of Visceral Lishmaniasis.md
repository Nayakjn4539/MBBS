---
status: pending
tags: []
subject: Pharmacology
topic: Antiamoebic Drugs
up: 1212
---

# Treatment of Visceral Lishmaniasis

### Treatment of [[Visceral Leishmaniasis]] ([[Leishmaniasis|Kala-azar]])

Visceral leishmaniasis, also known as Kala-azar, is a severe, systemic protozoal infection primarily caused by *[[Leishmania donovani]]*. The parasites survive as intracellular amastigotes inside the [[macrophages]] of the reticuloendothelial system (spleen, liver, and bone marrow). Pharmacological management has shifted significantly in recent decades due to widespread drug resistance, particularly in the Indian subcontinent.

> [!warning] Diagram Alert
> flowchart showing the stepwise management and drug selection for visceral leishmaniasis based on regional resistance patterns

#### 1. Core Therapeutic Agents

**A. [[Amphotericin|Liposomal Amphotericin B]] (L-AMB)**
Currently considered the highly preferred drug of choice for visceral leishmaniasis, especially in regions with antimonial resistance (e.g., India).
*   **Mechanism of Action:** Binds preferentially to [[Antimicrobial action - Anti Microbial Agents that act on cell membrane|ergosterol]] in the leishmanial cell membrane, forming pores that lead to ion leakage and cell death. The liposomal formulation selectively delivers the drug directly to circulating macrophages and reticuloendothelial cells where the amastigotes reside.
*   **Administration & Efficacy:** Administered intravenously (IV). Achieves cure rates of >95%. Regimens include a total dose of 15 mg/kg infused over 3-5 days, or even a single high dose (10 mg/kg) which has shown up to 98% cure rates in specific populations. The FDA recommends 3 mg/kg IV on days 1-5, 14, and 21.
*   **Adverse Effects:** Significantly less nephrotoxicity compared to conventional Amphotericin B. Can cause infusion-related reactions (fever, chills) and [[hypokalemia]].

**B. [[Miltefosine]]**
The first and only orally active drug approved for visceral leishmaniasis.
*   **Mechanism of Action:** Exact mechanism is partially unclear, but it interacts with lipids (phospholipids and sterols) in the parasitic cell membrane to induce [[apoptosis]] and interferes with lipid metabolism.
*   **Administration:** Administered orally with meals for 28 days.
*   **Adverse Effects:** Common gastrointestinal upset (anorexia, nausea, vomiting, diarrhea) in over 50% of patients. Causes mild, reversible elevation in hepatic transaminases and serum creatinine. 
*   **Contraindications:** Highly teratogenic. Strictly contraindicated in pregnant women. Female patients of childbearing age must use effective contraception during the 28-day treatment and for 3 months post-treatment.

**C. Pentavalent Antimonials: [[Sodium Stibogluconate]] (SSG)**
The classic first-line therapy, though its use is now virtually obsolete in areas with high resistance like Bihar, India. It remains in use in East Africa, Central Asia, and South America.
*   **Mechanism of Action:** Functions as a prodrug. Reduced by leishmanial enzymes to the toxic trivalent antimonial compound. This active form disrupts the parasite's bioenergetics by inhibiting [[glycolysis]] and fatty acid oxidation, and promotes the efflux of glutathione, exposing the parasite to [[oxidative damage]].
*   **Administration:** Given by deep intramuscular (IM) or slow IV injection for 10-28 days. 
*   **Adverse Effects:** Injection site pain, metallic taste, pancreatitis, elevated liver enzymes, myalgias, and [[cardiac arrhythmias]] (prolongs the QT interval; can cause shock and death).

**D. [[Paromomycin]]**
An aminoglycoside antibiotic repurposed as an effective anti-leishmanial agent.
*   **Mechanism of Action:** Inhibits protein synthesis in the parasite.
*   **Administration:** Administered via deep IM injection (e.g., 11 mg/kg/day for 21 days).
*   **Clinical Utility:** Serves as a highly effective, lower-cost alternative to L-AMB and Miltefosine. Often used in combination regimens to prevent resistance.

**E. Conventional Amphotericin B deoxycholate (C-AMB)**
*   **Characteristics:** Highly effective but associated with high systemic toxicity.
*   **Adverse Effects:** Nephrotoxicity, severe infusion reactions ("red-man syndrome", chills, fever), and hypokalemia. Its use is being phased out in favor of the liposomal form where affordable.

**F. Azole antifungals (e.g., [[Fluconazole]])**
*   **Characteristics:** Possess limited efficacy (~50% success rate depending on the species). Their utility is restricted to only very mild cases of leishmaniasis.

---

#### 2. Combination Therapy Strategies
Because monotherapies (like Miltefosine alone) are showing emerging signs of decreased responsiveness, combination therapy is strongly promoted by the WHO. 
*   **Rationale:** Combining drugs with different mechanisms limits the required duration of treatment, reduces dose-related toxicities, and prevents the emergence of multi-drug resistant strains.
*   **Common Regimens:** 
    *   Liposomal amphotericin B (single dose) + Miltefosine (7-14 days)
    *   Paromomycin (10 days) + Miltefosine (10 days)

---

#### 3. Summary Table of Anti-Leishmanial Drugs

| Drug | Route | Key Mechanism | Major Adverse Effects |
| :--- | :--- | :--- | :--- |
| **Liposomal Amphotericin B** | IV | Binds to ergosterol, forms membrane pores | Mild nephrotoxicity, hypokalemia, infusion reactions |
| **Miltefosine** | Oral | Disrupts membrane lipids, induces apoptosis | Severe GI upset, teratogenicity, transient [[Alcohol Toxicity\|hepatotoxicity]] |
| **Sodium stibogluconate** | IV / IM | Prodrug; reduces to trivalent antimony, causes oxidative damage | Injection pain, QT prolongation, [[Acute Pancreatitis\|pancreatitis]], arthralgia |
| **Paromomycin** | IM | Inhibits protein synthesis | Injection site pain, potential [[ototoxicity]] and nephrotoxicity |
| **Amphotericin B deoxycholate**| IV | Binds to ergosterol, forms membrane pores | Severe nephrotoxicity, rigors, fever, hypokalemia |

---

#### 4. Quick Review Mnemonic

To remember the major drugs used for Leishmaniasis, remember that the parasites get **S L A M P**'ed out of the body:
*   **S** - Sodium stibogluconate (classic, but resistant)
*   **L** - Liposomal amphotericin B (drug of choice)
*   **A** - Azole antifungals (mild cases only)
*   **M** - Miltefosine (first oral, teratogenic)
*   **P** - Paromomycin (aminoglycoside, often in combo)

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
