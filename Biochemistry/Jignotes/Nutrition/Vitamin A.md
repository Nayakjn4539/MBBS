---
status: pending
tags: []

subject: Biochemistry
topic: Nutrition
up: 663
---
# Vitamin A

### Chemistry and Active Forms

Vitamin A is a fat-soluble vitamin, referring collectively to a group of biologically active compounds known as Isotretinoin. The active forms are present exclusively in animal tissues, while the provitamin form, beta-carotene, is widely distributed in plant tissues. The core structural component of these compounds is the beta-ionone ring attached to a polyprenoid chain.

| Active Form / Provitamin    | Primary Role in the Body                                                                            |
| :-------------------------- | :-------------------------------------------------------------------------------------------------- |
| **Retinol**                 | Reproduction, transport, and precursor for other active forms.                                      |
| **Retinal** (Retinaldehyde) | Essential for the visual cycle in the retina.                                                       |
| **Retinoic Acid**           | Promotes growth, epithelial cell differentiation, and acts as a hormone regulating gene expression. |
| **Beta-carotene**           | Provitamin A; serves as a powerful antioxidant and offers photoprotection.                          |

### Digestion, Absorption, Transport, and Storage

- **Digestion & Absorption:** Dietary beta-carotene is cleaved in the intestinal mucosa by a dioxygenase enzyme to yield retinal, which is then reduced to retinol. Absorption occurs in the small intestine, strongly requiring the presence of [[bile salts]] and dietary fats, packaged into [[chylomicrons]].
- **Storage:** Upon reaching the liver, retinolis esterified and stored primarily withinperisinusoidal stellate cells (also known as Ito cells) as retinyl palmitate.
- **Transport:** From the liver to peripheral target tissues, retinol is transported in the plasma bound to a specific carrier protein called retinol binding protein (RBP) and transthyretin.
- **Cellular Action Mechanism:** Once inside the target cell, it binds to cellular retinoic acid binding protein (CRBP) and eventually acts via nuclear receptors (retinoic acid receptors or RARs/RXRs), functioning analogously to a steroid hormone by binding to hormone responsive elements (HRE) on DNA to modulate gene transcription.

### Biochemical Functions

1.  **Vision (Wald's Visual Cycle):** Vitamin A plays an indispensable role in the photochemical phase of vision. The photosensitive pigment in the rod cells of the retina, [[Photopigments and Rhodopsin|rhodopsin]] (visual purple), is composed of 11-cis-retinal bound to the protein opsin. When exposed to light, 11-cis-retinalundergoes photo-isomerization to becomeall-trans-retinal, which dissociates from opsin, generating a nerve impulse.
2.  **Reproduction:** Both retinol and retinal are essential for normal reproduction, actively supporting [[spermatogenesis]] in males and preventing fetal resorption in females.
3.  **Epithelial Maintenance:** Vitamin A is required for the normal differentiation and maintenance of epithelial tissues and mucus secretion, forming a barrier against pathogens and preventing keratinization.
4.  **Growth and Development:** Retinoic acid acts on bone remodeling and cellular differentiation to ensure proper systemic growth.
5.  **Antioxidant Property:** Beta-carotene traps free radicals, protecting cellular structures against lipid peroxidation, which may significantly reduce the risk of certain cancers and cardiovascular diseases.

> [!warning] Diagram Alert
> Walds visual cycle showing conversion of 11-cis-retinal to all-trans-retinal and regeneration via retinol isomerase

### Dietary Sources and Required Daily Allowance (RDA)

- **Animal Sources (Preformed Vitamin A):** Fish liver oils (especially halibut liver oil and cod liver oil which are the richest sources), liver, kidney, egg yolk, butter, and whole milk.
- **Plant Sources (Provitamin A):** Carrots, spinach, papaya, mango, and dark-green/yellow vegetables.
- **RDA:** The general adult requirement is 600–1000 µg/day (or Retinol Activity Equivalents, RAE). It ranges around 600 µg for men and women, increasing to 800-950 µg during pregnancy and lactation.

### Deficiency Manifestations

Vitamin A deficiency is the most common cause of preventable blindness worldwide. It primarily impacts the eyes, skin, and growth:

- **Ocular Lesions ([[Xerophthalmia]]):**
  - **Night blindness (Nyctalopia):** The earliest symptom, marked by increased visual threshold and an inability to see in dim light.
  - **Conjunctival xerosis:** Dryness, wrinkling, and loss of transparency of the conjunctiva.
  - **[[Vitamin A|Bitot's spots]]:** Grayish-white, triangular, foamy plaques appearing firmly adherent to the conjunctiva.
  - **Corneal xerosis:** The dryness spreads to the cornea, making it lusterless.
  - **Keratomalacia:** Softening, ulceration, and necrosis of the cornea leading to permanent and irreversible blindness.
- **Skin and Mucosa:**
  - **Follicular hyperkeratosis:** Also known as phrynoderma or "toad skin", characterized by rough, hyperkeratotic papules.
  - **Squamous metaplasia:** Keratinization of the respiratory, urinary, and gastrointestinal tracts, leading to an increased susceptibility to severe infections and possible urinary calculi.
- **Growth and Reproduction:** Results in severe growth retardation, degeneration of testes, and abortion.

_Mnemonic to remember the progression of eye lesions:_ **N**ever **C**all **B**lindness **C**ompletely **K**urabale -> **N**ight blindness, **C**onjunctival xerosis, **B**itot's spots, **C**orneal xerosis, **K**eratomalacia.

### Therapeutic Uses of Retinoids

- **Beta-carotene:** Used clinically to treat photosensitivity in cutaneous porphyria.
- **All-trans retinoic acid:** Used successfully as differentiation therapy in acute promyelocytic leukemia.
- **13-cis retinoic acid (Isotretinoin):** Highly effective in the treatment of severe cystic acne and childhood neuroblastoma.

### Toxicity: Hypervitaminosis A

Since Vitamin A is a fat-soluble vitamin, excess amounts cannot be readily excreted and accumulate in the liver, destroying lysosomal membranes and causing severe toxicity.

- **Acute Toxicity:** Manifests predominantly as pseudotumor cerebri (increased intracranial pressure causing headache, vomiting, and stupor, mimicking a brain tumor) and exfoliative dermatitis.
- **Chronic Toxicity:** Caused by prolonged intake (e.g., Arctic explorers eating polar bear liver). Manifests as severe [[Chronic Liver Disease|hepatomegaly]] potentially leading to cirrhosis, bony exostosis (painful bone swellings), weight loss, anorexia, and [[Alopecia Areata|alopecia]] (loss of hair).
- **Pregnancy:** High doses are highly teratogenic, leading to devastating congenital malformations in the developing fetus.
- **[[Vitamin A#Carotenemia|Carotenemia]]:** Persistent excess intake of beta-carotene (e.g., from carrots) causes harmless yellowing of the skin. Unlike jaundice, it distinctly spares the sclera.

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
