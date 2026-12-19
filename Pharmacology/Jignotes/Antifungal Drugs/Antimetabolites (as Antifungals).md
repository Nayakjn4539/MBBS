---
status: pending
tags: []
subject: Pharmacology
topic: Antifungal Drugs
up: 1063
---

# Antimetabolites (as Antifungals)

### Overview of Antimetabolite Antifungals
The primary drug in the class of antimetabolite antifungals is [[Flucytosine]] (also known as 5-fluorocytosine or 5-FC). It is a fluorinated pyrimidine analog that acts as a synthetic antimycotic agent. Because fungi can rapidly develop resistance to it when used as monotherapy, it is almost exclusively utilized in combination therapies, particularly with [[Amphotericin B]].

### Mechanism of Action
Flucytosine is a prodrug that relies on fungal-specific enzymes for its activation, which contributes to its selective toxicity.
1. **Cellular Entry:** Flucytosine enters the fungal cell actively via the fungal-specific enzyme cytosine permease.
2. **Intracellular Conversion:** Once inside, it is deaminated by cytosine deaminase to the active antimetabolite [[5-fluorouracil]] (5-FU). *Note: Human cells lack significant amounts of this enzyme, protecting them from massive systemic toxicity.*
3. **Disruption of DNA and RNA Synthesis:** 
    * 5-fluorouracil is converted into 5-fluorodeoxyuridine monophosphate (5-FdUMP) and fluorouridine triphosphate (FUTP).
    * **DNA Synthesis Inhibition:** 5-FdUMP acts as a potent competitive inhibitor of thymidylate synthase, halting the production of thymidine, which completely starves the fungal cell of the essential nucleotides required for fungal DNA synthesis.
    * **RNA Synthesis Inhibition:** FUTP is mistakenly incorporated into fungal RNA, causing defective translation and disrupting protein synthesis.

> [!warning] Diagram Alert
> Flowchart showing the cellular entry of flucytosine via cytosine permease, its intracellular conversion to 5-fluorouracil by cytosine deaminase, and the subsequent dual blockade of thymidylate synthase (inhibiting DNA synthesis) and incorporation into RNA (inhibiting protein synthesis)

### Antifungal Spectrum
Flucytosine has a distinct, narrow spectrum of activity restricted mostly to specific yeasts and fungi:
*   *[[Cryptococcus neoformans]]*
*   *Candida species*
*   *Chromoblastomyces* (the causative agents of [[chromoblastomycosis]])

### Clinical Uses & Synergism
Because monotherapy rapidly leads to [[drug resistance]] (due to mutations in cytosine permease or cytosine deaminase), Flucytosine is almost exclusively used in combined regimens. 

**Drug of Choice Combination:** 
Flucytosine + Amphotericin B is the gold-standard induction therapy for **[[Cryptococcal meningitis]]** (especially in [[HIV  AIDS|HIV/AIDS]] and other immunocompromised patients).

**Advantages of the Flucytosine + Amphotericin B Combination:**
*   **Supra-additive Action (Synergy):** Amphotericin B damages the fungal cell membrane, thereby increasing the cellular permeability and facilitating the entry of more Flucytosine into the fungus.
*   **Reduced Toxicity:** Allows for a lower effective dose of the highly toxic Amphotericin B.
*   **Faster Clearance:** Produces a rapid culture conversion (cultures become negative faster).
*   **Reduced Treatment Duration:** Shortens the overall duration of the required induction therapy.
*   **Resistance Prevention:** Significantly lowers the chance for the emergence of fungal resistance.

### Pharmacokinetics and Dosage

| Pharmacokinetic Parameter | Description |
| :--- | :--- |
| **Absorption** | Well-absorbed after oral administration. |
| **Distribution** | Widely distributed throughout body tissues and fluids. *Crucially, it achieves excellent penetration into the [[cerebrospinal fluid]] (CSF)*, making it highly effective for fungal meningeal infections. |
| **Metabolism & Excretion** | Mostly excreted unchanged via the kidneys in the urine. |
| **Dosage Adjustments** | Because it is renally cleared, extreme caution and **strict dose reduction** are required in patients with renal impairment (especially since it is co-administered with nephrotoxic Amphotericin B). |

**Standard Dosing:**
*   **Oral:** 50–150 mg/kg/day divided into 4 doses (administered at 6-hour intervals).

### Adverse Effects
The toxicity of Flucytosine often stems from the conversion of a small amount of the drug into toxic 5-fluorouracil by the intestinal flora.
*   **Bone Marrow Suppression:** The most severe and dose-limiting toxicity. It presents as [[Definition and Classification of Anemia|anemia]], [[neutropenia]], and [[Drug Induced Thrombocytopenia\|thrombocytopenia]]. It is mostly reversible upon discontinuation.
*   **Gastrointestinal Disturbances:** Nausea, vomiting, abdominal pain, and severe [[Epidemiology & control of acute diarrheal disease|diarrhea]].
*   **Hepatotoxicity:** Mild to moderate elevation of hepatic transaminases.

> **Mnemonic for Flucytosine (5-FC):**
> Think of **5-FC**:
> **F** - **F**ungal meningitis (Used for *Cryptococcus*)
> **C** - **C**andida & **C**hromoblastomycosis (Spectrum)
> **F** - **F**ive-**F**luorouracil (Active metabolite)
> **C** - **C**ytopenias (Bone marrow suppression as major side effect)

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
