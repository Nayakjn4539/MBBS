---
status: pending
tags: []
subject: Pharmacology
topic: Antifungal Drugs
up: 1054
---

# Polyenes

### General Overview of Polyenes
Polyene antibiotics are a class of highly potent fungicidal medications derived from various *Streptomyces* species. They are structurally characterized by a large macrocyclic ring containing a lipophilic side with multiple conjugated double bonds (which gives them the name "polyene") and a hydrophilic side rich in hydroxyl groups. This unique amphipathic structure makes them insoluble in water and unstable in aqueous media. 

### Mechanism of Action
*   **Target Binding:** Polyenes exhibit a high binding affinity for [[Antimicrobial action - Anti Microbial Agents that act on cell membrane|ergosterol]], the principal sterol found in the fungal cell membrane. 
*   **Pore Formation:** After binding, multiple polyene molecules insert themselves into the membrane and aggregate to form a transmembrane micropore (or channel). 
*   **Cell Lysis:** The hydrophilic inner surface of these pores allows the rapid leakage of intracellular [[potassium]] ions, [[amino acids]], and other vital water-soluble substances. This massive disruption in cellular permeability ultimately leads to [[cell death]].
*   **Selective Toxicity:** Bacteria are completely unaffected because they lack membrane sterols. Mammalian cells contain [[cholesterol]], to which polyenes bind with lesser affinity; however, this mild cross-reactivity is the primary cause of their significant systemic toxicity.

> [!warning] Diagram Alert
> mechanism of action showing polyene molecules binding to ergosterol and forming a transmembrane pore in the fungal cell membrane

### Major Drugs in the Polyene Class

#### 1. [[Amphotericin B]] (AMB)
Produced by *Streptomyces nodosus*, it represents the "gold standard" for severe, life-threatening systemic mycoses. It is fungicidal at high concentrations and fungistatic at low concentrations.

*   **Antifungal Spectrum:**
    *   Exhibits the broadest spectrum among all antifungal agents.
    *   Highly effective against [[Candida albicans]], [[Histoplasma capsulatum]], [[Cryptococcus neoformans]], [[Blastomycosis|Blastomyces dermatitidis]], Coccidioides immitis, [[Aspergillus]] species, and organisms causing [[mucormycosis]].
    *   Also possesses activity against protozoans, specifically [[Leishmaniasis|Leishmania]].
*   **Pharmacokinetics:**
    *   **Absorption:** Poorly absorbed from the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]. Oral administration is only effective for localized intestinal candidiasis.
    *   **Administration:** Administered via slow intravenous infusion.
    *   **Distribution:** Highly bound to [[plasma proteins]] and [[lipoproteins]]. Tissue distribution is extensive, but penetration into the [[cerebrospinal fluid]] (CSF) is extremely poor unless the meninges are actively inflamed. 
    *   **Excretion:** Extensively sequestered in tissues with a slow, biphasic elimination in both urine and bile. Its terminal half-life is approximately 15 days.
*   **Clinical Uses:**
    *   Life-threatening systemic fungal infections and deep mycoses.
    *   Empirical therapy for febrile neutropenia in immunocompromised patients.
    *   First-line treatment for severe or resistant [[visceral leishmaniasis]] (Kala-azar).
*   **Drug Interactions:**
    *   *Synergism:* Exhibits supra-additive action with [[Flucytosine]] (AMB increases membrane permeability, facilitating intracellular entry of 5-FC) for treating [[cryptococcal meningitis]].
    *   *Toxicity enhancement:* Concurrent use with other nephrotoxic drugs like [[aminoglycosides]], [[vancomycin]], and [[cyclosporine]] significantly intensifies renal impairment.

**Adverse Effects of Amphotericin B:**
Because of its toxicity, it is notoriously referred to in clinical practice as "Ampho-terrible."
1.  **Infusion-Related Reactions:** Direct stimulation of host immune cells causes release of cytokines, manifesting acutely as high fever, chills, muscle spasms, headache, and [[Postural Hypotension|hypotension]]. (Can be minimized with slow infusion or premedication with antihistamines/corticosteroids).
2.  **Nephrotoxicity:** A direct, dose-dependent toxic effect on the kidneys causing decreased glomerular filtration rate, azotemia, severe [[hypokalemia]], and renal tubular acidosis.
3.  **Hematological Toxicity:** Hypochromic, normocytic [[Definition and Classification of Anemia|anemia]] secondary to decreased synthesis of [[erythropoietin]] by the damaged kidneys.

*Mnemonic for Amphotericin B side effects:* 
**AMPHO** 
**A** – Anemia (normocytic)
**M** – Muscle spasms / Meningitis (if given intrathecally)
**P** – Phlebitis (at the injection site)
**H** – Hypokalemia / Hypotension
**O** – Organ toxicity (specifically Nephrotoxicity)

#### 2. [[Nystatin]]
*   **Characteristics:** Too highly toxic for systemic or intravenous use. Structurally similar to Amphotericin B.
*   **Pharmacokinetics:** Negligible absorption from the skin, mucous membranes, or gastrointestinal tract.
*   **Clinical Uses:** 
    *   Restricted exclusively to topical/local applications.
    *   **Oropharyngeal candidiasis (Thrush):** Administered as a "swish and swallow" suspension.
    *   **Vaginal candidiasis:** Administered via vaginal suppositories.
    *   **[[Candidiasis-Cutaneous#Cutaneous Candidiasis|Cutaneous candidiasis]]:** Used as ointments, creams, and dusting powders.

#### 3. Natamycin
*   **Characteristics:** A tetraene polyene antibiotic.
*   **Clinical Uses:** Specially formulated as an ophthalmic suspension (eye drops). It is the drug of choice for fungal keratitis (corneal ulcers) caused by *Aspergillus*, *Candida*, or *Fusarium* species. 

#### 4. Hamycin
*   **Characteristics:** A polyene antibiotic similar to Nystatin but structurally a heptaene.
*   **Clinical Uses:** Primarily used topically in India for cutaneous and vaginal Candida infections and certain types of [[otomycosis]]. 

### Comparison of Amphotericin B Formulations

| Feature | Conventional AMB (C-AMB) | Liposomal AMB (L-AMB) |
| :--- | :--- | :--- |
| **Formulation Vehicle** | Formulated with sodium deoxycholate | Encapsulated in artificial [[liposomes]] (phospholipid vesicles) |
| **Toxicity Profile** | High incidence of nephrotoxicity and infusion reactions | Considerably lower renal and systemic toxicity |
| **Tissue Penetration** | Diffuse throughout standard tissues | Selectively targets the reticuloendothelial system (liver, spleen, macrophages) |
| **Therapeutic Niche** | Standard therapy where cost is a major constraint | Preferred in patients with baseline kidney disease, or specifically targeting visceral leishmaniasis (amastigotes hide in macrophages) |
| **Cost** | Low | Very High |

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
