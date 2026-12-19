---
status: pending
tags: []
subject: Pharmacology
topic: Antiamoebic Drugs
up: 1209
---

# Drugs for Leishmaniasis

[[Leishmaniasis]] is a protozoal infection caused by the genus *Leishmania* and transmitted by the bite of the infected female sandfly. The parasite survives as an amastigote within the [[macrophages]] and reticuloendothelial cells of the host. Due to widespread resistance and significant drug toxicities, the pharmacological management of leishmaniasis has shifted toward newer oral agents and lipid-formulated antifungals.

> [!warning] Diagram Alert
> Life cycle of Leishmania showing the promastigote transmission by sandfly and intracellular survival of amastigotes inside host macrophages

---

### Classification of Antileishmanial Drugs

**Primary Systemic Agents (First-Line)**
1. **Polyene Antifungal:** [[Amphotericin B]] (specifically [[Amphotericin|Liposomal Amphotericin B]])
2. **Alkylphosphocholine:** [[Miltefosine]]
3. **Aminoglycoside:** [[Paromomycin]]
4. **Pentavalent Antimonials:** [[Sodium stibogluconate]], Meglumine antimoniate

**Alternative / Second-Line Agents**
1. **Azole Antifungals:** [[Fluconazole]], [[Itraconazole]], [[Ketoconazole]]
2. **Aromatic Diamidines:** Pentamidine

**Topical / Local Agents**
*   Intralesional Sodium stibogluconate
*   Topical Paromomycin (15% ointment)

---

### Detailed Pharmacology of Major Antileishmanial Drugs

#### 1. Liposomal Amphotericin B (L-AMB)
Currently the drug of choice and highly effective for [[Visceral leishmaniasis]] (Kala-azar), particularly in areas with high resistance to antimonials.
*   **Mechanism of Action:** Binds preferentially to [[Antimicrobial action - Anti Microbial Agents that act on cell membrane|ergosterol]] precursors in the parasitic [[cell membrane]], forming pores that alter permeability and allow lethal ion leakage. The liposomal formulation specifically targets circulating macrophages and the reticuloendothelial system (spleen, liver) where the amastigotes survive.
*   **Pharmacokinetics:** Administered via IV infusion. The liposomal delivery significantly reduces accumulation in the kidneys compared to Amphotericin B deoxycholate.
*   **Dosing Regimens:** Can be administered as a total dose of 15 mg/kg given over 3–5 days, or even as a highly effective 10 mg/kg single-dose infusion.
*   **Adverse Effects:** 
    *   Nephrotoxicity (reduced with liposomal form)
    *   [[Hypokalemia]]
    *   Infusion-related reactions (chills, fever, rigors)

#### 2. Miltefosine
A major breakthrough as the **first orally active drug** for visceral leishmaniasis, [[cutaneous leishmaniasis]], and mucocutaneous leishmaniasis.
*   **Mechanism of Action:** Exact mechanism is partially unknown, but it interacts with phospholipids and sterols in the parasitic cell membrane and induces [[apoptosis]]. It also affects parasite lipid metabolism.
*   **Pharmacokinetics:** Excellent oral absorption. Very long terminal half-life (~4 weeks).
*   **Adverse Effects:** 
    *   **Gastrointestinal:** Nausea, vomiting, diarrhea (occurs in >50% but resolves with continued use).
    *   **Hepatic & Renal:** Reversible elevation of hepatic transaminases and serum creatinine.
*   **Contraindications:** **Highly teratogenic**. Strictly contraindicated in pregnancy. Female patients of childbearing age must use effective contraception during therapy and for at least 3 months post-therapy.

#### 3. Paromomycin
An aminoglycoside antibiotic that acts as an effective, lower-cost alternative for visceral leishmaniasis. 
*   **Mechanism of Action:** Inhibits protein synthesis in the parasite. 
*   **Clinical Use:** Used via deep IM injection for 21 days for visceral leishmaniasis (highly effective in antimonial-resistant cases). Also used as a 15% topical ointment for cutaneous leishmaniasis.
*   **Adverse Effects:** Injection site pain, mild [[ototoxicity]], reversible nephrotoxicity, and elevation of liver enzymes. 

#### 4. Sodium Stibogluconate (SSG)
A traditional pentavalent antimonial compound previously used as first-line therapy.
*   **Mechanism of Action:** Acts as a prodrug. It is reduced inside macrophages to a highly toxic trivalent antimonial compound. This promotes the efflux of [[glutathione]] and other reduced thiols from the parasite, exposing it to lethal oxidative damage. It also inhibits glycolytic and fatty acid oxidation pathways.
*   **Current Status:** Widespread resistance (especially in India/Bihar) has rendered it obsolete in many endemic regions. Still used in parts of East Africa and South America.
*   **Adverse Effects:** 
    *   Severe injection site pain, sterile abscesses.
    *   [[Acute Pancreatitis|Pancreatitis]], elevated liver enzymes.
    *   Myalgias and arthralgias.
    *   Cardiac toxicity: QT prolongation and life-threatening [[cardiac arrhythmias]].

---

### Mnemonic for Antileishmanial Drugs
To remember the core therapies for Leishmaniasis, use the mnemonic **MAPS**:
*   **M** - Miltefosine (Oral, teratogenic)
*   **A** - Amphotericin B (Liposomal, drug of choice)
*   **P** - Paromomycin (Aminoglycoside, IM or topical)
*   **S** - Sodium stibogluconate (Antimonial, high resistance, cardiotoxic)

---

### Treatment Approaches by Clinical Syndrome

| Clinical Syndrome | Presentation | Preferred Treatment | Alternative/Adjuncts |
| :--- | :--- | :--- | :--- |
| **Visceral Leishmaniasis (Kala-azar)** | Hepatosplenomegaly, fever, pancytopenia, weight loss. Fatal if untreated. | Liposomal Amphotericin B (IV) OR Miltefosine (Oral for 28 days) | Paromomycin (IM for 21 days), Amphotericin B deoxycholate. Combination therapies are used to prevent resistance. |
| **Cutaneous Leishmaniasis** | Localized skin ulcers and nodules at the bite site. | Topical Paromomycin (15% ointment), Local Cryotherapy, Intralesional Sodium stibogluconate. | Oral Miltefosine or Oral Azoles (Fluconazole) for severe/multiple lesions. |
| **Mucocutaneous Leishmaniasis** | Destructive lesions of the nasopharyngeal mucosa. | Systemic therapy with Liposomal Amphotericin B or Oral Miltefosine. | Systemic Sodium stibogluconate. |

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
