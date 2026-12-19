---
status: pending
tags: []
  [
    chemotherapy,
    adverse-drug-reactions,
    hand-foot-syndrome,
    flagellate-dermatitis,
    anagen-effluvium,
    acneiform-eruption,
    hyperpigmentation,
  ]
subject: Dermatology
topic: Adverse Drug Reactions
up: 148
---

# Chemotherapy-Induced Dermatoses

Chemotherapeutic agents produce a variety of distinct and recognizable cutaneous adverse reactions due to their effects on rapidly dividing cells, sweat glands, blood vessels, and melanocytes.

#### 1. Chemotherapy-Induced Acral Erythema

Also referred to as palmoplantar erythrodysesthesia syndrome or hand-foot syndrome.

- **Causative Agents:** [[5-fluorouracil]] (5-FU), [[doxorubicin]] (including high-dose liposomal doxorubicin), `cytosine arabinoside, [[docetaxel]], and `capecitabine.
  - _Mnemonic:_ **5 CAD** (5-FU, Cytosine arabinoside, Adriamycin/Doxorubicin, Docetaxel/Capecitabine).
- **Pathogenesis:** The condition is a direct toxic effect of the `chemotherapeutic agents on the skin. The high concentration of `sweat glands on the palms and soles concentrates these agents, leading to localized toxicity. With `pegylated liposomal doxorubicin, the drug specifically localizes to the sweat glands, which act as the delivery mechanism to the skin surface.
- **Clinical Presentation:**
  - Dose-dependent onset that can appear days to months after starting therapy.
  - Presents as painful acral erythema and edema, which may evolve into a fixed `erythrodysesthesia.
  - A concurrent flexural eruption in the `groin and `axilla may occur due to sweat gland drug accumulation in these areas.
- **Associated Conditions:** Neutrophilic eccrine hidradenitis and `syringometaplasia can be induced by the same agents, confirming the `eccrine glands as a unique target.
- **Histopathology:** Findings are nonspecific and demonstrate `necrotic keratinocytes and vacuolar changes along the `basal cell layer. It can be difficult to distinguish histologically from `acute graft-versus-host disease (GVHD), so clinical correlation (e.g., GI or liver findings in GVHD) is necessary.
- **Management:**
  - Local supportive care: cold compresses, extremity elevation, and cooling the hands during infusion.
  - Dose schedule modification.
  - Oral [[Vitamin B6|pyridoxine]] (100-150 mg daily) significantly decreases the pain associated with 5-FU-induced acral erythema.

#### 2. Chemotherapy-Induced Dyspigmentation

Various chemotherapeutic drug classes, particularly `antibiotics (bleomycin, doxorubicin) and [[alkylating agents]] (cyclophosphamide, busulfan), trigger distinct pigmentary alterations.

| **Clinical Syndrome**                            | **Causative Agent(s)**                                                | **Characteristics & Pathogenesis**                                                                                                                                                                                   |
| :----------------------------------------------- | :-------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Flagellate dermatitis**                    | `Bleomycin                                                            | Presents as a whip-like, diffuse, highly pruritic [[Atopic Dermatitis\|dermatitis]] on the trunk and extremities that heals with marked `hyperpigmentation. Driven by a localized `hydrolase deficiency in the skin. |
| **Serpentine supravenous hyperpigmentation**     | IV `5-fluorouracil`, [[cyclophosphamide]], `docetaxel`, `doxorubicin` | Snake-like/linear hyperpigmentation overlying the sites of cutaneous veins used for infusion. Results from `endothelial injury and subsequent `subclinical thrombophlebitis.                                     |
| **Diffuse Mucocutaneous Hyperpigmentation**      | `Doxorubicin`, `Hydroxyurea                                           | Marked dark hyperpigmentation of the [[Nail#Nails\|nails]], `skin, and [[tongue]]. Similar in pattern to zidovudine-associated pigmentation.                                                                         |
| **Transverse nail bands**                        | `Cyclophosphamide`, `Bleomycin`, `5-fluorouracil`                     | Dark transverse banding across the `nail plate or diffuse proximal nail hyperpigmentation.                                                                                                                           |
| **Diffuse / Photoaccentuated Hyperpigmentation** | [[Busulfan]], `5-fluorouracil`                                        | Widespread skin darkening that may worsen with sun exposure.                                                                                                                                                         |
| **Paradoxic Hyperpigmentation**                  | [[Imatinib]]                                                          | Causes paradoxic darkening of the `skin`, `nails`, and [[hair]].                                                                                                                                                     |
| **Eruptive melanocytic nevi**                    | [[Sorafenib]]                                                         | Eruptive nevi and `lentigines with a predilection for acral surfaces.                                                                                                                                                |

#### 3. Hair Loss: Anagen Effluvium

- **Pathophysiology:** Chemotherapy (especially [[antimetabolites]], `alkylating agents`, and `mitotic inhibitors) acts on rapidly dividing cells, leading to a temporary shutdown of [[mitosis]] in the `hair matrix. This causes an abrupt transition to `dystrophic anagen and subsequent hair shaft fracture.
- **Causative Agents:** Severe loss is classically seen with `doxorubicin`, [[nitrosoureas]], and `cyclophosphamide`.
- **Clinical Presentation:** Severe, diffuse hair loss typically occurring 1-2 months after the initiation of high-dose therapy. Only anagen hairs are affected; the 10% of hairs in the `telogen phase are spared. [[Trichograms]] will reveal tapered fractures resulting from shaft thinning (`Pohl-Pinkus constrictions).
- **Prognosis:** The [[Alopecia Areata|alopecia]] is typically reversible once the medication is stopped, though permanent alopecia is a rare possibility.

#### 4. Targeted Therapy: Acneiform Eruptions

- **Pathophysiology:** Cancer therapies targeting cellular pathways, specifically epidermal growth factor receptor inhibitors (EGFR inhibitors) including [[monoclonal antibodies]] and `tyrosine kinase inhibitors, cause significant cutaneous toxicities.
- **Clinical Presentation:** A sudden outcropping of [[folliculitis]] or an `acneiform eruption occurs in the vast majority of treated patients.
- **Management:** Because this reaction can be severe enough to require dose modification, prophylactic treatment with oral [[minocycline]] and topical `benzoyl peroxide is frequently initiated at the start of the cancer therapy.

> [!warning] Diagram Alert
> Flowchart illustrating the mechanisms of chemotherapy-induced dermatoses, dividing into direct cellular toxicity (Anagen Effluvium, Hand-Foot Syndrome) versus targeted receptor inhibition (EGFR-inhibitor acneiform eruptions)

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
