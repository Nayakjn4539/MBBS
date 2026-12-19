---
status: pending
tags: []
subject: Pharmacology
topic: Antifungal Drugs
up: 1079
---

# Terbinafine

### Terbinafine: Overview
Terbinafine is a synthetic antifungal agent belonging to the allylamine class. It is highly effective in treating superficial fungal infections, particularly those involving the skin, [[hair]], and [[Nail#Nails|nails]], owing to its unique pharmacokinetic ability to concentrate in [[Keratinocytes|keratin]].

### Mechanism of Action
*   **Target Enzyme:** Terbinafine specifically inhibits the fungal enzyme squalene epoxidase.
*   **Biochemical Effect:** This inhibition prevents the conversion of squalene to lanosterol, thereby reducing the biosynthesis of [[Antimicrobial action - Anti Microbial Agents that act on cell membrane|ergosterol]], which is a critical component of the fungal cell membrane.
*   **Fungicidal Action:** The depletion of ergosterol combined with the intracellular accumulation of toxic squalene products ultimately leads to fungal cell death, making it a fungicidal agent.

> [!warning] Diagram Alert
> flowchart showing the mechanism of action of terbinafine inhibiting squalene epoxidase and preventing ergosterol synthesis

### Antimicrobial Spectrum
Terbinafine possesses broad-spectrum and highly potent fungicidal activity against:
*   **Dermatophytes:** Including *Trichophyton*, *Microsporum*, and *Epidermophyton* species.
*   **Yeasts:** Effective against *[[Candida Albicans|Candida]]* species.

### Pharmacokinetics (ADME)

| Pharmacokinetic Phase | Characteristics |
| :--- | :--- |
| **Absorption** | Well absorbed following oral administration. However, systemic bioavailability is limited to approximately 40% due to extensive hepatic first-pass metabolism. |
| **Distribution** | Highly lipophilic and keratophilic. It extensively binds to [[plasma proteins]] (>99%) and preferentially accumulates in fat, skin, and nails. |
| **Metabolism** | Undergoes extensive metabolism in the liver. |
| **Excretion & Half-life** | The initial half-life is approximately 12 hours. Upon reaching steady state, the terminal half-life extends massively to 200-400 hours due to slow release from tissue compartments like keratin and adipose tissue. |

### Clinical Uses and Dosage
Terbinafine is considered the most effective treatment for dermatophyte-induced [[onychomycosis]] and is heavily utilized for various cutaneous mycoses. 

*   **Onychomycosis (Fungal nail infection):** 
    *   *Standard Dose:* 250 mg once daily. 
    *   *Duration:* 6 weeks for fingernails; 12 weeks for toenails. 
    *   *Pulsed Dosing:* Alternatively, 500 mg daily for 1 week per month for 3 months.
*   **Dermatophytosis:** highly effective for [[tinea capitis]] (scalp ringworm) and is used off-label for ringworm elsewhere on the body (such as [[tinea corporis]], [[tinea cruris]], and [[tinea pedis]]). 
*   **Other Fungal Infections:** Orally effective for pityriasis and [[candidiasis]].

### Adverse Effects
Terbinafine is generally well-tolerated, but adverse effects can occur.

**Common and Mild Effects:**
*   Gastrointestinal disturbances (nausea, diarrhea, distress)
*   Headache
*   Skin rashes

**Rare but Severe Effects:**
*   Fatal [[Alcohol Toxicity|hepatotoxicity]]
*   Severe [[neutropenia]]
*   Severe cutaneous adverse reactions, including [[Stevens-Johnson syndrome]] and [[toxic epidermal necrolysis]]

### Contraindications & Precautions
*   **Hepatic and Renal Impairment:** Not recommended in patients with marked azotemia (severe renal impairment) or hepatic failure.
*   **Pregnancy:** Systemic terbinafine therapy for non-urgent conditions like onychomycosis should be postponed until after pregnancy is complete. 

### Drug Interactions

| Interacting Drug | Interaction Mechanism & Clinical Consequence |
| :--- | :--- |
| **[[Rifampin]]** | Acts as an enzyme inducer; decreases plasma terbinafine concentrations. |
| **[[Cimetidine]]** | Acts as an enzyme inhibitor; increases plasma terbinafine concentrations. |

### Mnemonic
To easily remember the key features of Terbinafine, think of the word **TOES**:
*   **T** - **T**reats **T**oenail fungus (onychomycosis) as the drug of choice.
*   **O** - **O**nly 40% bioavailability due to extensive hepatic first-pass metabolism.
*   **E** - **E**poxidase inhibitor (blocks squalene epoxidase).
*   **S** - **S**kin, fat, and nail accumulation (highly keratophilic).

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
