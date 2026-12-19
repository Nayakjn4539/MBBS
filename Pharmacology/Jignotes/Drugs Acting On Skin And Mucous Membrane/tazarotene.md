---
status: pending
tags: []
subject: Pharmacology
topic: Drugs Acting On Skin And Mucous Membrane
up: 1349
---

# tazarotene

### Tazarotene: Pharmacological Profile
*Clinical Disclaimer: Specific pharmacological details regarding Tazarotene are derived from external medical expertise and should be independently verified. General principles regarding topical administration, skin absorption, and the retinoid drug class are directly supported by the provided texts.*

#### Mechanism of Action (Pharmacodynamics)
*   **Class Mechanism**: Isotretinoin exert their biological effects predominantly by interacting with specific intracellular nuclear receptors. Activation of these receptors modulates gene transcription, leading to targeted differentiation in the mechanisms of gene transrepression and transactivation.
*   **Receptor Targets**: The primary intracellular targets for this drug class include the retinoic acid receptor (RAR) and the retinoid X receptor (RXR). 
*   **Specific Drug Action**: Tazarotene is a third-generation, receptor-selective, acetylenic retinoid and a prodrug. Upon application to the skin, cutaneous esterases rapidly convert it into its active metabolite, tazarotenic acid.
*   **Selectivity**: It selectively binds to RAR-$\beta$ and RAR-$\gamma$, possessing negligible affinity for RXR.
*   **Cellular Effects**: 
    *   *In [[Psoriasis]]*: Normalizes abnormal keratinocyte differentiation, diminishes cellular hyperproliferation, and downregulates the expression of inflammatory markers.
    *   *In [[Acne vulgaris]]*: Reverses abnormal follicular desquamation, exhibiting strong comedolysis and anti-inflammatory properties.

> [!warning] Diagram Alert
> Flowchart illustrating the topical application of the Tazarotene prodrug, its enzymatic hydrolysis by skin esterases into tazarotenic acid, selective binding to RAR-beta and RAR-gamma nuclear receptors, and subsequent regulation of gene transcription affecting keratinocyte proliferation.

#### Pharmacokinetics 
*   **Formulation**: Supplied as topical preparations including creams, foams, and gels designed for direct application to the skin.
*   **Absorption**: Systemic absorption is minimal (< 5%) following topical application to intact skin. However, systemic absorption occurs much more readily through abraded, burned, or denuded skin.
*   **Metabolism**: Rapidly de-esterified in the cutaneous tissue to the active tazarotenic acid.
*   **Elimination**: Both the parent drug and metabolites are cleared via biliary/fecal and renal routes. The systemic half-life is approximately 18 hours.

#### Clinical Indications
| Indication | Therapeutic Benefit |
| :--- | :--- |
| **Plaque Psoriasis** | Reduces plaque elevation, scaling, and erythema. |
| **Acne Vulgaris** | Clears existing comedones and prevents new microcomedone formation in mild-to-moderate facial acne. |
| **Photoaging** | Palliation of fine facial wrinkling, mottled hyperpigmentation, and benign epidermal atypia. |

#### Adverse Effects & Toxicity
*   **Cutaneous Reactions**: The most common adverse effects are localized to the site of application. They include erythema, pruritus, burning/stinging, skin peeling (desquamation), and severe skin dryness.
*   **Photosensitivity**: Increases patient susceptibility to ultraviolet (UV) light damage. Patients must be counseled to avoid excessive sun exposure and strictly adhere to the use of sunscreens and protective clothing.

#### Contraindications & Precautions
1.  **Pregnancy (Category X)**: Extremely teratogenic. It is strictly contraindicated in pregnant women and women of childbearing potential who are not using highly effective contraception.
2.  **Hypersensitivity**: Avoid in patients with a known allergy to the drug or its components.
3.  **Compromised Epidermal Barrier**: To minimize systemic absorption and severe local irritation, retinoids should not be applied to eczematous, severely sunburned, or deeply abraded skin.

#### Clinical Pearls
*   **Application Protocol**: Instruct patients to apply a thin layer topically once daily, typically in the evening.
*   **Synergistic Therapy**: To enhance efficacy and mitigate local retinoid-induced irritation in psoriasis treatment, it is frequently prescribed concurrently with topical [[Topical and Systemic Corticosteroids|corticosteroids]].

#### Memory Aid / Mnemonic
To remember the key high-yield facts about Tazarotene, think of **TAZ**:
*   **T**eratogenic (Pregnancy Category X - absolute contraindication!)
*   **A**cne, Anti-aging (Photoaging), and Autoimmune-mediated plaques (Psoriasis)
*   **Z**eroes in selectively on RAR-$\beta$ and RAR-$\gamma$ (nuclear receptors)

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
