---
status: pending
tags: []
subject: Pharmacology
topic: Drugs Acting On Skin And Mucous Membrane
up: 1340
---

# Emollients

*(Note: The detailed pharmacological breakdown of dermatological emollients is derived from external medical knowledge outside the provided materials, which you may want to independently verify, as the provided texts primarily discuss other classes of topical agents.)*

**Definition:**
Emollients are therapeutic, non-cosmetic moisturizing preparations applied topically to soothe, hydrate, and protect the skin. They are the cornerstone of management for dry, scaling, and inflammatory skin conditions.

### Mechanism of Action
*   **Occlusion:** They form an oily, hydrophobic film over the stratum corneum, which physically blocks transepidermal water loss (TEWL). This traps endogenous moisture within the superficial layers of the skin.
*   **Barrier Repair:** They fill the micro-crevices between desquamating corneocytes, smoothing the skin surface and restoring the structural integrity of the epidermal barrier.
*   **Hydration:** Formulations containing humectants actively draw water from the deeper dermis (and from humid environments) into the [[epidermis]].

> [!warning] Diagram Alert
> Cross-section of the epidermis showing the stratum corneum with and without an applied layer of emollient, demonstrating the prevention of transepidermal water loss (TEWL) and barrier restoration.

### Classification of Emollients 

**Mnemonic:** Think of **"CHO"** to remember how emollients work:
*   **C**oat the skin $\rightarrow$ **Occlusives**
*   **H**ydrate by pulling water $\rightarrow$ **Humectants**
*   **O**rganize the barrier $\rightarrow$ **Lipid Replenishers**

| Category | Mechanism | Examples |
| :--- | :--- | :--- |
| **Occlusives** | Create a physical, hydrophobic barrier over the skin to prevent water evaporation. | White soft paraffin, [[Liquid paraffin]], Petroleum jelly, Lanolin |
| **Humectants** | Hydrophilic substances that attract and bind water molecules into the stratum corneum. | Urea, Glycerin (Glycerol), Propylene glycol, [[Metabolic Acidosis\|Lactic acid]] |
| **Lipid Replenishers** | Provide essential physiological lipids to directly rebuild the defective skin barrier. | Ceramides, [[Cholesterol]], Linoleic acid |

### Common Formulations
The choice of formulation depends on the severity of skin dryness, the anatomical site of application, and patient compliance.

*   **Ointments:** 
    *   *Properties:* High lipid content, greasy, highly occlusive. 
    *   *Best for:* Very dry, thick, or scaling skin (e.g., chronic [[Acute Eczematous Dermatitis|eczema]], [[psoriasis]]). 
    *   *Drawback:* Poor cosmetic acceptability, can be messy and stain clothes.
*   **Creams:** 
    *   *Properties:* Emulsions of oil and water. 
    *   *Best for:* Daytime use; less greasy, easier to spread, and cosmetically more acceptable.
*   **Lotions:** 
    *   *Properties:* High water content, spread very easily, mildly cooling. 
    *   *Best for:* Hairy areas (e.g., scalp) or covering large surface areas. Least occlusive.
*   **Bath Additives and Soap Substitutes:** 
    *   *Properties:* Lipid-containing washes. 
    *   *Best for:* Cleansing without stripping the natural skin lipids (unlike standard alkaline soaps).

### Therapeutic Indications
*   **[[Atopic dermatitis]] (Eczema):** Used as first-line, continuous background therapy to prevent flares and reduce the required dosage of topical [[glucocorticoids]].
*   **Psoriasis:** Helps to soften hyperkeratotic plaques and reduce scaling, often used as an adjunct to [[keratolytics]] like salicylic acid.
*   **[[Ichthyosis]]:** Manages severe, fish-like scaling and hyperkeratosis.
*   **Xerosis (Dry Skin):** Prevents fissuring and relieves pruritus associated with aging, frequent bathing, or environmental drying.
*   **Toxicity Prevention:** Used to keep skin well-moisturized to prevent or manage desquamation associated with certain systemic treatments (e.g., [[antimetabolites]] in cancer chemotherapy).

### Adverse Effects
While generally safe and pharmacologically inert, topical emollients can occasionally cause local issues:
1.  **[[Folliculitis]]:** Heavy, greasy ointments can occlude hair follicles, leading to localized bacterial infections.
2.  **Contact dermatitis:** Allergic or irritant reactions are rarely caused by the lipid base itself; they usually occur due to excipients, preservatives (e.g., parabens), or fragrances in creams and lotions.
3.  **Acne Exacerbation:** Heavy occlusives can be comedogenic.
4.  **Fire Hazard:** Clothing, bedding, or dressings soaked in paraffin-based emollients become highly flammable.
5.  **Slipping Risk:** Bath emollients coat bathtubs and showers, posing a significant fall hazard, particularly for the elderly.

### Application Guidelines for Patients
*   **Frequency:** Apply liberally and frequently (ideally 3-4 times a day or more).
*   **Timing ("Soak and Seal"):** Best applied immediately after bathing or showering (within 3 minutes) while the skin is still damp to trap the absorbed moisture.
*   **Technique:** Smooth the emollient gently in the direction of hair growth to minimize the risk of developing folliculitis. Avoid vigorous rubbing.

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
