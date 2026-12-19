---
status: pending
tags: []
subject: Pharmacology
topic: Drugs Acting On Skin And Mucous Membrane
up: 1353
---
# Drugs for Acne Vulgaris

### Pathophysiology of Acne Vulgaris
[[Acne vulgaris]] is a highly common skin disorder primarily affecting individuals aged 12 to 24 years, closely coinciding with an increase in androgen production. The pathogenesis involves multiple components:
1.  **Increased Sebum Production**: Triggered by androgens acting on the [[sebaceous glands]].
2.  **Bacterial Proliferation**: The excess sebum acts as a nutrient medium for the proliferation of *Propionibacterium acnes* (*P. acnes*).
3.  **Inflammation**: The bacterial overgrowth triggers an inflammatory cascade, forming pustules or papules. 
4.  **Follicular Rupture**: Progression can lead to the rupture of the follicular wall, resulting in inflamed, painful nodules and cysts.

> [!warning] Diagram Alert
> flowchart showing the stepwise approach to acne vulgaris treatment from mild to severe utilizing topical and systemic agents

---

### Classification of Anti-Acne Drugs

| Category | Drug Classes | Examples |
| :--- | :--- | :--- |
| **Topical Agents** | [[Isotretinoin\|Retinoids]] | [[Tretinoin]], Adapalene, [[Tazarotene]], Alitretinoin |
| | Antimicrobials | Benzoyl peroxide |
| | Topical Antibiotics | [[Clindamycin]], [[Erythromycin]], Nadifloxacin |
| | Other Topical Acids | Salicylic acid, [[Azelaic acid]] |
| **Systemic Agents** | Oral Antibiotics | [[Doxycycline]], [[Minocycline]], Erythromycin, [[Azithromycin]] |
| | Systemic Retinoids | Isotretinoin, Acitretin, Etretinate |
| | Androgen antagonists | Co-cyprindiol (Cyproterone acetate + Ethinylestradiol) |

> **Mnemonic for Topical Acne Drugs: BART**
> **B** - Benzoyl peroxide
> **A** - Antibiotics (Topical)
> **R** - Retinoids
> **T** - Topical Acids (Salicylic acid, Azelaic acid)

---

### Topical Therapy (Mild to Moderate Acne)

Topical agents are the first line of defense for non-inflammatory and mild-to-moderate inflammatory acne. 

#### 1. Benzoyl peroxide
*   **Mechanism of Action**: It gradually liberates free oxygen radicals in the presence of water, which effectively kills the anaerobic *Propionibacterium acnes*. It also possesses mild keratolytic and comedolytic properties, inducing desquamation, shedding of comedones, and reducing irritant fatty acids in the sebum. 
*   **Clinical Advantage**: *P. acnes* does not develop resistance to Benzoyl peroxide.
*   **Adverse Effects**: Excessive dryness, marked scaling, localized erythema, and contact sensitization. **Important patient counseling point:** It can bleach hair and colored fabrics. Contact with eyes and mucous membranes must be avoided.

#### 2. Topical Retinoids
*   **Examples**: Tretinoin, Adapalene, Tazarotene.
*   **Mechanism**: These Vitamin A derivatives normalize follicular desquamation, prevent the formation of new microcomedones, and promote the clearing of existing comedones. 
*   **Use**: Essential for both comedonal and inflammatory acne. 

#### 3. Topical Antibiotics
*   **Examples**: Clindamycin (1% gel/solution), Erythromycin (3% cream/lotion), Nadifloxacin.
*   **Mechanism**: Target the bacterial load of *P. acnes* while also exerting anti-inflammatory effects.
*   **Clinical Pearl**: To prevent bacterial resistance, topical antibiotics should *rarely* be used as monotherapy. They are almost always combined with Benzoyl peroxide or topical Retinoids.

#### 4. Other Topical Agents
*   **Salicylic acid**: A mild keratolytic agent that helps unclog pores.
*   **Azelaic acid**: Possesses both antimicrobial and comedolytic properties; particularly useful in patients who also suffer from post-inflammatory hyperpigmentation.

---

### Systemic Therapy (Moderate to Severe Acne)

Systemic agents are reserved for inflammatory, nodulocystic, or scarring acne that fails to respond to topical therapies.

#### 1. Oral Antibiotics
*   **Examples**: Minocycline, Doxycycline, Erythromycin, Azithromycin.
*   **Mechanism**: In addition to their direct antibacterial effects against *P. acnes*, antibiotics—especially the [[tetracyclines]] (like Minocycline and Doxycycline)—exert significant intrinsic anti-inflammatory properties by inhibiting neutrophil chemotaxis and pro-inflammatory cytokines.
*   **Adverse Effects**: Gastrointestinal disturbances, photosensitivity (prominent with Doxycycline), and risk of systemic bacterial resistance.

#### 2. Systemic Retinoids
*   **Example**: Isotretinoin.
*   **Mechanism**: The most potent agent available for severe, nodulocystic, or recalcitrant Acne vulgaris. It drastically reduces sebum production, shrinks sebaceous glands, normalizes follicular keratinization, and indirectly decreases *P. acnes* colonization.
*   **Adverse Effects & Warnings**: 
    *   **Teratogenicity**: Absolute contraindication in pregnancy. Women of childbearing age must adhere to strict contraceptive protocols (often requiring two forms of birth control).
    *   **Mucocutaneous**: Severe dry skin, cheilitis (dry lips), dry eyes, and epistaxis.
    *   **Systemic**: Hyperlipidemia (elevated triglycerides), hepatotoxicity (requires baseline and periodic LFT monitoring), and musculoskeletal pain.

> **Mnemonic for Isotretinoin Contraindication:** 
> **ISO** = **I** **S**o **O**ppose pregnancy (Highly Teratogenic!)

#### 3. Hormonal Therapy
*   **Example**: Androgen antagonists such as Co-cyprindiol.
*   **Use**: Highly effective for females with moderate-to-severe acne, especially those exhibiting signs of hyperandrogenism or conditions like Polycystic Ovary Syndrome (PCOS). These counteract the sebum-stimulating effects of endogenous androgens.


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
