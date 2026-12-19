---
status: pending
tags: []
subject: Pharmacology
topic: Drugs Acting On Skin And Mucous Membrane
up: 1350
---

# Coaltar

### Coal Tar

*Clinical Note: The provided texts document **coal tar** exclusively as a **topical preparation** utilized for the management of **[[psoriasis]]**. The comprehensive pharmacological details provided below include information from outside of the given sources, and you may want to independently verify that information.*

**Overview**
**Coal tar** is a dark, highly viscous liquid obtained as a byproduct of the destructive distillation of coal. It has been a cornerstone in dermatology for over a century, offering a highly effective and low-cost **[[Rosacea#Topical Therapy|topical therapy]]** for various chronic **inflammatory skin conditions**, most prominently **psoriasis**. 

**Mechanism of Action**
The exact pharmacological mechanism of **coal tar** remains complex due to its composition of over 10,000 different active hydrocarbon compounds. Its primary therapeutic effects rely on the following mechanisms:
*   **Antimitotic effect**: It suppresses excessive DNA synthesis and reduces the mitotic activity in the **basal layer of the epidermis**. This is essential for normalizing rapid **keratinocyte proliferation** characteristic of **psoriasis**.
*   **Anti-inflammatory action**: It reduces localized **skin inflammation** by inhibiting the synthesis and release of pro-inflammatory mediators and cytokines.
*   **Antipruritic effect**: It significantly decreases itching, functioning as a mild local anesthetic by suppressing **sensory nerve endings** in the skin.
*   **Keratolytic properties**: It promotes the shedding of thick, hyperkeratotic scales and aids in restoring normal **epidermal keratinization**.

> [!warning] Diagram Alert
> flowchart showing the dual action of coal tar on keratinocytes leading to decreased epidermal proliferation and on inflammatory cells leading to decreased cytokine release

**Clinical Indications**
**Coal tar** is formulated in various strengths (typically ranging from 1% to 20%) and is incorporated into multiple delivery vehicles such as ointments, creams, gels, shampoos, and bath solutions.
1.  **Psoriasis**: It is a major therapeutic option for chronic plaque psoriasis. It is frequently combined with **ultraviolet B phototherapy** (a classic protocol known as the **Goeckerman regimen**), which synergistically enhances lesion clearance.
2.  **[[Seborrheic dermatitis]]**: Commonly formulated as a medicated shampoo to target scalp scaling and severe dandruff.
3.  **[[Atopic dermatitis]]**: Highly useful in chronic, lichenified (thickened) stages of eczema due to its potent antipruritic and keratoplastic benefits.

**Adverse Effects**
While generally safe for long-term application, **coal tar** has several distinct side effects and cosmetic drawbacks:
*   **[[Folliculitis]]**: The heavy tar base can plug **hair follicles**, leading to inflammation or "tar acne".
*   **Photosensitivity**: It severely increases the skin's susceptibility to UV radiation. Patients must be warned about heightened risks of severe sunburns.
*   **Skin Irritation**: Can cause stinging, burning, or secondary **[[Acute Eczematous Dermatitis|contact dermatitis]]**.
*   **Staining and Odor**: It emits a strong, pungent odor and stains skin, hair (especially light-colored hair), and clothing a yellowish-brown color.
*   **Carcinogenicity**: While occupational/industrial exposure to high-dose coal tar is linked to **skin cancer**, decades of epidemiological studies have shown no significant increase in cancer risk with therapeutic topical use in dermatological patients. 

**Contraindications & Precautions**
*   **Acute Psoriasis**: Contraindicated in acute, pustular, or exudative psoriasis, as it can severely exacerbate blistering or oozing skin.
*   **Infected skin**: Should never be applied over active bacterial or viral skin lesions.
*   Avoid contact with eyes and highly sensitive mucous membranes.

### Comparison Table: Non-Steroidal Topical Agents for Psoriasis

| **Drug Class** | **Mechanism of Action** | **Major Adverse Effects** | **Key Clinical Use** |
| :--- | :--- | :--- | :--- |
| **Coal tar** | Antimitotic, antipruritic, anti-inflammatory | Folliculitis, photosensitivity, staining, odor | Chronic plaque psoriasis, Goeckerman regimen |
| **Vitamin D analogues** | Inhibits keratinocyte proliferation, promotes normal differentiation | Local irritation, rare hypercalcemia | Mild-to-moderate plaque psoriasis |
| **[[Isotretinoin\|Retinoids]]** (e.g., Tazarotene) | Modulates keratinocyte differentiation and inflammation | Severe erythema, burning, teratogenicity | Plaque psoriasis (often used with topical steroids) |

**Mnemonic to remember Coal Tar properties:**
**TAR**
*   **T**hickens skin reversal (**Antimitotic effect** reducing hyperproliferation)
*   **A**cne/folliculitis (Major side effect due to blocked follicles)
*   **R**egimen with UVB (**Goeckerman regimen**)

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
