---
status: pending
tags: []
subject: Pharmacology
topic: Drugs Acting On Skin And Mucous Membrane
up: 1344
---

# Keratolytics

*Note: The provided sources primarily mention keratolytics and specific drugs like salicylic acid and topical tar in their index sections and chapter outlines without providing the detailed text. The following comprehensive medical notes are drawn from general medical pharmacology knowledge to fully address your query. You may want to independently verify this information.*

> [!warning] Diagram Alert
> Flowchart illustrating the mechanism of action of keratolytics showing disruption of desmosomes, increased hydration, and subsequent shedding of the stratum corneum

### Definition and Overview
Keratolytics are pharmacological agents applied topically to the skin to soften, loosen, and facilitate the shedding (desquamation) of the outer layer of the skin, known as the stratum corneum. They are the cornerstone of therapy for various hyperkeratotic disorders characterized by abnormal thickening and scaling of the epidermis.

### Mechanism of Action
While specific mechanisms vary by agent, the general pharmacological principles include:
1. **Disruption of Intercellular Bonds:** Breaking down desmosomes and intercellular cement that hold corneocytes together.
2. **Hydration:** Exerting a hygroscopic effect, pulling moisture into the stratum corneum, leading to cellular swelling and maceration.
3. **pH Alteration:** Lowering the local skin pH, which optimizes the activity of endogenous proteolytic enzymes responsible for natural exfoliation.

---

### Mnemonic for Major Keratolytics
To easily remember the core keratolytic agents, remember that **SURS** helps shed the skin!
* **S** – Salicylic acid
* **U** – Urea
* **R** – Resorcinol
* **S** – [[Sulfur]] 

*(Note: Other important agents include Coal tar, Alpha-hydroxy acids, and topical Isotretinoin)*

---

### Pharmacological Profile of Major Agents

#### 1. Salicylic Acid
* **Mechanism:** A beta-hydroxy acid that acts as a potent comedolytic and keratolytic agent. It solubilizes the intercellular cement, reducing corneocyte adhesion. It is highly lipid-soluble, allowing it to penetrate sebum-filled follicles.
* **Concentration-Dependent Effects:**
  * **1–2%:** Acts as a keratoplastic agent (normalizes keratinization).
  * **3–6%:** Acts as a true keratolytic (used for [[acne vulgaris]] and [[psoriasis]]).
  * **10–40%:** Acts as a caustic/destructive agent (used for warts, corns, and calluses).
* **Adverse Effects:** Local irritation, burning, and peeling. Application over large body surface areas, especially in children, can lead to systemic absorption causing salicylism (characterized by [[tinnitus]], nausea, vomiting, confusion, and hyperventilation).

#### 2. Urea
* **Mechanism:** At lower concentrations (10-20%), it acts as a humectant, drawing moisture into the stratum corneum. At higher concentrations (20-50%), it breaks hydrogen bonds in [[Keratinocytes|keratin]] proteins, acting as a strong keratolytic.
* **Therapeutic Uses:** [[Ichthyosis]], hyperkeratosis, severe dry skin, and chemical avulsion of diseased nails (e.g., in [[onychomycosis]]).
* **Adverse Effects:** Transient stinging, mild erythema, and burning sensation upon application to fissured skin.

#### 3. Coal Tar
* **Mechanism:** Suppresses DNA synthesis, thereby reducing mitotic activity in the basal layer of the [[epidermis]]. It possesses keratolytic, antipruritic, and anti-inflammatory properties.
* **Therapeutic Uses:** Chronic plaque psoriasis and [[seborrheic dermatitis]].
* **Adverse Effects:** [[Folliculitis]], phototoxicity (increased sensitivity to UV light), unpleasant odor, and staining of skin and clothing.

#### 4. Sulfur
* **Mechanism:** Reacts with cysteine in the skin to form hydrogen sulfide, which breaks down keratin and exerts mild keratolytic, antibacterial, and antifungal actions.
* **Therapeutic Uses:** Acne vulgaris, [[rosacea]], and [[scabies]]. Often combined with salicylic acid to enhance efficacy.
* **Adverse Effects:** Local dryness, distinctive foul odor, and staining of metals/jewelry.

#### 5. Resorcinol
* **Mechanism:** A phenol derivative that disrupts hydrogen bonds in keratin and possesses mild antiseptic properties.
* **Therapeutic Uses:** Used in combination therapies for acne vulgaris and dandruff.
* **Adverse Effects:** Can cause brown discoloration of light-colored hair and skin irritation.

#### 6. Topical Retinoids (e.g., [[Tretinoin]], Adapalene, [[Tazarotene]])
* **Mechanism:** Bind to nuclear retinoic acid receptors (RARs), altering gene transcription. They normalize abnormal desquamation of the follicular epithelium and prevent the formation of microcomedones.
* **Therapeutic Uses:** First-line therapy for comedonal acne vulgaris, photoaging, and localized psoriasis.
* **Adverse Effects:** Initial flare-up of acne, severe erythema, peeling, and marked photosensitivity. 

---

### Therapeutic Indications Summary

| Clinical Condition | Preferred Keratolytic Agents | Therapeutic Rationale |
| :--- | :--- | :--- |
| **Acne vulgaris** | Salicylic acid, Retinoids, Sulfur | Unplugs follicles (comedolytic effect), reduces sebum trapping, and mildly inhibits bacterial growth. |
| **Psoriasis** | Salicylic acid, Coal tar, Tazarotene | Removes thick scaly plaques and significantly enhances the dermal penetration of topical [[Topical and Systemic Corticosteroids\|corticosteroids]]. |
| **Warts & Corns** | High concentration Salicylic acid (up to 40%) | Destroys hyperkeratotic, virus-infected tissue via chemical cauterization. |
| **Ichthyosis** | Urea, Alpha-hydroxy acids (Lactic acid) | Hydrates the skin heavily while gently exfoliating retained scales. |
| **Seborrheic dermatitis** | Coal tar, Salicylic acid, Sulfur | Reduces scalp scaling, flaking, and cellular turnover. |

---

### General Contraindications and Precautions
* **Broken or Inflamed Skin:** Never apply strong keratolytics to open wounds or acutely inflamed skin, as this dramatically increases systemic absorption and local tissue toxicity.
* **Pediatric Patients:** Extreme caution is required in infants and young children (particularly with salicylic acid) due to a high surface-area-to-mass ratio, increasing the risk of systemic poisoning.
* **Diabetic Patients:** Use high-strength keratolytics (e.g., for corns/calluses) with extreme caution in patients with diabetic neuropathy or peripheral vascular disease due to impaired wound healing and the risk of severe, non-healing ulceration.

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
