---
status: pending
tags: []
subject: Dermatology
topic: Adverse Drug Reactions
up: 143
---

# Fixed Drug Eruption

### Fixed Drug Eruption (FDE)

#### Overview and Pathogenesis
A Fixed Drug Eruption (FDE) is a unique, distinct form of cutaneous adverse drug reaction characterized by skin lesions that repeatedly recur at the exact same anatomical site whenever the offending medication is ingested. 
*   **Mechanism:** It is primarily a [[Type IV hypersensitivity reaction]] (delayed, cell-mediated). Although immune-complex mediated reactions (Type III) and antibody-mediated cytotoxicity (Type II) have also been implicated.
*   **Pathophysiology:** Upon the first exposure to the drug, localized memory T cells are formed and reside in the skin. Subsequent exposures trigger an immediate immune response by these resident T cells exactly at the previously affected sites.
*   **Genetics:** There is an established genetic link with the HLA-B22 allele.
*   **Risk Factors:** FDEs are seen with much higher frequency in patients with [[HIV  AIDS|HIV infection]].

#### Clinical Features
*   **Incubation / Onset:** 
    *   *First Episode:* Usually occurs 7 to 10 days after starting the drug. 
    *   *Re-exposure (Re-challenge):* Symptoms typically appear rapidly, within 30 minutes to 16 hours after ingesting the drug.
*   **Morphology:**
    *   Begins as a sharply marginated, circular, dusky red or bluish macule or plaque.
    *   Evolves into an iris lesion or target lesion simulating [[erythema multiforme]]. 
    *   May develop central vesicles or bullae that subsequently rupture, leaving painful erosions.
    *   **Resolution:** Subsides leaving a characteristic, prolonged, or permanent slate-gray to dusky-brown postinflammatory hyperpigmentation. (A non-pigmenting variant does exist but is less common).
    *   **Progression:** With repeated ingestion of the offending drug, new lesions may appear alongside the old ones, occasionally eventuating into a widespread picture mimicking [[Stevens-Johnson syndrome]] (SJS).
*   **Sites of Predilection:**
    *   Mucocutaneous junctions are classically affected, especially the lips and glans penis.
    *   Can occur on any part of the body, but limbs are more frequently involved than the trunk.
    *   Oral mucosa and genital mucosa often present strictly as erosions.

> [!warning] Diagram Alert
> Illustration showing the timeline of a Fixed Drug Eruption: initial drug intake leading to a localized dusky red plaque, followed by healing with slate-gray hyperpigmentation, and immediate flare-up with central blistering at the exact same location upon drug re-exposure

#### Etiology and Implicated Agents
FDEs are generally triggered by medications taken intermittently. The specific culprits can vary by region based on prescribing habits. 

*Mnemonic to remember common FDE drugs:* **"FAST B"**
*   **F** - [[Fluroquinolones|Fluoroquinolones]], [[Fluconazole]]
*   **A** - [[Teratology and prescribing in pregnancy#Analgesics|Analgesics]] / NSAIDs ([[paracetamol]], [[pyrazolone derivatives]], naproxen, oxicams, mefenamic acid, acetylsalicylic acid)
*   **S** - [[Sulfonamides]] and Trimethoprim-sulfamethoxazole (TMP-SMX) (Responsible for the majority of genital FDEs)
*   **T** - [[Tetracyclines]]
*   **B** - [[Barbiturates]]

**Other notable causes:**
*   Phenolphthalein (often found in laxatives), [[phenytoin]], [[lamotrigine]], [[erythromycin]].
*   *Hidden Sources:* Dyes (e.g., quinoline yellow), residual antibiotics in meat products, and [[quinine]] found in tonic water. 

| **Drug Class** | **Specific Examples & Notes** |
| :--- | :--- |
| **NSAIDs & Analgesics** | Paracetamol, Oxyphenbutazone, Mefenamic acid, [[Aspirin#Aspirin\|Aspirin]]. Highly associated with FDEs on the lips. |
| **Antibiotics** | Sulfonamides, [[Cotrimoxazole\|TMP-SMX]] (most common cause on genitals), Tetracyclines, Erythromycin, [[Ampicillin]]. |
| **[[Anticonvulsants]]** | Barbiturates, Lamotrigine. |
| **Dietary / Miscellaneous** | Phenolphthalein, Quinine (tonic water), Chinese/Japanese herbal medicines. |

#### Histopathology
Biopsies are often taken during the acute stage of a recurrence. 
*   **Epidermis:** Interface dermatitis with subepidermal vesicle formation and necrotic keratinocytes. 
*   **Dermis:** Mixed superficial and deep inflammatory infiltrate composed of [[Leukocyte Classification#Neutrophils|neutrophils]], [[Neutrophil Structure and Function|eosinophils]], and mononuclear cells.
*   **Pigment:** Marked pigment incontinence (melanin dropping into the dermis), which correlates with the clinical hyperpigmentation.
*   **Pathognomonic Clue:** The combination of a normal stratum corneum (indicating an acute, rapid process) alongside chronic dermal changes from previous episodes (such as papillary dermal fibrosis and deep perivascular pigment incontinence) is virtually diagnostic of FDE.

#### Diagnosis and Investigations
Diagnosis is predominantly clinical, established by the classical history of "recurrence in situ" (lesions returning at the exact same spot) after specific drug ingestion.

| **Investigation** | **Details and Methodology** |
| :--- | :--- |
| **Patch Testing** | Highly useful. Use a drug concentration of 10-20% in petrolatum or water applied directly to a *previously reacted site* (unaffected skin will be negative). Tape-stripping the skin prior to application significantly increases the test's yield, particularly for pyrazolone derivatives. |
| **Oral Provocation Test** | The definitive confirmatory test but carries risks. It must be delayed for at least 2 weeks after the last eruption (due to a refractory period). Initial challenge should be exactly 10% of the standard therapeutic dose. *Contraindication:* Should never be performed if the patient had widespread lesions simulating SJS/TEN. |

#### Management and Treatment
1.  **Discontinuation:** Immediate withdrawal and future avoidance of the offending medication (and structurally cross-reacting drugs) is the definitive treatment.
2.  **Topical Therapy:** For mild to moderate localized cases, Corticosteroids can be used to decrease acute inflammation. 
3.  **Systemic Therapy:** For severe, highly symptomatic, or generalized cases, a short course of systemic corticosteroids may be indicated. 
4.  **Desensitization:** If the offending medication is life-saving and non-replaceable, drug desensitization protocols can be successfully attempted. 
5.  **Post-inflammatory Care:** The residual slate-gray hyperpigmentation is extremely stubborn and often takes months or years to fade, even after the drug is permanently stopped. Patients must be counseled appropriately.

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
