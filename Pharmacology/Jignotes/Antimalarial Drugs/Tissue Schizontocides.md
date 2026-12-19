---
status: pending
tags: []
subject: Pharmacology
topic: Antimalarial Drugs
up: 1160
---
# Tissue Schizontocides

Tissue Schizontocides are a specific class of antimalarial drugs that target the pre-erythrocytic (primary) and exoerythrocytic (latent) developmental stages of the Plasmodium parasite within the liver. Because they eliminate the parasite before it enters the bloodstream or while it remains dormant in the liver, they play a critical role in preventing the initial clinical attack and subsequent relapses. 

> [!warning] Diagram Alert
> Life cycle of the malarial parasite showing the pre-erythrocytic (liver) and exoerythrocytic (hypnozoite) stages, highlighting the exact sites of action of tissue schizontocides

#### Therapeutic Objectives
Based on the specific liver stage they target, Tissue Schizontocides serve two major therapeutic goals:

1. **Causal Prophylaxis (Primary Tissue Schizontocides):**
   * These drugs kill the sporozoites or the primary developing schizonts in the liver *before* they rupture and release merozoites into the blood.
   * **Goal:** Completely prevents the erythrocytic cycle and the clinical attack of [[malaria]].
   * **Drugs:** [[Primaquine]], [[Proguanil]], [[Pyrimethamine]].

2. **Radical Cure (Secondary Tissue Schizontocides):**
   * These drugs target and eradicate the dormant liver forms called hypnozoites.
   * **Goal:** Prevents the late relapses characteristically seen months or years after the initial infection.
   * **Target Species:** Strictly *Plasmodium vivax* and *Plasmodium ovale* (the only species that form hypnozoites).
   * **Drugs:** Primaquine, [[Tafenoquine]].

---

### Major Tissue Schizontocidal Agents

#### 1. 8-Aminoquinolines: Primaquine & Tafenoquine
The 8-aminoquinoline class represents the most clinically significant Tissue Schizontocides, highly effective against the latent hepatic stages.

**A. Primaquine**
* **Mechanism of Action:** The exact mechanism remains unclear, but it is believed that Primaquine is converted into highly reactive electrophilic intermediates (via CYP1A2) that generate reactive oxygen species, leading to oxidative damage to the parasite's [[mitochondria]] and membranes. 
* **Spectrum of Activity:**
  * Highly active against **primary hepatic stages** and **latent hepatic stages (hypnozoites)**.
  * Possesses potent **gametocytocidal activity** against all *Plasmodium* species (including *Plasmodium falciparum*), effectively cutting off human-to-mosquito transmission.
  * *Note:* It lacks significant activity against asexual blood-stage parasites and cannot be used alone to treat an acute attack.
* **Pharmacokinetics:**
  * Near 100% oral absorption. 
  * Rapidly metabolized by the liver (major metabolite: carboxyprimaquine, which is inactive).
  * Short half-life (~7 hours), necessitating daily dosing (typically for 14 days for radical cure).
* **Clinical Uses:**
  * **Radical Cure:** Co-administered with a blood schizontocide (like [[Chloroquine]]) to eradicate *P. vivax* and *P. ovale* infections.
  * **Terminal Chemoprophylaxis:** Given shortly before or immediately after a traveler leaves a malaria-endemic area.
  * **Transmission blockade:** Single-dose primaquine is used alongside Artemisinin-based combination therapy (ACT) to destroy *P. falciparum* gametocytes.

**B. Tafenoquine**
* A newer 8-aminoquinoline analogous to Primaquine.
* **Advantage:** Exhibits a significantly longer half-life (approx. 15 days), which allows for a convenient **single-dose regimen** for the radical cure of *P. vivax* malaria, dramatically improving patient compliance compared to the 14-day primaquine regimen.

#### 2. Antifolates: Proguanil & Pyrimethamine
* **Proguanil (Chloroguanide):**
  * A prodrug converted into the active cycloguanil, which inhibits parasitic dihydrofolate reductase. 
  * Acts primarily as a slow-acting blood schizontocide but crucially exhibits causal prophylactic activity against the primary hepatic stages of *Plasmodium falciparum*.
* **Pyrimethamine:**
  * Also a folate antagonist that has action against the pre-erythrocytic stages of *P. falciparum*, but resistance limits its use as a standalone causal prophylactic.

---

### Adverse Effects & Pharmacogenetics of 8-Aminoquinolines

The clinical use of Primaquine and Tafenoquine is heavily dictated by their unique toxicity profile, particularly regarding patient genetics.

| System | Adverse Effect | Clinical Details |
| :--- | :--- | :--- |
| **Gastrointestinal** | Abdominal distress, Nausea, Cramps | Mild to moderate; easily mitigated by taking the drug with meals. |
| **Hematologic** | **Acute [[Auto-immune hemolytic anemia\|Hemolytic anemia]]** | **Exam High-Yield:** Occurs precipitously in patients with **[[Glucose-6-Phosphate dehydrogenase Deficiency\|G6PD deficiency]]** (Glucose-6-phosphate dehydrogenase deficiency). Without G6PD, erythrocytes cannot regenerate [[glutathione]] to neutralize the massive oxidative stress induced by primaquine, leading to RBC lysis. *Mandatory G6PD screening is required before initiation.* |
| **Hematologic** | [[Methemoglobinemia\|Methemoglobinemia]] | Can manifest as cyanosis. More severe in patients with congenital NADH methemoglobin reductase deficiency. |
| **Immunologic / Heme**| Granulocytopenia, [[Agranulocytosis]] | Rare, typically associated with overdosage. |

> **Mnemonic for drugs causing Hemolysis in G6PD Deficiency: "Dr. MANISH"**
> * **D** - [[Dapsone]]
> * **r**
> * **M** - Methylene blue
> * **A** - **Antimalarials (Primaquine, Quinine)**
> * **N** - [[Nitrofurantoin]], Nalidixic acid
> * **I** - [[Isoniazid]] (INH)
> * **S** - [[Sulfonamides]]
> * **H** - High-dose [[Aspirin#Aspirin|Aspirin]]

---

### Summary of Malaria Treatment Modalities Involving Tissue Schizontocides

| Treatment Modality | Goal | Target Stage | Preferred Drug(s) |
| :--- | :--- | :--- | :--- |
| **Causal Prophylaxis** | Prevent initial infection (clinical attack) | Primary liver schizonts | Proguanil (usually as Atovaquone-Proguanil), Primaquine |
| **Radical Cure** | Prevent late relapses | Dormant liver hypnozoites (*P. vivax*, *P. ovale*) | Primaquine (14 days) or Tafenoquine (Single dose) |
| **Gametocidal Therapy** | Prevent transmission to mosquitoes | Gametocytes in blood | Primaquine (Single dose for *P. falciparum*) |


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
